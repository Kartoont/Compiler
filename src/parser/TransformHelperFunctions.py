import src.parser.CSTtoASTTransformer
from src.parser.TreeNode import ArrayNode, CastNode, TypeNode, BreakNode, ReturnNode, ContinueNode


def decode_char_literal(c_str: str) -> str:
    """
    Zet een C-achtige escape-sequentie om naar het bijbehorende python-karakter.
    Voorbeelden:
      '\\n' -> '\n'
      '\\t' -> '\t'
      '\\0' -> '\x00' (NUL-char)
    """
    # Met unicode_escape decode je de standaard backslash-escapes van Python.
    # Daardoor wordt '\\n' -> '\n', '\\t' -> '\t', etc.
    decoded = c_str.encode('utf-8').decode('unicode_escape')
    return decoded



def parse_array_type(type_str: str):
    """
    Given a type string like 'int[2][3]', return (base_type='int', dimensions=[2,3]).
    If there are no brackets, return (type_str, []).
    Dimensions can be integers or strings (for variable length arrays like 'int[j]').
    """
    base = []
    dims = []
    i = 0
    while i < len(type_str):
        if type_str[i] == '[':
            # collect dimension string up to ']'
            i += 1
            size_str = []
            while i < len(type_str) and type_str[i] != ']':
                size_str.append(type_str[i])
                i += 1
            # i is now at ']' or end of string
            if i < len(type_str) and type_str[i] == ']': # Ensure we found a closing bracket
                pass # Continue to dimension parsing
            # else: malformed string, or end of string reached prematurely

            dim_val_str = "".join(size_str).strip()
            if dim_val_str:  # e.g. '2' or 'j'
                try:
                    dim_val = int(dim_val_str)  # Try to convert to int
                except ValueError:
                    dim_val = dim_val_str  # If it fails, store as string (e.g., 'j')
            else:
                dim_val = 0  # Represents an empty dimension, e.g., int arr[]
            dims.append(dim_val)
        else:
            base.append(type_str[i])
        i += 1

    base_type = "".join(base).strip()
    # Handle potential pointer stars in the base type if necessary, though current logic seems to place them correctly.
    # Example: if type_str was "int*[5]", base_type would be "int*", dims [5]
    # This seems fine as is.

    return base_type, dims

def get_array_element_type(full_type: str, index_count: int) -> str:
    """
    E.g. full_type = 'int[2][3]', index_count=2 => 'int'
         full_type = 'float[4]', index_count=1 => 'float'
    If leftover dims remain, we might return something like 'int[3]' or an error if index_count is too large.
    """
    base_type, dims = parse_array_type(full_type)

    if index_count > len(dims):
        # e.g. we did matrix[0][0][0] with only 2 dims => error
        # Return something to indicate mismatch
        return None

    leftover = dims[index_count:]
    if not leftover:
        # No more dims => base type
        return base_type
    else:
        # Rebuild a partial type
        sub = base_type
        for d in leftover:
            sub += f"[{d}]"
        return sub


def check_array_initializer(
        arr_node: ArrayNode,
        base_type: str,
        dims: list[int],
        transformer: "CSTtoASTTransformer",
        line: int,
        pos: int
):
    """
    Recursively verify that arr_node has the correct number of elements
    and shape for dims[0], and if dims > 1, each child must be another
    ArrayNode of shape dims[1..].
    Also cast leaf elements if needed (e.g. if base_type is 'int', cast them).
    """
    if not dims:
        # If for some reason we have no dims, it's an error in the definition
        print(
            f"[ Error ] line {line}, position {pos}: too many elements in initializer for non-array type '{base_type}'.")
        raise Exception("Initializer shape mismatch")

    if dims and dims[0] == 0:
        dims[0] = len(arr_node.child_nodes)

    # The top dimension count must match the child_nodes length
    required_size = dims[0]
    actual_size = len(arr_node.child_nodes)
    if actual_size != required_size:
        print(
            f"[ Error ] line {line}, position {pos}: array dimension mismatch, expected {required_size} but got {actual_size}.")
        raise Exception("Array dimension mismatch")

    # If dims == 1, then each child is a leaf that should unify with base_type
    if len(dims) == 1:
        # cast each child to base_type if needed
        for i, child in enumerate(arr_node.child_nodes):
            # child might be an expression node, literal, etc.
            # unify or cast it to base_type
            child_type = transformer.infer_type(child)
            if child_type is not None and (
                    base_type not in transformer.type_ranks or child_type not in transformer.type_ranks):
                # e.g. pointer mismatch => error
                # or other type. We'll do a simple approach: if 'int', we cast numeric, else error
                if base_type in ("int", "float", "char"):
                    # We'll forcibly cast
                    arr_node.child_nodes[i] = CastNode(TypeNode(base_type), child)
                else:
                    print(f"[ Error ] line {line}, position {pos}: cannot cast initializer element to '{base_type}'.")
                    raise Exception("Initializer type mismatch")
            else:
                # If it's e.g. a float or int, let's do normal unify
                new_child = transformer.unify_scalar(child, base_type)
                arr_node.child_nodes[i] = new_child
    else:
        # We have multiple dims, so each child must be an ArrayNode
        sub_dims = dims[1:]
        for child in arr_node.child_nodes:
            if not isinstance(child, ArrayNode):
                print(
                    f"[ Error ] line {line}, position {pos}: initializer expects nested braces but got a scalar expression.")
                raise Exception("Array dimension mismatch")

            check_array_initializer(child, base_type, sub_dims, transformer, line, pos)


def process_string_literal(s):
    """Process escape sequences in a string literal."""
    result = ""
    i = 0
    while i < len(s):
        if s[i] == '\\' and i + 1 < len(s):
            # Handle escape sequences
            if s[i+1] == 'n':
                result += '\n'  # Actual newline character
            elif s[i+1] == 't':
                result += '\t'  # Tab character
            elif s[i+1] == '\\':
                result += '\\'  # Backslash character
            elif s[i+1] == '"':
                result += '"'   # Double quote character
            else:
                # Unrecognized escape sequence, keep as is
                result += '\\' + s[i+1]
            i += 2  # Skip both the backslash and the following character
        else:
            result += s[i]
            i += 1
    return result

def doesTypeExist(type: str, transformer: "CSTtoASTTransformer") -> bool:
    """
    Check if a type exists in the type_ranks of the transformer.
    """
    # Check if the type is in the type_ranks of the transformer
    if type.startswith("struct") or type.startswith("union"):
        return type in transformer.typedefs

    if type in transformer.type_ranks or type in transformer.typedefs:
        return True

    # If its an enum, check if the enum type exists
    if "enum" in type:
        return True

    # If the type is a pointer, check the base type
    if type.endswith('*'):
        base_type = type[:-1]
        return base_type in transformer.type_ranks or type in transformer.typedefs
    else:
        raise Exception(f"Type '{type}' not found in type ranks or typedefs.")

def contains_break(node):
    if isinstance(node, (BreakNode, ReturnNode, ContinueNode)):
        return True
    if hasattr(node, "child_nodes"):
        return any(contains_break(ch) for ch in node.child_nodes)
    return False