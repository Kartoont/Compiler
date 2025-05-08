from src import *
from typing import Any, List, Optional, Type, TypeVar
import copy

T = TypeVar("T", bound="TreeNode")


class TreeNode:
    def __init__(self, line_number: str = "unknown") -> None:
        self.parent_node: Optional["TreeNode"] = None
        self.child_nodes: List["TreeNode"] = []
        self.value = None
        self.source_text = None

    def get_value(self) -> Any:
        return self.value

    def set_value(self, value: Any) -> None:
        self.value = value

    def append_child(self, child: "TreeNode") -> "TreeNode":
        child.parent_node = self
        self.child_nodes.append(child)
        return child

    def replace_self(self, replacement: "TreeNode") -> None:
        for child in self.child_nodes:
            replacement.append_child(child)
        if self.parent_node:
            self.parent_node.swap_child(self, replacement)
            replacement.parent_node = self.parent_node

    def get_parent(self) -> Optional["TreeNode"]:
        return self.parent_node

    def get_child_at_index(self, index: int) -> "TreeNode":
        return self.child_nodes[index]

    def child_count(self) -> int:
        return len(self.child_nodes)

    def next_sibling(self) -> Optional["TreeNode"]:
        if not self.parent_node:
            return None
        siblings = self.parent_node.child_nodes
        index = siblings.index(self) + 1
        return siblings[index] if index < len(siblings) else None

    def previous_sibling(self) -> Optional["TreeNode"]:
        if not self.parent_node:
            return None
        siblings = self.parent_node.child_nodes
        index = siblings.index(self) - 1
        return siblings[index] if index >= 0 else None

    def swap_child(self, old_child: "TreeNode", new_child: "TreeNode") -> "TreeNode":
        try:
            idx = self.child_nodes.index(old_child)
        except ValueError:
            raise ValueError("The old child is not a child of this node.")
        self.child_nodes[idx] = new_child
        new_child.parent_node = self
        return new_child

    def insert_child_at(self, pos: int, child: "TreeNode") -> None:
        self.child_nodes.insert(pos, child)
        child.parent_node = self

    def remove_child(self, child: "TreeNode") -> None:
        self.child_nodes.remove(child)

    def remove_child_at(self, pos: int) -> None:
        del self.child_nodes[pos]

    def is_leaf_node(self) -> bool:
        return not self.child_nodes

    def is_root_node(self) -> bool:
        return self.parent_node is None

    def is_first_child(self) -> bool:
        return self.parent_node is not None and self.parent_node.child_nodes[0] is self

    def find_first_instance(self, search_type: Type[T]) -> Optional[T]:
        if isinstance(self, search_type):
            return self  # type: ignore
        if self.parent_node:
            return self.parent_node.find_first_instance(search_type)
        return None

    def get_source_text(self):
        if hasattr(self, "source_text"):
            return self.source_text
        else:
            return None


class ProgramNode(TreeNode):
    def __init__(self, value):
        super().__init__()
        self.stdio_include = False
        self.value = value


class IdentifierNode(TreeNode):
    def __init__(self, value):
        super().__init__()
        self.value = value

    def isConst(self):
        return False


class AddSubNode(TreeNode):
    def __init__(self, value, LeftChild, RightChild):
        super().__init__()
        self.value = value
        self.leftChild = self.append_child(LeftChild)
        self.rightChild = self.append_child(RightChild)


class LiteralNode(TreeNode):
    def __init__(self, value):
        super().__init__()
        self.value = value


class AddressOfNode(TreeNode):
    def __init__(self, child):
        super().__init__()
        self.value = '&'
        self.child_nodes.append(child)


class DereferenceOfNode(TreeNode):
    def __init__(self, child: IdentifierNode, amount: int = 0):
        super().__init__()
        self.value = '*' * amount
        self.amount_of_dereferences = amount
        self.child_nodes.append(child)


class MulDivNode(TreeNode):
    def __init__(self, value, LeftChild, RightChild):
        super().__init__()
        self.value = value
        self.leftChild = self.append_child(LeftChild)
        self.rightChild = self.append_child(RightChild)


class ParensNode(TreeNode):
    def __init__(self, node):
        super().__init__()
        if type(node.value) is int:
            self.value = node.value
        else:
            self.value = '( expr )'
            self.child = node
            self.child_nodes.append(node)


class AndOrNode(TreeNode):
    def __init__(self, value, LeftChild, RightChild):
        super().__init__()
        self.value = value
        self.leftChild = self.append_child(LeftChild)
        self.rightChild = self.append_child(RightChild)


class UnaryNode(TreeNode):
    def __init__(self, value, child):
        super().__init__()
        self.value = value
        self.child = self.append_child(child)


class PowerNode(TreeNode):
    def __init__(self, value, leftChild, Rightchild):
        super().__init__()
        self.value = value
        self.leftChild = self.append_child(leftChild)
        self.rightChild = self.append_child(Rightchild)


class RelationalNode(TreeNode):
    def __init__(self, value, LeftChild, RightChild):
        super().__init__()
        self.value = value
        self.leftChild = self.append_child(LeftChild)
        self.rightChild = self.append_child(RightChild)


class NotNode(TreeNode):
    def __init__(self, child):
        super().__init__()
        self.child = self.append_child(child)
        self.value = '!'


class ModNode(TreeNode):
    def __init__(self, value, LeftChild, RightChild):
        super().__init__()
        self.value = value
        self.leftChild = self.append_child(LeftChild)
        self.rightChild = self.append_child(RightChild)


class ShiftNode(TreeNode):
    def __init__(self, value, LeftChild, RightChild):
        super().__init__()
        self.value = value
        self.leftChild = self.append_child(LeftChild)
        self.rightChild = self.append_child(RightChild)


class BitwiseNode(TreeNode):
    def __init__(self, value, LeftChild, RightChild):
        super().__init__()
        self.value = value
        self.leftChild = self.append_child(LeftChild)
        self.rightChild = self.append_child(RightChild)


class BitwiseNotNode(TreeNode):
    def __init__(self, child):
        super().__init__()
        self.child = self.append_child(child)
        self.value = '~'


class SimpleAssignmentNode(TreeNode):
    def __init__(self, identifier: IdentifierNode, expression: TreeNode):
        super().__init__()
        self.identifier = self.append_child(identifier)
        self.expression = self.append_child(expression)
        self.value = '='


class DereferenceAssignmentNode(TreeNode):
    def __init__(self, identifier: DereferenceOfNode, expression: TreeNode):
        super().__init__()
        self.identifier = self.append_child(identifier)
        self.expression = self.append_child(expression)
        self.value = '='


class PrefixIncDecNode(TreeNode):
    def __init__(self, value, child):
        super().__init__()
        self.value = value
        self.child = self.append_child(child)


class PostfixIncDecNode(TreeNode):
    def __init__(self, value, child):
        super().__init__()
        self.value = value
        self.child = self.append_child(child)


class CastNode(TreeNode):
    def __init__(self, type, child):
        super().__init__()
        self.type = self.append_child(type)
        self.child = self.append_child(child)
        self.value = 'Cast'


class TypeNode(TreeNode):
    def __init__(self, type):
        super().__init__()
        self.value = type


class ConstNode(IdentifierNode):
    def __init__(self, name):
        super().__init__(name)

    def isConst(self):
        return True


class DeclarationNode(TreeNode):
    def __init__(self, type, identifier):
        super().__init__()
        self.type = self.append_child(type)
        self.identifier = self.append_child(identifier)
        self.value = 'Declaration'


class pDeclarationNode(TreeNode):
    def __init__(self, type, identifier):
        super().__init__()
        self.type = self.append_child(type)
        self.identifier = self.append_child(identifier)
        self.value = 'pDeclaration'


class pDefinitionNode(TreeNode):
    def __init__(self, pDefNode, literalNode):
        super().__init__()
        self.definition = self.append_child(pDefNode)
        self.literal = self.append_child(literalNode)
        self.value = '='


class DefinitionNode(TreeNode):
    def __init__(self, defNode, literalNode):
        super().__init__()
        self.declaration = self.append_child(defNode)
        self.literal = self.append_child(literalNode)
        self.value = '='


class CommentNode(TreeNode):
    def __init__(self, text, is_standalone=False):
        super().__init__()
        self.text = text
        self.is_standalone = is_standalone

    def __str__(self):
        return f"Comment: {self.text}"


class IncludeNode(TreeNode):
    def __init__(self, header_name: str, is_quoted: bool = False):
        super().__init__()
        self.value = "include"
        header_node = TreeNode()
        header_node.value = header_name
        self.append_child(header_node)
        self.is_quoted = is_quoted


class IncludeGuardNode(TreeNode):
    def __init__(self, header_guard: str, is_active_and_skipping=False):
        super().__init__()
        self.value = "include_guard"
        self.header_guard = header_guard
        self.is_active_and_skipping = is_active_and_skipping

        self.include_ifndef = TreeNode()
        self.include_ifndef.value = "#ifndef"
        self.include_ifndef.append_child(TreeNode(header_guard))

        self.include_define = TreeNode()
        self.include_define.value = "#define"
        self.include_define.append_child(TreeNode(header_guard))

        self.include_endif = TreeNode()
        self.include_endif.value = "#endif"



class PrintfNode(TreeNode):
    def __init__(self, format_string: LiteralNode, arguments: List[TreeNode]):
        super().__init__()
        self.value = "printf"
        self.format_string = self.append_child(format_string)
        self.args = []
        for arg in arguments:
            self.append_child(arg)
            self.args.append(arg)


class ScanfNode(TreeNode):
    def __init__(self, format_string: LiteralNode, arguments: List[TreeNode]):
        super().__init__()
        self.value = "scanf"
        self.format_string = self.append_child(format_string)
        self.args = []
        for arg in arguments:
            self.append_child(arg)
            self.args.append(arg)


class ArgumentNode(TreeNode):
    def __init__(self, expression: TreeNode):
        super().__init__()
        self.expression = self.append_child(expression)


class FunctionCallNode(TreeNode):
    def __init__(self, function_name: IdentifierNode, arguments: List[TreeNode]):
        super().__init__()
        self.function_name = self.append_child(function_name)
        self.parameters = []
        for arg in arguments:
            self.parameters.append(self.append_child(arg))
        self.value = "FunctionCall"


    def __repr__(self):
        return f"FunctionCallNode({self.function_name}, {self.parameters})"


class ArrayNode(TreeNode):
    """
    Represents a brace-enclosed initializer block.
    We just store child nodes, each of which might be:
      - a LiteralNode
      - an ArrayNode (nested braces)
      - any expression
    """

    def __init__(self):
        super().__init__()
        self.value = "ArrayInit "  # or "Initializer"

    def size(self):
        return len(self.child_nodes)

class ArrayAccessNode(TreeNode):
    """
    Represents array indexing, e.g. arr[1], arr[1][2], etc.
    'identifier' is the array name (IdentifierNode),
    'indices' is a list of index expressions (TreeNode).
    """

    def __init__(self, identifier: IdentifierNode, indices: List[TreeNode]):
        super().__init__()
        self.identifier = self.append_child(identifier)
        self.indices = []
        for idx_expr in indices:
            self.indices.append(self.append_child(idx_expr))
        self.value = "ArrayAccess"


class ReturnNode(TreeNode):
    def __init__(self, expression: TreeNode):
        super().__init__()
        self.expression = self.append_child(expression)
        self.value = "return"


class WhileNode(TreeNode):
    def __init__(self, condition: TreeNode, body: TreeNode):
        super().__init__()
        self.condition = self.append_child(condition)
        self.body = self.append_child(body)
        self.value = "whileLoop"
        self.isForLoop = False


class DoWhileNode(TreeNode):
    def __init__(self, condition: TreeNode, body: TreeNode):
        super().__init__()
        self.condition = self.append_child(condition)
        self.body = self.append_child(body)
        self.value = "doWhileLoop"


class IfNode(TreeNode):
    def __init__(self, condition, then_block, else_block=None, elif_nodes=[]):
        super().__init__()
        self.value = "if"
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block
        self.elif_nodes = elif_nodes
        if condition:
            self.append_child(condition)
        if then_block:
            self.append_child(then_block)
        if else_block:
            self.append_child(else_block)

    def add_elif_block(self, elif_node):
        self.elif_nodes.append(elif_node)
        self.append_child(elif_node)

    def add_and_make_elif_block(self, condition, then_block, else_block=None):
        elif_node = ElseIfNode(condition, then_block, else_block)
        self.append_child(elif_node)
        self.elif_nodes.append(elif_node)

    def add_else_block(self, then_block):
        else_node = ElseNode(None, then_block)
        self.else_block = else_node
        self.append_child(else_node)

    def transformed_from_switch(self):
        self.value = "Switch: if"


class ElseIfNode(TreeNode):
    def __init__(self, condition, then_block, else_block=None):
        super().__init__()
        self.value = "Else If"
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block
        if condition:
            self.append_child(condition)
        if then_block:
            self.append_child(then_block)
        if else_block:
            self.append_child(else_block)


class ElseNode(TreeNode):
    def __init__(self, condition, then_block, else_block=None):
        super().__init__()
        self.value = "Else"
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block
        if condition:
            self.append_child(condition)
        if then_block:
            self.append_child(then_block)
        if else_block:
            self.append_child(else_block)


class BlockNode(TreeNode):
    def __init__(self, isDifferentScope=True, value="Then"):
        super().__init__()
        self.statements = []
        self.value = value
        self.isDifferentScope = isDifferentScope

    def add_statement(self, stmt):
        self.statements.append(stmt)
        self.append_child(stmt)


class EnumNode(TreeNode):
    def __init__(self, name: str, values: dict[str, int]):
        super().__init__()
        self.value = f"Enum: {name}"
        self.name = name
        self.values = values  # {identifier -> int}

        # Add child nodes so the values appear in tree renders
        for ident, num in values.items():
            self.append_child(IdentifierNode(f"{ident} = {num}"))


    def __repr__(self) -> str:
        inner = ", ".join(f"{k}={v}" for k, v in self.values.items())
        return f"Enum {self.name}{{{inner}}}"


class CaseLabelNode(TreeNode):
    def __init__(self, expr, statements):
        super().__init__()
        self.value = "case"
        self.expr = self.append_child(expr)
        self.statements = []
        for stmt in statements:
            self.statements.append(self.append_child(stmt))


class DefaultLabelNode(TreeNode):
    def __init__(self, statements):
        super().__init__()
        self.value = "default"
        self.statements = []
        for stmt in statements:
            self.statements.append(self.append_child(stmt))


class BreakNode(TreeNode):
    def __init__(self):
        super().__init__()
        self.value = "break"


class ContinueNode(TreeNode):
    def __init__(self):
        super().__init__()
        self.value = "continue"

class DefineNode(TreeNode):
    def __init__(self, macro_node, value_node):
        super().__init__()
        self.macro_node = macro_node
        self.value_node = value_node
        self.value = "#define"
        self.source_text = f"#define {macro_node.value} {value_node.value}"

        self.append_child(macro_node)
        self.append_child(value_node)

    def __repr__(self):
        return f"#define {self.macro_node.value} {self.value_node.value}"

class MacroNode(TreeNode):
    def __init__(self, name):
        super().__init__()
        self.value = name

class VoidNode(TreeNode):
    def __init__(self):
        super().__init__()
        self.value = "void"

class FunctionDeclarationNode(TreeNode):
    def __init__(self, return_type: TypeNode, function_ID_node: IdentifierNode, args: List[TreeNode]):
        super().__init__()
        self.return_type = self.append_child(return_type)
        self.value = 'FunctionDeclaration'
        self.function_name = self.append_child(function_ID_node)
        self.args = []
        for arg in args:
            self.args.append(self.append_child(arg))

class FunctionDefinitionNode(TreeNode):
    """
    Voorbeeld-implementatie van een functiedefinitie:
    """

    def __init__(self, return_type: TreeNode, function_name: TreeNode,
                 parameters: List[TreeNode], body: TreeNode):
        super().__init__()
        self.value = "FunctionDefinition"
        self.return_type = self.append_child(return_type)
        self.function_name = self.append_child(function_name)
        self.parameters = []
        for p in parameters:
            self.parameters.append(self.append_child(p))
        self.body = self.append_child(body)


class StructNode(TreeNode):
    def __init__(self, name, fields):
        super().__init__()
        self.value = "struct"
        self.name = name

        for field in fields:
            self.append_child(field)

        comment_nodes = []
        for field in fields:
            if isinstance(field, CommentNode):
                comment_nodes.append(field)
                fields.remove(field)

        self.members = fields
        self.source_text = f"struct {name} {{}}"


class StructMemberNode(TreeNode):
    def __init__(self, type_node, identifier_node):
        super().__init__()
        self.type_node = type_node
        self.identifier_node = identifier_node
        self.value = f"{type_node.value} {identifier_node.value}"


class StructAndUnionFieldAssignmentNode(TreeNode):
    def __init__(self, struct_id_node, field_id_node, value_node, struct_definition):
        super().__init__()
        self.struct_id_node = struct_id_node
        self.field_id_node = field_id_node
        self.value_node = value_node

        self.child_nodes.append(StructAndUnionFieldAccessNode(struct_id_node, field_id_node, struct_definition))
        self.child_nodes.append(value_node)

        self.value = '='


class StructAndUnionPointerAssignmentNode(TreeNode):
    def __init__(self, struct_id_node, field_id_node, value_node, struct_definition):
        super().__init__()
        self.struct_id_node = struct_id_node
        self.field_id_node = field_id_node
        self.value_node = value_node

        self.child_nodes.append(StructAndUnionPointerAccessNode(struct_id_node, field_id_node, struct_definition))
        self.child_nodes.append(value_node)

        self.value = '='


class StructAndUnionFieldAccessNode(TreeNode):
    def __init__(self, struct_id_node, field_id_node, struct_definition):
        super().__init__()
        self.struct_id_node = struct_id_node
        self.field_id_node = field_id_node

        # Determine the index of the field in the struct definition
        self.index = None
        for idx, field in enumerate(struct_definition.members):
            if isinstance(field_id_node, IdentifierNode):
                if field.identifier_node.value == field_id_node.value:
                    self.index = idx
                    break
            elif isinstance(field_id_node, ArrayAccessNode):
                if field.identifier_node.value == field_id_node.identifier.value:
                    self.index = idx
                    break
            else:
                raise TypeError("Field ID node must be an IdentifierNode or ArrayAccessNode")

        if self.index is None:
            raise ValueError(f"Field '{field_id_node.value}' not found in struct '{struct_id_node.value}'")

        self.value = '.'

        self.append_child(self.struct_id_node)
        self.append_child(self.field_id_node)


class StructAndUnionPointerAccessNode(TreeNode):
    def __init__(self, struct_id_node, field_id_node, struct_definition):
        super().__init__()
        self.struct_id_node = struct_id_node
        self.field_id_node = field_id_node

        # Determine the index of the field in the struct definition
        self.index = None
        for idx, field in enumerate(struct_definition.members):
            if isinstance(field_id_node, IdentifierNode):
                if field.identifier_node.value == field_id_node.value:
                    self.index = idx
                    break
            elif isinstance(field_id_node, ArrayAccessNode):
                if field.identifier_node.value == field_id_node.identifier.value:
                    self.index = idx
                    break
            else:
                raise TypeError("Field ID node must be an IdentifierNode or ArrayAccessNode")

        self.value = '->'
        self.append_child(self.struct_id_node)
        self.append_child(self.field_id_node)


class UnionNode(TreeNode):
    def __init__(self, name, fields):
        super().__init__()
        self.value = "union"
        self.name = name

        for field in fields:
            self.append_child(field)

        comment_nodes = []
        for field in fields:
            if isinstance(field, CommentNode):
                comment_nodes.append(field)
                fields.remove(field)

        self.members = fields
        self.source_text = f"union {name} {{}}"

class UnionMemberNode(TreeNode):
    def __init__(self, type_node, identifier_node):
        super().__init__()
        self.type_node = type_node
        self.identifier_node = identifier_node
        self.value = f"{type_node.value} {identifier_node.value}"


class TypedefNode(TreeNode):
    def __init__(self, type_node, identifier_node):
        super().__init__()
        self.type_node = type_node
        self.identifier_node = identifier_node
        self.value = f"typedef {type_node.value} {identifier_node.value}"


