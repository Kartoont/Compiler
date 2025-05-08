from operator import is_not

import llvmlite.ir as ir
import llvmlite.binding as llvm
import os
import re


from src.parser.CSTtoASTTransformer import parse_array_type
from src.parser.TreeNode import IncludeNode, CommentNode, LiteralNode, DefineNode, ArrayAccessNode, CastNode


class LLVMCodeGenerator:
    """Generates LLVM IR code from an AST using llvmlite"""

    def __init__(self, ast, output_file, input_file):
        self.ast = ast
        self.output_file = output_file.split("/")[-1] if output_file else None

        # Initialize llvmlite structures
        self.module = ir.Module(name=input_file)
        self.module.triple = llvm.get_process_triple()
        self.module.data_layout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

        # Get target data from the module
        self.target_data: llvm.TargetData = llvm.create_target_data(self.module.data_layout)

        # Create builder (will be set in function contexts)
        self.builder: ir.IRBuilder = None

        # Symbol table for variables and functions
        self.variables = {}
        self.current_function = None
        self.function_counter = 0

        self.name_counter = 0

        self._add_module_flags()

        #comments
        self.comments = []

        self.macros = {}

        # Stack to track loop/switch exit blocks
        self.break_targets = []

        # Stack to track loop condition blocks (for continue)
        self.continue_targets = []

        # Add a stack for variable scopes
        self.scopes = [{}]

        self.functions = {}

        # just after self.scopes = [{}]
        self.struct_types = {}

        self.union_types = {}
        self.union_member_names = {}

        self.typedefs = {}

        # stdio.h functions
        for child in self.ast.root.child_nodes:
            if isinstance(child, IncludeNode):
                self.printf = self.declare_printf()
                self.scanf = self.declare_scanf()
                break

    def declare_printf(self):
        printf_type = ir.FunctionType(ir.IntType(32), [ir.PointerType(ir.IntType(8))], var_arg=True)
        return ir.Function(self.module, printf_type, name="printf")

    def declare_scanf(self):
        scanf_type = ir.FunctionType(ir.IntType(32), [ir.PointerType(ir.IntType(8))], var_arg=True)
        return ir.Function(self.module, scanf_type, name="scanf")

    def _add_module_flags(self):
        """Add standard LLVM module flags metadata"""
        module = self.module
        i32 = ir.IntType(32)

        # Create base metadata nodes
        md0 = module.add_metadata([i32(1), "wchar_size", i32(4)])
        md1 = module.add_metadata([i32(7), "PIC Level", i32(2)])
        md2 = module.add_metadata([i32(7), "PIE Level", i32(2)])
        md3 = module.add_metadata([i32(7), "uwtable", i32(1)])
        md4 = module.add_metadata([i32(7), "frame-pointer", i32(2)])
        md5 = module.add_metadata(["Ubuntu clang version 14.0.0-1ubuntu1"])

        # Create the named metadata nodes
        flags = module.add_named_metadata("llvm.module.flags")
        flags.add(md0)
        flags.add(md1)
        flags.add(md2)
        flags.add(md3)
        flags.add(md4)

        # Add compiler identification metadata
        ident = module.add_named_metadata("llvm.ident")
        ident.add(md5)

    def get_next_name(self):
        """Generate a unique name for LLVM values."""
        name = str(self.name_counter)
        self.name_counter += 1
        return name

    def enter_scope(self):
        """Create a new scope for variables"""
        # self.current_scope_level += 1
        self.scopes.append({})

    def exit_scope(self):
        """Exit the current scope and restore parent scope"""
        if len(self.scopes) > 1:
            self.scopes.pop()
            # self.current_scope_level -= 1

    def get_variable(self, name):
        """Look up a variable through the scope chain"""
        # Start from current scope and work up
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        return None

    def define_variable(self, name, alloca):
        """Define variable in the current scope"""
        self.scopes[-1][name] = alloca

    def generate(self):
        """Generate LLVM IR code from the AST"""
        # Visit the AST
        self.visit(self.ast.root)

        # Get the complete LLVM IR code
        llvm_code = str(self.module)

        # after processing for comments
        llvm_code = self.process_comments(llvm_code)

        if self.comments:
            llvm_code = "\n".join(self.comments) + "\n" + llvm_code

        self._apply_optimizations()

        # Write to file if specified
        if self.output_file:
            output_path = f"output_files/LLVM_files/{self.output_file}"
            with open(output_path, 'w') as f:
                f.write(llvm_code)

        return llvm_code

    def visit(self, node):
        """Visit an AST node and dispatch to the appropriate mthod"""
        if node is None:
            return None

        # Get the node type name
        method_name = f'visit_{type(node).__name__}'

        # Get the appropriate visitor method
        visitor = getattr(self, method_name, self.generic_visit)

        # Call the visitor method
        return visitor(node)

    def generic_visit(self, node):
        """Default method called for node types without a specific visit method"""
        print(f"Warning: No visit method for {type(node).__name__}")

        # Try to visit children if the node has any
        if hasattr(node, 'child_nodes'):
            last_result = None
            for child in node.child_nodes:
                last_result = self.visit(child)
            return last_result
        return None

    def visit_MacroNode(self, node):
        return None

    def visit_DefineNode(self, node):
        return None

    # def _pre_declare_structs(self):
    #     """First pass to create empty struct type declarations"""
    #     for child in self.ast.root.child_nodes:
    #         if type(child).__name__ == "StructNode":
    #             # Create the identified struct type without setting its body yet
    #             struct_name = child.name
    #             # Create an identified struct type (without setting body yet)
    #             if struct_name not in self.struct_types:
    #                 self.struct_types[struct_name] = ir.IdentifiedStructType(self.module.context, f"struct_{struct_name}")
    #
    #     # Second pass to set body after all types are declared
    #     for child in self.ast.root.child_nodes:
    #         if type(child).__name__ == "StructNode":
    #             struct_name = child.name
    #             struct_type = self.struct_types.get(struct_name)
    #
    #             member_types = []
    #             for member in child.members:
    #                 member_type_str = member.type_node.value
    #                 # Handle recursive reference
    #                 original_member_type_str = member_type_str
    #                 if member_type_str.startswith('struct'):
    #                     # Remove 'struct' prefix
    #                     member_type_str = member_type_str.replace('struct', '').strip()
    #                 if member_type_str.endswith('*'):
    #                     # Remove '*' suffix
    #                     member_type_str = member_type_str[:-1].strip()
    #
    #                 if member_type_str == struct_name:
    #                     # Insert a pointer to the same struct
    #                     member_type = ir.PointerType(struct_type)
    #                 else:
    #                     base_type_string, array_dims = parse_array_type(member_type_str)
    #                     base_llvm_type = self._get_llvm_type(base_type_string)
    #                     if array_dims:
    #                         # Create the array type
    #                         for dim in reversed(array_dims):
    #                             base_llvm_type = ir.ArrayType(base_llvm_type, dim)
    #                         member_type = base_llvm_type
    #                     else:
    #                         # Create the base type
    #                         member_type = base_llvm_type
    #
    #                 member_types.append(member_type)
    #
    #             struct_type.set_body(*member_types)

    # LLVMCodeGenerator.py

    def _pre_declare_structs(self):
        """First pass to create empty struct type declarations"""
        # First pass: Create empty struct declarations
        for child in self.ast.root.child_nodes:
            if type(child).__name__ == "StructNode":
                # Create the identified struct type without setting its body yet
                struct_name = child.name
                # Create an identified struct type (without setting body yet)
                if struct_name not in self.struct_types:
                    self.struct_types[struct_name] = ir.IdentifiedStructType(self.module.context,
                                                                             f"struct_{struct_name}")

        # Second pass: Set the body of each struct with proper member types
        for child in self.ast.root.child_nodes:
            if type(child).__name__ == "StructNode":
                struct_name = child.name
                struct_type = self.struct_types.get(struct_name)
                member_types = []

                for member in child.members:
                    member_type_str = member.type_node.value

                    # Handle recursive reference
                    if member_type_str.startswith('struct'):
                        # Remove 'struct' prefix
                        member_struct_name = member_type_str.replace('struct', '').strip()

                        # Handle pointer to struct
                        if member_struct_name.endswith('*'):
                            member_struct_name = member_struct_name[:-1].strip()
                            # Get the referenced struct type
                            if member_struct_name in self.struct_types:
                                referenced_struct_type = self.struct_types[member_struct_name]
                                member_type = ir.PointerType(referenced_struct_type)
                            else:
                                print(f"Error: Unknown struct type '{member_struct_name}'")
                                # Fallback to void pointer
                                member_type = ir.PointerType(ir.IntType(8))
                        else:
                            # Direct struct embedding
                            if member_struct_name in self.struct_types:
                                member_type = self.struct_types[member_struct_name]
                            else:
                                print(f"Error: Unknown struct type '{member_struct_name}'")
                                # Fallback to empty struct
                                member_type = ir.LiteralStructType([])
                    else:
                        # Handle array type
                        base_type_string, array_dims = parse_array_type(member_type_str)

                        # Get the base type
                        base_llvm_type = self._get_llvm_type(base_type_string)

                        if array_dims:
                            # Create the array type safely
                            member_type = self._create_array_type(base_llvm_type, array_dims)
                        else:
                            # Regular type (not an array)
                            member_type = base_llvm_type

                    member_types.append(member_type)

                # Set the body of the struct with all member types
                struct_type.set_body(*member_types)

    def _pre_declare_unions(self):
        """First pass to create empty union type declarations and later define them"""

        # First pass: Create empty union type declarations
        for child in self.ast.root.child_nodes:
            if type(child).__name__ == "UnionNode":
                union_name = child.name
                if union_name not in self.union_types:
                    # An identified union type (just the name, no body yet)
                    self.union_types[union_name] = ir.IdentifiedStructType(self.module.context,
                                                                           f"union_{union_name}")

        # Second pass: Define the union with its members
        for child in self.ast.root.child_nodes:
            if type(child).__name__ == "UnionNode":
                union_name = child.name
                union_type = self.union_types.get(union_name)
                member_types = []
                member_names = []  # List to store member names

                for member in child.members:
                    member_name = member.identifier_node.value  # Get member name
                    member_type_str = member.type_node.value

                    # Handle recursive reference to other unions or structs
                    if member_type_str.startswith('union'):
                        member_union_name = member_type_str.replace('union', '').strip()

                        if member_union_name.endswith('*'):
                            member_union_name = member_union_name[:-1].strip()
                            if member_union_name in self.union_types:
                                referenced_union_type = self.union_types[member_union_name]
                                member_type = ir.PointerType(referenced_union_type)
                            else:
                                print(f"Error: Unknown union type '{member_union_name}'")
                                member_type = ir.PointerType(ir.IntType(8))
                        else:
                            if member_union_name in self.union_types:
                                member_type = self.union_types[member_union_name]
                            else:
                                print(f"Error: Unknown union type '{member_union_name}'")
                                member_type = ir.LiteralStructType([])

                    elif member_type_str.startswith('struct'):
                        member_struct_name = member_type_str.replace('struct', '').strip()
                        if member_struct_name in self.struct_types:
                            member_type = self.struct_types[member_struct_name]
                        else:
                            print(f"Error: Unknown struct type '{member_struct_name}'")
                            member_type = ir.LiteralStructType([])

                    else:
                        # Handle regular types and arrays
                        base_type_string, array_dims = parse_array_type(member_type_str)
                        base_llvm_type = self._get_llvm_type(base_type_string)

                        if array_dims:
                            member_type = self._create_array_type(base_llvm_type, array_dims)
                        else:
                            member_type = base_llvm_type

                    # Add member name and type to the list
                    member_types.append(member_type)
                    member_names.append(member_name)

                # Now we have member names and types for the union
                # Set the union body (with named members)
                if member_types:
                    union_type.set_body(*member_types)
                    union_type.members_names = member_names  # Save member names for later access
                else:
                    print(f"Warning: Union '{union_name}' has no valid members, using i32 fallback.")
                    union_type.set_body(ir.IntType(32))
                    union_type.members = []  # No members in fallback case

    def _get_type_size_in_bits(self, llvm_type):
        """Estimate size in bits for LLVM types (limited support)"""
        if isinstance(llvm_type, ir.IntType):
            return llvm_type.width
        elif isinstance(llvm_type, ir.FloatType):
            return 32
        elif isinstance(llvm_type, ir.DoubleType):
            return 64
        elif isinstance(llvm_type, ir.PointerType):
            return 64  # Assuming 64-bit platform
        elif isinstance(llvm_type, ir.ArrayType):
            return llvm_type.count * self._get_type_size_in_bits(llvm_type.element)
        elif isinstance(llvm_type, ir.LiteralStructType):
            return sum(self._get_type_size_in_bits(t) for t in llvm_type.elements)
        elif isinstance(llvm_type, ir.IdentifiedStructType) and llvm_type.is_opaque is False:
            return sum(self._get_type_size_in_bits(t) for t in llvm_type.elements)
        else:
            raise TypeError(f"Unsupported type for size: {llvm_type}")

    def _create_array_type(self, base_type, dimensions):
        """Safely create nested array types from dimensions"""
        if not dimensions:
            return base_type

        # Create array type from innermost to outermost dimension
        current_type = base_type
        for dim in reversed(dimensions):
            if not isinstance(dim, int) or dim <= 0:
                print(f"Warning: Invalid array dimension {dim}, using 1 instead")
                dim = 1
            current_type = ir.ArrayType(current_type, dim)

        return current_type

    def visit_ProgramNode(self, node):
        # 1) collect all struct declarations
        self._pre_declare_structs()
        self._pre_declare_unions()

        # 2) now do your normal code‑gen
        for child in node.child_nodes:
            # includes overslaan
            if isinstance(child, IncludeNode):
                continue
            if hasattr(child, "source_text") and not isinstance(child, CommentNode):
                #als het een define node is skippen
                if isinstance(child, DefineNode):
                    continue
                if self.builder is not None:
                    # We zijn in een functie, dus we moeten de commentaartekst toevoegen aan de builder
                    self.builder.comment(child.source_text)
            self.visit(child)
        # niets retourneren en géén builder hier instellen

    def visit_AddressOfNode(self, node):
        """Visit an AddressOf node (&variable)"""
        child = node.child_nodes[0]

        # Als het een ArrayAccessNode is, bepaal het adres van dat specifieke element
        if type(child).__name__ == "ArrayAccessNode":
            array_name = child.identifier.value
            array_info = self.variables.get(array_name)
            if not array_info:
                print(f"Error: Variable '{array_name}' is not declared.")
                return None

            # Haal alle index-waarden op
            index_values = []
            for idx_node in child.indices:
                idx_val = self.visit(idx_node)
                index_values.append(idx_val)

            # Vraag de pointer op naar het specifieke element (geen load!)
            element_ptr = self.get_array_element_ptr(array_info['ptr'], index_values)
            return element_ptr

        # Zo niet, als het een eenvoudige IdentifierNode is:
        elif hasattr(child, 'value'):
            var_name = child.value
            var_info = self.variables.get(var_name)

            if not var_info:
                print(f"Error: Variable '{var_name}' is not declared.")
                return None

            # Return de pointer (adres) van de variabele zelf
            return var_info['ptr']
        else:
            # Handle complex expressions anders
            result = self.visit(child)
            print("Warning: Taking address of non-variable expression")
            return result

    def visit_DereferenceOfNode(self, node):
        """
        Geef altijd de pointer zelf terug, dus géén self.builder.load().
        De caller (de parent in de AST) beslist of hij wil loaden of storen.
        """
        # Zoek de child (waarschijnlijk een IdentifierNode of nog een DereferenceOfNode)
        pointer = self.visit(node.child_nodes[0])

        if pointer is None:
            print(f"Error: Cannot dereference null pointer")
            return None

        # Als pointer zelf een 'load'-result is, is het al een float of int.
        # Dan moeten we de oorspronkelijke pointervariabele terugvinden.
        # Eenvoudigste aanpak: controleer of pointer.type pointee is.
        if not isinstance(pointer.type, ir.PointerType):
            print("Error: Trying to dereference something that is not a pointer.")
            return None

        # Géén load -> we geven de pointer zélf terug
        return pointer

    def visit_DereferenceAssignmentNode(self, node):
        pointer_expr = self.visit(node.identifier)

        # value_expr is de rechterkant: de nieuwe waarde die moet worden opgeslagen
        value_expr = self.visit(node.expression)

        # Bewaar de waarde in de locatie waar 'pointer_expr' naartoe wijst
        self.builder.store(value_expr, pointer_expr)

        return value_expr

        # In LLVMCodeGenerator.py

    def visit_BlockNode(self, node):  # node is een AST.BlockNode
        pushed_scope = False
        if node.isDifferentScope:
            self.enter_scope()
            pushed_scope = True

        for child_ast_node in node.child_nodes:
            if not self.builder or self.builder.block.is_terminated:
                break

            for ch in getattr(child_ast_node, "child_nodes", []):
                if isinstance(ch, CommentNode):
                    self.visit(ch)

            self._begin_stmt(child_ast_node)
            self.visit(child_ast_node)
            self._end_stmt()


        if pushed_scope:
            self.exit_scope()

        return None

    def visit_DeclarationNode(self, node):
        """Visit a variable declaration with proper alignment"""
        var_name = node.identifier.value
        var_type_str = node.type.value
        is_const = node.type.value.startswith("const")

        # Parse array type if it's an array
        base_type_str, array_dims = parse_array_type(var_type_str)

        # Check for typedefs
        if base_type_str.__contains__("*"):
            base_type_str_temp = base_type_str.replace("*", "").strip()
            if base_type_str_temp in self.typedefs:
                new_type = self.typedefs[base_type_str_temp]
                base_type_str = base_type_str.replace(base_type_str_temp, new_type)
        elif base_type_str in self.typedefs:
            base_type_str = self.typedefs[base_type_str]

        base_llvm_type = self._get_llvm_type(base_type_str)

        if array_dims:
            # Create the array type
            array_type = base_llvm_type
            for dim in reversed(array_dims):
                array_type = ir.ArrayType(array_type, dim)

            # Get appropriate alignment based on type
            if isinstance(base_llvm_type, ir.IntType):
                align = base_llvm_type.width // 8
            elif isinstance(base_llvm_type, ir.PointerType):
                align = 8  # Pointers are typically 8-byte aligned on x86_64
            else:
                align = 4  # Default alignment

            alloca = self.builder.alloca(array_type)
            alloca.align = align

            # Initialize the array if there is an initializer
            if hasattr(node.parent_node, "literal") and type(node.parent_node.literal).__name__ == "ArrayNode":
                initializer = node.parent_node.literal
                init_values = [self.visit(item) for item in initializer.child_nodes]

                if all(isinstance(v, ir.Constant) for v in init_values):
                    constant_array = ir.Constant(array_type, init_values)

                    temp_array = self.builder.alloca(array_type)
                    self.builder.store(constant_array, temp_array)

                    dest_ptr = self.builder.bitcast(alloca, ir.IntType(8).as_pointer())
                    src_ptr = self.builder.bitcast(temp_array, ir.IntType(8).as_pointer())

                    array_size = array_type.get_abi_size(self.target_data)
                    array_size_const = ir.Constant(ir.IntType(64), array_size)

                    i8_ptr_type = ir.IntType(8).as_pointer()
                    memcpy = self.module.declare_intrinsic('llvm.memcpy',
                                                           [i8_ptr_type, i8_ptr_type, ir.IntType(64)])
                    self.builder.call(memcpy, [dest_ptr, src_ptr, array_size_const, ir.Constant(ir.IntType(1), 1)])
                else:
                    # Fallback to runtime stores
                    zero = ir.Constant(ir.IntType(32), 0)
                    for idx, val in enumerate(init_values):
                        gep = self.builder.gep(alloca, [zero, ir.Constant(ir.IntType(32), idx)])
                        self.builder.store(val, gep)

            # Store the variable information including mapping to temp name
            self.variables[var_name] = {
                'ptr': alloca,
                'type': array_type,
                'base_type': base_llvm_type,
                'dims': array_dims,
                'is_const': is_const,
                'align': align
            }
        else:
            # It's a scalar variable
            var_type = base_llvm_type

            if isinstance(var_type, ir.IntType):
                align = var_type.width // 8
            elif isinstance(var_type, ir.PointerType):
                align = 8  # Pointers are typically 8-byte aligned on x86_64
            else:
                align = 4  # Default alignment

            alloca = self.builder.alloca(var_type)
            alloca.align = align

            self.variables[var_name] = {
                'ptr': alloca,
                'type': var_type,
                'is_const': is_const,
                'align': align
            }

        self.define_variable(var_name, alloca)
        return alloca

    def visit_DefinitionNode(self, node):
        """Visit a Definition node"""
        # Visit the declaration part to allocate the variable
        alloca = self.visit(node.declaration)

        # Get the variable name and type information
        var_name = node.declaration.identifier.value
        var_info = self.variables.get(var_name)

        if not var_info:
            print(f"Error: Variable '{var_name}' is not declared.")
            return None

        # Evaluate the expression
        expr_value = self.visit(node.literal)

        var_target_type = var_info['ptr'].type.pointee

        # Bepaal de pointerdiepte van de doelwaarde (het type dat in de variabele moet komen)
        target_depth = self.pointer_depth(var_info['ptr'].type.pointee)
        # Bepaal de pointerdiepte van de uitdrukking
        expr_depth = self.pointer_depth(expr_value.type)

        # Zolang de expressie te "diep" is, voeren we load uit om pointerlagen te verwijderen
        while expr_depth > target_depth:
            expr_value = self.builder.load(expr_value)
            expr_depth = self.pointer_depth(expr_value.type)

        # Check if we need type conversion (e.g., 0 to nullptr)
        if var_info['ptr'].type.pointee != expr_value.type:
            # Handle null pointer initialization (int 0 to pointer null)
            if (isinstance(var_info['ptr'].type.pointee, ir.PointerType) and
                    isinstance(expr_value.type, ir.IntType) and
                    isinstance(expr_value, ir.Constant) and
                    expr_value.constant == 0):
                # Convert 0 to nullptr
                expr_value = ir.Constant(var_info['ptr'].type.pointee, None)
            # Handle boolean to integer conversion
            elif (isinstance(var_info['ptr'].type.pointee, ir.IntType) and var_info['ptr'].type.pointee.width == 32 and
                  isinstance(expr_value.type, ir.IntType) and expr_value.type.width == 1):
                # Convert boolean to integer
                expr_value = self.builder.zext(expr_value, ir.IntType(32))
            # Handle integer to pointer conversion
            elif isinstance(var_info['ptr'].type.pointee, ir.PointerType) and isinstance(expr_value.type, ir.IntType):
                # Convert integer to pointer
                expr_value = self.builder.inttoptr(expr_value, var_info['ptr'].type.pointee)
            # Handle i8 to i32 conversion
            elif (isinstance(var_info['ptr'].type.pointee, ir.IntType) and var_info['ptr'].type.pointee.width == 32 and
                  isinstance(expr_value.type, ir.IntType) and expr_value.type.width == 8):
                # Convert i8 to i32
                expr_value = self.builder.zext(expr_value, ir.IntType(32))

        # Store the value in the variable
        store_instr = self.builder.store(expr_value, var_info['ptr'])
        store_instr.align = var_info['align']

        return expr_value

    def visit_IdentifierNode(self, node):
        var_name = node.value
        var_info = self.get_variable(var_name)

        if not var_info:
            print(f"Error: Variable '{var_name}' is not declared.")
            return None

        # Check if this identifier is being used for struct access
        # If parent is a StructFiledAccessNode and this is the struct_id_node, return the pointer
        if (hasattr(node, 'parent_node') and
                type(node.parent_node).__name__ == 'StructAndUnionFieldAccessNode' and
                node.parent_node.struct_id_node == node):
            return var_info.type.pointee

        # Als het een array is, retourneer de pointer naar het eerste element.
        if isinstance(var_info, ir.ArrayType):
            var_info_type_element = self.variables.get(var_name)['type'].element
            return self.builder.bitcast(var_info, ir.PointerType(var_info_type_element))
        else:
            # Voor scalars, voer een load uit.
            return self.builder.load(var_info)

    def visit_LiteralNode(self, node):
        """Visit a literal node"""
        # Detect the type and create appropriate LLVM constant
        if isinstance(node.value, int):
            if type(node.parent_node).__name__ == CastNode and node.parent_node.type == 'char':
                return ir.Constant(ir.IntType(8), ord(str(node.value)))
            else:
                return ir.Constant(ir.IntType(32), node.value)
        elif isinstance(node.value, float):
            return ir.Constant(ir.FloatType(), node.value)
        elif isinstance(node.value, bool):
            return ir.Constant(ir.IntType(1), int(node.value))
        elif isinstance(node.value, str):
            if len(node.value) == 1:  # Char
                return ir.Constant(ir.IntType(8), ord(node.value))
            else:  # String
                # Create a global string constant
                str_const = ir.GlobalVariable(self.module,
                                              ir.ArrayType(ir.IntType(8), len(node.value) + 1),
                                              name=f".str.{self.function_counter}")
                self.function_counter += 1
                str_const.global_constant = True
                str_const.linkage = 'private'
                str_const.initializer = ir.Constant(
                    ir.ArrayType(ir.IntType(8), len(node.value) + 1),
                    bytearray(node.value.encode('utf8') + b'\0')
                )
                return str_const

        # Default to integer 0
        return ir.Constant(ir.IntType(32), 0)

    def visit_VariableNode(self, node):
        """Visit a variable node"""
        var_name = node.value
        var_info = self.variables.get(var_name)

        if not var_info:
            print(f"Error: Variable '{var_name}' is not declared.")
            return None

        # Load and return the value from the variable
        return self.builder.load(var_info['ptr'])

    def visit_AssignmentNode(self, node):
        """Visit an Assignment node"""
        var_name = node.identifier.value
        var_info = self.variables.get(var_name)

        if not var_info:
            print(f"Error: Variable '{var_name}' is not declared.")
            return None

        # Evaluate the expression
        expr_value = self.visit(node.expression)

        # Store the value in the variable
        self.builder.store(expr_value, var_info['ptr'])

        return expr_value

    def visit_SimpleAssignmentNode(self, node):
        """Visit a SimpleAssignment node"""
        # Handle regular variable assignment
        if type(node.identifier).__name__ == "IdentifierNode":
            var_name = node.identifier.value
            var_info = self.variables.get(var_name)

            if not var_info:
                print(f"Error: Variable '{var_name}' is not declared.")
                return None

            # Evaluate the expression
            expr_value = self.visit(node.expression)

            # Type checking and conversion
            if expr_value.type != var_info['ptr'].type.pointee:
                # Integer width conversion
                if isinstance(expr_value.type, ir.IntType) and isinstance(var_info['ptr'].type.pointee, ir.IntType):
                    if expr_value.type.width < var_info['ptr'].type.pointee.width:
                        expr_value = self.builder.zext(expr_value, var_info['ptr'].type.pointee)
                    elif expr_value.type.width > var_info['ptr'].type.pointee.width:
                        expr_value = self.builder.trunc(expr_value, var_info['ptr'].type.pointee)
                # Integer to pointer conversion
                elif isinstance(expr_value.type, ir.IntType) and isinstance(var_info['ptr'].type.pointee,
                                                                            ir.PointerType):
                    expr_value = self.builder.inttoptr(expr_value, var_info['ptr'].type.pointee)
                # Pointer to integer conversion
                elif isinstance(expr_value.type, ir.PointerType) and isinstance(var_info['ptr'].type.pointee,
                                                                                ir.IntType):
                    expr_value = self.builder.ptrtoint(expr_value, var_info['ptr'].type.pointee)

            # Store the value in the variable
            self.builder.store(expr_value, var_info['ptr'])
            return expr_value

        # Handle array element assignment
        elif type(node.identifier).__name__ == "ArrayAccessNode":
            array_access_node = node.identifier
            var_name = node.identifier.identifier.value
            var_info = self.variables.get(var_name)

            if not var_info:
                print(f"Error: Variable '{var_name}' is not declared.")
                return None

            # Evaluate the expression
            expr_value = self.visit(node.expression)

            # Get the index value
            index_values = []
            if isinstance(array_access_node.indices, list):
                for index_node in array_access_node.indices:
                    index_values.append(self.visit(index_node))
            else:
                index_values.append(self.visit(array_access_node.indices))
            # Get pointer to the specific array element
            element_ptr = self.get_array_element_ptr(var_info['ptr'], index_values)

            # Store the value at that element
            self.builder.store(expr_value, element_ptr)
            return expr_value

        else:
            print(f"Error: Unsupported assignment target {type(node.identifier).__name__}")
            return None

    def visit_AddSubNode(self, node):
        """Visit an AddSub node"""
        left = self.visit(node.leftChild)
        right = self.visit(node.rightChild)

        # Check if left operand is a pointer
        if isinstance(left.type, ir.PointerType):
            if node.value == '+':
                return self.generate_pointer_arithmetic(left, right, "add")
            elif node.value == '-':
                return self.generate_pointer_arithmetic(left, right, "subtract")
        # Check if right operand is a pointer (only valid for addition)
        elif isinstance(right.type, ir.PointerType) and node.value == '+':
            return self.generate_pointer_arithmetic(right, left, "add")
        else:
            # Regular integer addition/subtraction
            if node.value == '+':
                if isinstance(left.type, ir.FloatType) and isinstance(right.type, ir.FloatType):
                    return self.builder.fadd(left, right)
                else:
                    return self.builder.add(left, right)
            elif node.value == '-':
                if isinstance(left.type, ir.FloatType) and isinstance(right.type, ir.FloatType):
                    return self.builder.fsub(left, right)
                else:
                    return self.builder.sub(left, right)

    def visit_MulDivNode(self, node):
        """Visit a MulDiv node"""
        left = self.visit(node.leftChild)
        right = self.visit(node.rightChild)

        # Check for illegal pointer multiplication
        if isinstance(left.type, ir.PointerType) or isinstance(right.type, ir.PointerType):
            if node.value == '*':
                print("Error: Cannot multiply pointers")
                # Return a dummy value to continue compilation
                return ir.Constant(ir.IntType(32), 0)

        if node.value == '*':
            if isinstance(left.type, ir.FloatType) and isinstance(right.type, ir.FloatType):
                return self.builder.fmul(left, right)
            else:
                return self.builder.mul(left, right)
        elif node.value == '/':
            if isinstance(left.type, ir.FloatType) and isinstance(right.type, ir.FloatType):
                return self.builder.fdiv(left, right)
            else:
                return self.builder.sdiv(left, right)

    def visit_ShiftNode(self, node):
        """Visit a Shift node"""
        left = self.visit(node.leftChild)
        right = self.visit(node.rightChild)

        if node.value == '<<':
            return self.builder.shl(left, right)
        elif node.value == '>>':
            return self.builder.ashr(left, right)

    def visit_BitwiseNode(self, node):
        """Visit a BitwiseAnd node"""
        left = self.visit(node.leftChild)
        right = self.visit(node.rightChild)

        if node.value == '&':
            return self.builder.and_(left, right)
        elif node.value == '|':
            return self.builder.or_(left, right)
        elif node.value == '^':
            return self.builder.xor(left, right)

    def visit_RelationalNode(self, node):
        """Visit a Relational node"""
        left = self.visit(node.leftChild)
        right = self.visit(node.rightChild)

        # Check if either operand is a pointer
        if isinstance(left.type, ir.PointerType) or isinstance(right.type, ir.PointerType):
            result = self.generate_pointer_comparison(left, right, node.value)
        # Check if either operand is a float
        elif isinstance(left.type, ir.FloatType) or isinstance(right.type, ir.FloatType):
            # Convert both operands to float if necessary
            if not isinstance(left.type, ir.FloatType):
                left = self.builder.sitofp(left, ir.FloatType())
            if not isinstance(right.type, ir.FloatType):
                right = self.builder.sitofp(right, ir.FloatType())

            # Use fcmp for floating point comparisons
            if node.value == '<':
                result = self.builder.fcmp_ordered('<', left, right)
            elif node.value == '>':
                result = self.builder.fcmp_ordered('>', left, right)
            elif node.value == '<=':
                result = self.builder.fcmp_ordered('<=', left, right)
            elif node.value == '>=':
                result = self.builder.fcmp_ordered('>=', left, right)
            elif node.value == '==':
                result = self.builder.fcmp_ordered('==', left, right)
            elif node.value == '!=':
                result = self.builder.fcmp_ordered('!=', left, right)
        else:
            # Integer comparison
            if node.value == '<':
                result = self.builder.icmp_signed('<', left, right)
            elif node.value == '>':
                result = self.builder.icmp_signed('>', left, right)
            elif node.value == '<=':
                result = self.builder.icmp_signed('<=', left, right)
            elif node.value == '>=':
                result = self.builder.icmp_signed('>=', left, right)
            elif node.value == '==':
                result = self.builder.icmp_signed('==', left, right)
            elif node.value == '!=':
                result = self.builder.icmp_signed('!=', left, right)

        # Convert the boolean result to an integer (i32)
        return self.builder.zext(result, ir.IntType(32))

    def visit_AndOrNode(self, node):
        """Visit an AndOr node"""
        # We need to implement short-circuit evaluation for && and ||
        # Create blocks for the right operand and merge point
        current_block = self.builder.block
        right_operand_block = self.builder.function.append_basic_block(self.get_next_name())
        merge_block = self.builder.function.append_basic_block(self.get_next_name())

        left = self.visit(node.leftChild)

        # Convert to i1 (boolean) if not already
        if left.type != ir.IntType(1):
            left = self.builder.icmp_signed('!=', left, ir.Constant(left.type, 0))

        # Branch conditionally based on the operation
        if node.value == '&&':
            # For AND: only evaluate right if left is true
            self.builder.cbranch(left, right_operand_block, merge_block)
        elif node.value == '||':
            # For OR: only evaluate right if left is false
            self.builder.cbranch(left, merge_block, right_operand_block)

        # Store the current block before moving to right operand
        left_block_end = self.builder.block

        # Right operand evaluation block
        self.builder.position_at_end(right_operand_block)
        right = self.visit(node.rightChild)

        # Convert to i1 (boolean) if not already
        if right.type != ir.IntType(1):
            right = self.builder.icmp_signed('!=', right, ir.Constant(right.type, 0))

        # Branch to merge block
        self.builder.branch(merge_block)
        right_block_end = self.builder.block

        # Merge block
        self.builder.position_at_end(merge_block)
        phi = self.builder.phi(ir.IntType(1))

        if node.value == '&&':
            phi.add_incoming(ir.Constant(ir.IntType(1), 0), left_block_end)
            phi.add_incoming(right, right_block_end)
        elif node.value == '||':
            phi.add_incoming(ir.Constant(ir.IntType(1), 1), left_block_end)
            phi.add_incoming(right, right_block_end)

        # Convert the boolean result to an integer (i32)
        return self.builder.zext(phi, ir.IntType(32))

    def visit_UnaryNode(self, node):
        """Visit a Unary node"""
        child = self.visit(node.child)
        if node.value == '-':
            return self.builder.neg(child)
        elif node.value == '!':
            return self.builder.icmp_signed('==', child, ir.Constant(child.type, 0))
        elif node.value == '~':
            return self.builder.not_(child)

    def visit_PrefixIncDecNode(self, node):
        """Visit a PrefixIncDec node"""
        var_name = node.child.value
        var_info = self.variables.get(var_name)

        if not var_info:
            print(f"Error: Variable '{var_name}' is not declared.")
            return None

        # Get the current value
        current_value = self.builder.load(var_info['ptr'])

        # Check if this is a pointer type
        if isinstance(var_info['type'], ir.PointerType):
            # Pointer increment/decrement
            if node.value == '++':
                new_value = self.generate_pointer_arithmetic(current_value, None, "increment")
            else:  # '--'
                new_value = self.generate_pointer_arithmetic(current_value, None, "decrement")
        else:
            # Regular integer increment/decrement
            if node.value == '++':
                new_value = self.builder.add(current_value, ir.Constant(var_info['type'], 1))
            else:  # '--'
                new_value = self.builder.sub(current_value, ir.Constant(var_info['type'], 1))

        # Store the new value
        self.builder.store(new_value, var_info['ptr'])
        return new_value

    def visit_PostfixIncDecNode(self, node):
        """Visit a PostfixIncDec node"""
        var_name = node.child.value
        var_info = self.variables.get(var_name)

        if not var_info:
            print(f"Error: Variable '{var_name}' is not declared.")
            return None

        # Get the current value
        current_value = self.builder.load(var_info['ptr'])

        # Check if this is a pointer type
        if isinstance(var_info['type'], ir.PointerType):
            # Pointer increment/decrement
            if node.value == '++':
                new_value = self.generate_pointer_arithmetic(current_value, None, "increment")
            else:
                new_value = self.generate_pointer_arithmetic(current_value, None, "decrement")

        else:
            # Perform the increment or decrement
            if node.value == '++':
                new_value = self.builder.add(current_value, ir.Constant(var_info['type'], 1))
            elif node.value == '--':
                new_value = self.builder.sub(current_value, ir.Constant(var_info['type'], 1))

        # Store the new value
        self.builder.store(new_value, var_info['ptr'])
        return current_value

    def visit_ParensNode(self, node):
        """Visit a Parentheses node"""
        return self.visit(node.child)

    def visit_CastNode(self, node):  # TODO: check
        """Visit a Cast node"""
        new_type_str = node.type.value
        new_type = self._get_llvm_type(new_type_str)
        expr_value = self.visit(node.child)

        # === Handle constant cast ===
        if isinstance(expr_value, ir.Constant):
            # Constant integer cast
            if isinstance(expr_value.type, ir.IntType) and isinstance(new_type, ir.IntType):
                # Widening
                if expr_value.type.width < new_type.width:
                    return ir.Constant(new_type, expr_value.constant)
                # Narrowing
                elif expr_value.type.width > new_type.width:
                    if(node.type.value == 'char'):
                        return ir.Constant(new_type, ord(str(expr_value.constant)))
                    else:
                        return ir.Constant(new_type, expr_value.constant)
                else:
                    return expr_value

            # Constant pointer cast (bitcast)
            if isinstance(expr_value.type, ir.PointerType) and isinstance(new_type, ir.PointerType):
                return ir.Constant(new_type, expr_value.constant)

            # Ignore no-op casts
            if expr_value.type == new_type:
                return expr_value

        # === Non-constant cast fallback ===
        if expr_value.type == new_type:
            return expr_value

        # Handle integer to pointer conversion (int to T*)
        if isinstance(expr_value.type, ir.IntType) and isinstance(new_type, ir.PointerType):
            return self.builder.inttoptr(expr_value, new_type)

        # Handle pointer to integer conversion (T* to int)
        if isinstance(expr_value.type, ir.PointerType) and isinstance(new_type, ir.IntType):
            return self.builder.ptrtoint(expr_value, new_type)

        # Handle pointer to pointer conversion (T1* to T2*)
        if isinstance(expr_value.type, ir.PointerType) and isinstance(new_type, ir.PointerType):
            return self.builder.bitcast(expr_value, new_type)

        # Handle boolean to integer conversion
        if isinstance(new_type, ir.IntType) and new_type.width > 1 and \
                isinstance(expr_value.type, ir.IntType) and expr_value.type.width == 1:
            return self.builder.zext(expr_value, new_type)

        # Handle integer to boolean conversion
        if isinstance(new_type, ir.IntType) and new_type.width == 1 and \
                isinstance(expr_value.type, ir.IntType) and expr_value.type.width > 1:
            return self.builder.icmp_signed('!=', expr_value, ir.Constant(expr_value.type, 0))

        # Handle integer width conversions
        if isinstance(expr_value.type, ir.IntType) and isinstance(new_type, ir.IntType):
            if expr_value.type.width < new_type.width:
                return self.builder.zext(expr_value, new_type)
            else:
                return self.builder.trunc(expr_value, new_type)

        # Handle integer to float conversion
        if isinstance(new_type, ir.FloatType) and isinstance(expr_value.type, ir.IntType):
            return self.builder.sitofp(expr_value, new_type)

        # Handle float to integer conversion
        if isinstance(new_type, ir.IntType) and isinstance(expr_value.type, ir.FloatType):
            return self.builder.fptosi(expr_value, new_type)

        # Default fallback
        print(f"Warning: Unsupported cast from {expr_value.type} to {new_type}")
        return expr_value

    def visit_ArrayNode(self, node):
        """
        Verwerk een (genest) array-init. Maakt een LLVM-Constant array van alle elementen.
        child_nodes in node kunnen Expr of ArrayNode zijn (voor geneste initializers).
        """
        # Bouw een lijst van LLVM-Constant-elementen
        element_constants = []
        for child in node.child_nodes:
            if type(child).__name__ == 'ArrayNode':
                # Recursief: sub-array (genest)
                sub_const = self.visit_ArrayNode(child)
                element_constants.append(sub_const)
            else:
                # Normale expressie (LiteralNode, etc.), bezoek die en verwacht een constant
                val = self.visit(child)
                element_constants.append(val)

        # Als er geen child_nodes zijn, return i32 0 of iets dergelijks
        if not element_constants:
            return ir.Constant(ir.IntType(32), 0)

        # Bepaal de basistype en ga na of het sub-arrays zijn of scalars
        first = element_constants[0]

        # Als de eerste al een arraytype is, dan is het een genest array
        if isinstance(first, ir.Constant) and isinstance(first.type, ir.ArrayType):
            # Neem het type van de sub-array
            sub_array_type = first.type
            # Check dat alle sub-arrays compatibel zijn
            for c in element_constants:
                if not isinstance(c, ir.Constant) or c.type != sub_array_type:
                    print("[Error] Inconsistente sub-arraytypen in geneste initializer.")
                    return None
            # Bouw het nieuwe arraytype uit de sub-arrays
            arr_type = ir.ArrayType(sub_array_type, len(element_constants))
            return ir.Constant(arr_type, element_constants)
        else:
            # Anders gaan we ervan uit dat het scalars zijn van dezelfde LLVM-type
            base_type = first.type
            for c in element_constants:
                if c.type != base_type:
                    print("[Error] Inconsistente typen in array-initializer.")
                    return None

            arr_type = ir.ArrayType(base_type, len(element_constants))
            return ir.Constant(arr_type, element_constants)

    def visit_ArrayAccessNode(self, node):
        """
        Bezoek een ArrayAccessNode, bv. a[0], a[i], of a[x][y].
        node.identifier is de IdentifierNode met de naam van het array.
        node.indices is een lijst met index-expressies (LiteralNode, IdentifierNode, etc.).
        """
        array_name = node.identifier.value
        array_info = self.variables.get(array_name)

        if not array_info:
            print(f"Error: Array '{array_name}' is niet gedeclareerd.")
            return None

        # Verwerk alle indexnodes in een Python-lijst van LLVM-waarden
        index_values = []
        for idx_node in node.indices:
            idx_val = self.visit(idx_node)  # Kan int-literal, variabele, etc. zijn
            index_values.append(idx_val)

        # Maak een pointer naar het specifieke element in het array
        element_ptr = self.get_array_element_ptr(array_info['ptr'], index_values)

        # Laad de waarde uit dat element
        return self.builder.load(element_ptr)

    def generate_pointer_arithmetic(self, ptr_value, offset, operation):
        """Generate proper pointer arithmetic using GEP instructions"""
        # For direct increments/decrements like ptr++/ptr--
        if operation in ["increment", "decrement"]:
            idx = 1 if operation == "increment" else -1
            idx_const = ir.Constant(ir.IntType(32), idx)
            return self.builder.gep(ptr_value, [idx_const])

        # Ensure offset is an integer type
        if not isinstance(offset.type, ir.IntType):
            offset = self.builder.ptrtoint(offset, ir.IntType(32))

        # For ptr + expr operations
        if operation == "add":
            return self.builder.gep(ptr_value, [offset])
        elif operation == "subtract":
            # Need to negate the offset for subtraction
            neg_offset = self.builder.neg(offset)
            return self.builder.gep(ptr_value, [neg_offset])

        return None

    def generate_pointer_comparison(self, left, right, op):
        """Generate proper pointer comparison code"""
        # Map C comparison operators to LLVM predicates
        pred_map = {
            "==": "==",
            "!=": "!=",
            "<": "<",
            "<=": "<=",
            ">": ">",
            ">=": ">="
        }

        # If comparing with null/zero
        if self.is_null_value(right):
            return self.builder.icmp_signed(pred_map[op], left, right)

        # For pointer-to-pointer comparisons
        if left.type == right.type:
            return self.builder.icmp_signed(pred_map[op], left, right)

        # Handle type mismatches - need casting
        target_type = self.get_common_pointer_type(left.type, right.type)
        if left.type != target_type:
            left = self.builder.bitcast(left, target_type)
        if right.type != target_type:
            right = self.builder.bitcast(right, target_type)

        return self.builder.icmp_signed(pred_map[op], left, right)

    def is_null_value(self, value):
        """Check if a value is a null pointer constant"""
        # Check for explicit null pointer constant
        if isinstance(value, ir.Constant) and isinstance(value.type, ir.PointerType) and value.constant is None:
            return True

        # Check for integer 0 used as null pointer
        if (isinstance(value, ir.Constant) and isinstance(value.type, ir.IntType) and
                value.constant == 0):
            return True

        return False

    def get_common_pointer_type(self, type1, type2):
        """Find a common pointer type that both types can be cast to"""
        # If both are pointer types
        if isinstance(type1, ir.PointerType) and isinstance(type2, ir.PointerType):
            # If they point to the same type, use that
            if type1.pointee == type2.pointee:
                return type1

            # Otherwise, use void* as a common type
            return ir.PointerType(ir.IntType(8))

        # If only one is a pointer type, return that one
        if isinstance(type1, ir.PointerType):
            return type1
        if isinstance(type2, ir.PointerType):
            return type2

        # Default to i8* (void*) if neither is a pointer
        return ir.PointerType(ir.IntType(8))

    def visit_CommentNode(self, node: CommentNode):
        """Plaats commentaar in IR – in een functie via builder,
           anders eerst in self.comments."""
        lines = node.text.split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                continue

            if self.builder is not None:
                # binnen een functie → gewone inline‑asm comment
                self.builder.comment(line)
            else:
                # buiten functies → later bovenaan module zetten
                self.comments.append(f"; {line}")

    def get_array_element_ptr(self, array_ptr, index):
        """Helper method to get the pointer to an array element"""
        # Create a GEP instruction to get the pointer to the element
        zero = ir.Constant(ir.IntType(32), 0)
        indices = [zero]
        for i in range(len(index)):
            indices.append(index[i])

        return self.builder.gep(array_ptr, indices)

    def _get_llvm_type(self, c_type):
        c_type = c_type.strip()
        # Haal een eventueel 'const ' weg
        if c_type.startswith("const "):
            c_type = c_type[6:].strip()

        # Tel aantal sterretjes
        pointer_count = c_type.count('*')
        base_type_str = c_type.replace('*', '').strip()

        # Check if it's a struct type first
        if base_type_str.startswith("struct"):
            struct_name = base_type_str[6:].strip()
            llvm_struct = self.struct_types.get(struct_name)
            if llvm_struct is not None:
                llvm_type = llvm_struct
            else:
                print(f"Warning: Unknown struct type '{struct_name}', using forward declaration.")
                self.struct_types[struct_name] = ir.IdentifiedStructType(self.module.context, struct_name)

        # Check for union types
        elif base_type_str.startswith("union"):
            union_name = base_type_str[5:].strip()
            llvm_type = self.union_types.get(union_name)
            if llvm_type is None:
                print(f"Warning: Unknown union type '{union_name}', using forward declaration.")
                llvm_type = ir.IdentifiedStructType(self.module.context, f"union_{union_name}")
                self.union_types[union_name] = llvm_type

        # Built-in types
        elif base_type_str == "int":
            llvm_type = ir.IntType(32)
        elif base_type_str == "char":
            llvm_type = ir.IntType(8)
        elif base_type_str == "bool":
            llvm_type = ir.IntType(1)
        elif base_type_str == "float":
            llvm_type = ir.FloatType()
        elif base_type_str == "double":
            llvm_type = ir.DoubleType()
        elif base_type_str == "void":
            llvm_type = ir.VoidType()
        else:
            # Onbekend -> standaard int
            llvm_type = ir.IntType(32)

        # Apply pointer wrapping
        for _ in range(pointer_count):
            llvm_type = ir.PointerType(llvm_type)

        return llvm_type

    def visit_ScanfNode(self, node):
        # Get format string
        format_str = node.format_string.value
        format_name = f"scanf_fmt_{self.name_counter}"
        self.name_counter += 1
        format_const = ir.GlobalVariable(self.module, ir.ArrayType(ir.IntType(8), len(format_str) + 1),
                                         name=format_name)
        format_const.initializer = ir.Constant(ir.ArrayType(ir.IntType(8), len(format_str) + 1),
                                               bytearray(format_str.encode("utf8") + b"\00"))

        # Load arguments
        args = [self.builder.bitcast(format_const, ir.PointerType(ir.IntType(8)))]

        # Process each argument based on format specifiers
        for arg in node.args:
            arg_value = self.visit(arg)

            # If arg_value is not a pointer (in case of AddressOfNode), we have a problem
            if not isinstance(arg_value.type, ir.PointerType):
                print(f"Error: Expected pointer type for scanf argument, got {arg_value.type}")
                # Return a dummy value
                return ir.Constant(ir.IntType(32), 0)

            args.append(arg_value)

        # Call scanf
        return self.builder.call(self.scanf, args)

    def visit_PrintfNode(self, node):
        # 1) Maak de globale constant aan voor de format-string
        format_str = node.format_string.value
        format_name = f"printf_fmt_{self.name_counter}"
        self.name_counter += 1

        str_len = len(format_str) + 1
        string_ty = ir.ArrayType(ir.IntType(8), str_len)
        format_const = ir.GlobalVariable(self.module, string_ty, name=format_name)
        format_const.global_constant = True
        format_const.linkage = 'private'
        format_const.initializer = ir.Constant(
            string_ty,
            bytearray(format_str.encode('utf8') + b'\0')
        )

        # Bitcast naar i8*
        format_ptr = self.builder.bitcast(format_const, ir.PointerType(ir.IntType(8)))

        # 2) Parse de format-specifiers uit de string
        specifiers = []
        i = 0
        while i < len(format_str):
            if format_str[i] == '%' and i + 1 < len(format_str):
                if format_str[i + 1] == '%':
                    i += 2
                    continue
                specifiers.append(format_str[i + 1])
                i += 2
            else:
                i += 1

        # 3) Bouw de argumentenlijst, met casts/promoties per specifier
        args = [format_ptr]
        for idx, arg_node in enumerate(node.args):
            arg_val = self.visit(arg_node)
            if isinstance(arg_val, ir.instructions.CastInstr):
                operands = arg_val.operands
                if operands and isinstance(operands[0], ir.instructions.GEPInstr):
                    gep = operands[0]
                    gep_operands = gep.operands
                    if gep_operands:
                        base_ptr = gep_operands[0]
                        base_type = base_ptr.type.pointee if isinstance(base_ptr.type, ir.PointerType) else None
                        if base_type and hasattr(base_type, 'name') and "union" in base_type.name:
                            arg_val = self.builder.load(arg_val)

            spec = specifiers[idx] if idx < len(specifiers) else None

            # Integer-specifiers: %d, %i, %o, %u, %x, %X -> zorg voor i32
            if spec in ('d', 'i', 'o', 'u', 'x', 'X'):
                # float -> signed int
                if isinstance(arg_val.type, ir.PointerType) and isinstance(arg_val.type.pointee, ir.IntType):
                    # laad één keer het werkelijke int‑waarde uit de pointer
                    arg_val = self.builder.load(arg_val)
                if isinstance(arg_val.type, ir.FloatType) or isinstance(arg_val.type, ir.DoubleType):
                    arg_val = self.builder.fptosi(arg_val, ir.IntType(32))
                # smaller ints -> i32
                if isinstance(arg_val.type, ir.IntType) and arg_val.type.width != 32:
                    if arg_val.type.width < 32:
                        arg_val = self.builder.sext(arg_val, ir.IntType(32))
                    else:
                        arg_val = self.builder.trunc(arg_val, ir.IntType(32))

                # # 2) Is het pointer naar [N x i8]? -> bitcast naar i8*
                # elif (isinstance(pointee, ir.ArrayType) and
                #       isinstance(pointee.element, ir.IntType) and
                #       pointee.element.width == 8):
                #     arg_value = self.builder.bitcast(arg_value, ir.IntType(8).as_pointer())

            # %c -> promoted to int
            elif spec == 'c':
                if isinstance(arg_val.type, ir.IntType) and arg_val.type.width < 32:
                    arg_val = self.builder.zext(arg_val, ir.IntType(32))
                elif isinstance(arg_val.type, ir.PointerType):
                    if isinstance(arg_val.type.pointee, ir.IntType) and arg_val.type.pointee.width == 8:
                        arg_val = self.builder.load(arg_val)

            # %s -> pointer to i8
            elif spec == 's':
                if isinstance(arg_val.type, ir.PointerType):
                    pointee = arg_val.type.pointee
                    if not (isinstance(pointee, ir.IntType) and pointee.width == 8):
                        arg_val = self.builder.bitcast(arg_val, ir.IntType(8).as_pointer())

                    elif isinstance(arg_val.type, ir.ArrayType):
                        pass


                elif isinstance(arg_val, ir.instructions.LoadInstr) and isinstance(arg_val.type, ir.ArrayType):
                    # This is a loaded array value, we need to get a pointer to its first element
                    # First get the pointer that was loaded from
                    array_ptr = arg_val.operands[0]
                    # Create GEP to get pointer to first element (using [0,0] indices)
                    zero = ir.Constant(ir.IntType(32), 0)
                    arg_val = self.builder.gep(array_ptr, [zero, zero])
                    # Ensure it's an i8* for string format specifier
                    if arg_val.type.pointee != ir.IntType(8):
                        arg_val = self.builder.bitcast(arg_val, ir.IntType(8).as_pointer())

            elif spec in ('f', 'F', 'e', 'E', 'g', 'G', 'a', 'A'):

                if isinstance(arg_val.type, ir.IntType):
                    arg_val = self.builder.sitofp(arg_val, ir.DoubleType())
                # float -> double
                elif isinstance(arg_val.type, ir.FloatType):
                    arg_val = self.builder.fpext(arg_val, ir.DoubleType())

            args.append(arg_val)

        # 4) Roep printf aan
        return self.builder.call(self.printf, args)


    def visit_ReturnNode(self, node):
        """Generate LLVM IR code for a return statement"""
        # Visit the return value expression if it exists
        if node.child_nodes:
            return_value = self.visit(node.child_nodes[0])

            # Get the function's return type
            func_return_type = self.builder.function.function_type.return_type

            # Handle type conversions if needed
            if return_value.type != func_return_type:
                # Convert integers
                if isinstance(func_return_type, ir.IntType) and isinstance(return_value.type, ir.IntType):
                    if func_return_type.width < return_value.type.width:
                        return_value = self.builder.trunc(return_value, func_return_type)
                    else:
                        return_value = self.builder.sext(return_value, func_return_type)
                # Convert floats
                elif isinstance(func_return_type, ir.FloatType) and isinstance(return_value.type, ir.FloatType):
                    if func_return_type.width < return_value.type.width:
                        return_value = self.builder.fptrunc(return_value, func_return_type)
                    else:
                        return_value = self.builder.fpext(return_value, func_return_type)
                # Int to float
                elif isinstance(func_return_type, ir.FloatType) and isinstance(return_value.type, ir.IntType):
                    return_value = self.builder.sitofp(return_value, func_return_type)
                # Float to int
                elif isinstance(func_return_type, ir.IntType) and isinstance(return_value.type, ir.FloatType):
                    return_value = self.builder.fptosi(return_value, func_return_type)

            # Generate the return instruction with the value
            return self.builder.ret(return_value)
        else:
            # For void functions (no return value)
            return self.builder.ret_void()

    def _apply_optimizations(self):
        """Apply LLVM optimizations passes to the module"""
        llvm.initialize()
        llvm.initialize_native_target()
        llvm.initialize_native_asmprinter()

        # Create a target machine representing the host
        target = llvm.Target.from_default_triple()
        target_machine = target.create_target_machine()

        # Create a pass manager
        pass_manager = llvm.create_module_pass_manager()

        # Add optimization passes
        pass_manager.add_constant_merge_pass()
        pass_manager.add_dead_arg_elimination_pass()
        pass_manager.add_function_inlining_pass(5)  # Random number
        pass_manager.add_global_dce_pass()
        pass_manager.add_global_optimizer_pass()
        pass_manager.add_ipsccp_pass()
        pass_manager.add_dead_code_elimination_pass()
        pass_manager.add_cfg_simplification_pass()
        pass_manager.add_gvn_pass()
        pass_manager.add_instruction_combining_pass()
        pass_manager.add_licm_pass()
        pass_manager.add_sccp_pass()
        pass_manager.add_sroa_pass()

        # Get the LLVM IR code as a string
        ir_code = str(self.module)

        # Fix invalid bitcast operations in the IR code
        ir_code_lines = ir_code.split('\n')
        fixed_lines = []
        for line in ir_code_lines:
            # Check for invalid bitcast from integer to pointer
            if "bitcast i32 " in line and " to i32*" in line:
                # Replace with proper inttoptr instruction
                fixed_line = line.replace("bitcast i32 ", "inttoptr i32 ")
                fixed_lines.append(fixed_line)
            else:
                fixed_lines.append(line)

        fixed_ir_code = '\n'.join(fixed_lines)

        try:
            binding_module = llvm.parse_assembly(fixed_ir_code)
            pass_manager.run(binding_module)
            # Update the module with optimized IR
            self.module = binding_module
        except RuntimeError as e:
            print(f"Error during optimization: {e}")
            print("Skipping optimization passes.")

    def process_comments(self, ir_code):
        import re
        pattern = re.compile(r'^\s*call void asm sideeffect "(; .+?)", ""\s*\(\)\s*$')

        # 1. Splits in regels en merge zo nodig
        lines = ir_code.splitlines()
        merged_lines = self.merge_inline_asm_lines(lines)

        # 2. Pas daarna je bestaande regex-logica toe
        processed_lines = []
        for line in merged_lines:
            match = pattern.match(line)
            if match:
                comment_line = match.group(1)
                # eventueel extra bewerkingen, bv. '// line X' -> 'line X'
                comment_line = comment_line.replace(';', '; ')
                processed_lines.append(comment_line)
            else:
                processed_lines.append(line)

        return "\n".join(processed_lines)

    def merge_inline_asm_lines(self, ir_lines):
        """
        Als een regel eindigt met '", ""' en de volgende regel enkel '()',
        voeg ze dan samen tot één regel: '", "" ()'
        """
        merged_lines = []
        skip_next = False

        for i, line in enumerate(ir_lines):
            if skip_next:
                skip_next = False
                continue

            # Check of deze regel eindigt met '", ""'
            if line.strip().endswith('", ""'):
                # Kijk naar de volgende regel (als die er is) en check of die alleen '()' bevat
                if i + 1 < len(ir_lines) and ir_lines[i + 1].strip() == '()':
                    # Voeg beide regels samen
                    new_line = line.rstrip() + ' ' + ir_lines[i + 1].strip()
                    merged_lines.append(new_line)
                    skip_next = True
                else:
                    # Zo niet, voeg deze regel gewoon toe
                    merged_lines.append(line)
            else:
                merged_lines.append(line)

        return merged_lines

    def pointer_depth(self, llvm_type):
        depth = 0
        while isinstance(llvm_type, ir.PointerType):
            depth += 1
            llvm_type = llvm_type.pointee
        return depth

    def add_source_comment(self, source_text):
        """Voeg de oorspronkelijke C-broncode toe als opmerkingen in de LLVM IR."""
        if source_text:
            # Splits het in afzonderlijke regels
            lines = source_text.split('\n')
            for line in lines:
                # Verwijder/of vervang speciale tekens zoals aanhalingstekens
                escaped_line = line.replace('"', '\\"')
                self.builder.comment(escaped_line)

    def visit_IfNode(self, node):
        """
        Genereer LLVM IR voor een if-statement, inclusief elif-nodes.
        """
        # Bouw de conditie voor het 'hoofd'-if
        condition_val = self.visit(node.condition)
        condition_val = self.builder.icmp_signed('!=', condition_val, ir.Constant(condition_val.type, 0))

        function = self.builder.block.parent

        # Maak basisblokken voor de then-tak (if-true), eventueel het blok
        # waar we de elifs/else in verder verwerken, en een merge-blok.
        then_block = function.append_basic_block(self.get_next_name())
        merge_block = function.append_basic_block(self.get_next_name())

        # Als er elif of else is, moet je een "next_block" hebben
        # waar je naar springt als de if-conditie niet waar is.
        if node.elif_nodes or node.else_block:
            next_block = function.append_basic_block(self.get_next_name())
        else:
            # Als er geen elif en geen else is, kunnen we direct naar merge
            next_block = merge_block

        # Conditionele sprong van de if: waar -> then_block, onwaar -> next_block
        self.builder.cbranch(condition_val, then_block, next_block)

        # Vul de then-block
        self.builder.position_at_end(then_block)
        self.visit(node.then_block)
        if not self.builder.block.is_terminated:
            self.builder.branch(merge_block)


        # Verwerk nu de reeks elif_nodes (als ze bestaan).
        #
        current_block = next_block
        for idx, elif_node in enumerate(node.elif_nodes):
            self.builder.position_at_end(current_block)

            # Bouw de conditie van deze elif
            elif_condition = self.visit(elif_node.condition)
            elif_condition = self.builder.icmp_signed('!=', elif_condition, ir.Constant(elif_condition.type, 0))

            # Maak een blok voor de then-tak van de elif, en een blok voor de volgende stap
            elif_then_block = function.append_basic_block(self.get_next_name())
            # Gaan we na deze elif nóg een elif doen of een else?
            # Zo ja, maak een nieuw blok voor de volgende stap.
            # Zo niet, spring direct naar merge.
            is_last_elif = (idx == len(node.elif_nodes) - 1)
            if is_last_elif and not node.else_block:
                next_block = merge_block
            else:
                next_block = function.append_basic_block(self.get_next_name())

            self.builder.cbranch(elif_condition, elif_then_block, next_block)

            # Vul de then-block van de elif
            self.builder.position_at_end(elif_then_block)
            self.visit(elif_node.then_block)
            if not self.builder.block.is_terminated:
                self.builder.branch(merge_block)

            # Ga door naar het volgende blok (eventueel nog een elif, anders else of merge)
            current_block = next_block

        #
        # Als er een else_block is, verwerk die nu in current_block
        #
        if node.else_block:
            self.builder.position_at_end(current_block)
            self.visit(node.else_block)
            if not self.builder.block.is_terminated:
                self.builder.branch(merge_block)

        # Tenslotte positioneer de builder in het merge_block
        self.builder.position_at_end(merge_block)
        return None

    def visit_ElseNode(self, node):
        """
        Generate LLVM IR for an else statement.
        """
        # The else node has child nodes which are the statements in the else block
        return self.visit(node.then_block)

    def visit_ElseIfNode(self, node):
        """
        Generate LLVM IR for an else-if statement.
        """
        print(f"Processing ElseIfNode with condition: {node.condition.__class__.__name__}")

        # An else-if is essentially an if statement nested in an else clause
        condition = self.visit(node.condition)
        condition = self.builder.icmp_signed('!=', condition, ir.Constant(condition.type, 0))

        function = self.builder.block.parent
        then_block = function.append_basic_block(self.get_next_name())
        else_block = function.append_basic_block(self.get_next_name())
        merge_block = function.append_basic_block(self.get_next_name())

        self.builder.cbranch(condition, then_block, else_block)

        # Generate code for the then block
        self.builder.position_at_end(then_block)
        self.visit(node.then_block)
        # Add branch to merge block if there's no terminator
        if not self.builder.block.is_terminated:
            self.builder.branch(merge_block)

        # Generate code for the else block
        self.builder.position_at_end(else_block)
        # If there's an else clause (for example, another else-if), visit it
        if node.else_block:  # Gebruik else_block, niet then_block!
            print(f"ElseIfNode has else_block of type: {node.else_block.__class__.__name__}")
            self.visit(node.else_block)
        # Add branch to merge block if there's no terminator
        if not self.builder.block.is_terminated:
            self.builder.branch(merge_block)

        self.builder.position_at_end(merge_block)
        return None

    def visit_WhileNode(self, node):
        """Generate LLVM IR for a while loop or transformed for loop."""
        function = self.builder.block.parent
        current_block = self.builder.block

        # Create the necessary blocks
        condition_block = function.append_basic_block(self.get_next_name() + "_while_cond")
        body_block = function.append_basic_block(self.get_next_name() + "_while_body")
        merge_block = function.append_basic_block(self.get_next_name() + "_while_end")

        # Branch from current block to condition
        if not current_block.is_terminated:
            self.builder.branch(condition_block)

        # Set up condition block
        self.builder.position_at_end(condition_block)
        condition = self.visit(node.condition)

        # Convert to boolean if needed
        if condition.type != ir.IntType(1):
            condition = self.builder.icmp_signed('!=', condition, ir.Constant(condition.type, 0))

        # Create special handling for for-loops vs while loops
        if hasattr(node, 'isForLoop') and node.isForLoop:
            # For loops need an increment block
            increment_block = function.append_basic_block(self.get_next_name() + "_for_inc")
            # Set break and continue targets

            # if type(merge_block.instructions[-1] ).__name__ ==

            self.break_targets.append(merge_block)
            self.continue_targets.append(increment_block)  # continue goes to increment in for loops

            # Branch based on condition
            self.builder.cbranch(condition, body_block, merge_block)

            # Generate body code
            self.builder.position_at_end(body_block)
            self.visit(node.body)

            # If body doesn't terminate, branch to increment
            if not self.builder.block.is_terminated:
                self.builder.branch(increment_block)

            # Generate increment code
            self.builder.position_at_end(increment_block)
            if hasattr(node, 'increment') and node.increment:
                self.visit(node.increment)

            # Branch back to condition
            self.builder.branch(condition_block)
        else:
            # Regular while loop
            self.break_targets.append(merge_block)
            self.continue_targets.append(condition_block)  # continue goes to condition in while loops

            # Branch based on condition
            self.builder.cbranch(condition, body_block, merge_block)

            # Generate body code
            self.builder.position_at_end(body_block)
            self.visit(node.body)

            # If body doesn't terminate, branch back to condition
            if not self.builder.block.is_terminated:
                self.builder.branch(condition_block)

        # Continue after the loop
        self.builder.position_at_end(merge_block)

        # Clean up targets
        self.break_targets.pop()
        self.continue_targets.pop()

        return None

    def visit_DoWhileNode(self, node):
        """Generate LLVM IR for a do-while loop."""
        function = self.builder.block.parent

        # Create the necessary blocks
        body_block = function.append_basic_block(self.get_next_name())
        condition_block = function.append_basic_block(self.get_next_name())
        merge_block = function.append_basic_block(self.get_next_name())

        # Add merge block as break target
        self.break_targets.append(merge_block)
        self.continue_targets.append(condition_block)

        # First, branch to the body block
        self.builder.branch(body_block)

        # Generate code for the body block
        self.builder.position_at_end(body_block)
        self.visit(node.body)

        # Make sure the body block is terminated
        if not self.builder.block.is_terminated:
            self.builder.branch(condition_block)

        # Generate code for the condition block
        self.builder.position_at_end(condition_block)
        condition = self.visit(node.condition)

        # Ensure boolean condition
        if condition.type != ir.IntType(1):
            condition = self.builder.icmp_signed('!=', condition, ir.Constant(condition.type, 0))

        # Branch based on condition
        self.builder.cbranch(condition, body_block, merge_block)

        # Position builder at the merge point
        self.builder.position_at_end(merge_block)

        # Clean up
        self.break_targets.pop()
        self.continue_targets.pop()

        return None

    def visit_BreakNode(self, node):
        if not self.break_targets:
            # Deze foutafhandeling is al goed, maar je zou kunnen overwegen
            # een Exception te raisen i.p.v. None terug te geven als je dat elders ook doet.
            print("Error: Break statement used outside of a loop or switch.")
            # Afhankelijk van hoe je errors wilt propageren, kun je hier een Exception raisen.
            # Voor nu laten we het None teruggeven, maar zorg dat de builder in een valide staat blijft.
            # Als er geen break_target is, is er geen valide plek om naartoe te springen.
            # Misschien is het beter om hier te stoppen of een duidelijke LLVM error te genereren.
            # Voor nu, als er geen target is, doen we niets met de builder.
            return None

        # Alleen een branch toevoegen als het huidige blok nog niet is afgesloten
        if self.builder and not self.builder.block.is_terminated:
            self.builder.branch(self.break_targets[-1])
        else:
            # Als het blok al getermineerd is (bijv. door een return ervoor),
            # hoeven we geen nieuwe branch te maken. De control flow is al weg.
            pass


        # Maak een nieuw blok voor eventuele code die syntactisch na de break komt.
        # Dit blok is onbereikbaar in de normale flow.
        # Positioneer de builder naar dit nieuwe blok en sluit het af met 'unreachable'.
        # Dit zorgt ervoor dat LLVM IR valide blijft.
        if self.builder: # Zorg ervoor dat er een actieve builder is
            dead_block_name = self.get_next_name() + ".dead_after_break"
            dead_block = self.builder.function.append_basic_block(name=dead_block_name)
            self.builder.position_at_end(dead_block)
            self.builder.unreachable() # BELANGRIJK: Termineer dit onbereikbare blok

        return None # Break statement genereert geen waarde

    def visit_ContinueNode(self, node):
        if not self.continue_targets:
            # Net als bij break, overweeg de error handling strategie.
            print("Error: Continue statement used outside of a loop.")
            return None

        # Alleen een branch toevoegen als het huidige blok nog niet is afgesloten
        if self.builder and not self.builder.block.is_terminated:
            self.builder.branch(self.continue_targets[-1])
        else:
            pass

        # Maak een nieuw onbereikbaar blok en sluit het af.
        if self.builder:
            dead_block_name = self.get_next_name() + ".dead_after_continue"
            dead_block = self.builder.function.append_basic_block(name=dead_block_name)
            self.builder.position_at_end(dead_block)
            self.builder.unreachable() # BELANGRIJK: Termineer dit onbereikbare blok

        return None # Continue statement genereert geen waarde

    def _llvm_fun_type(self, ret_type_node, param_decl_nodes):
        """Return llvmlite.ir.FunctionType bij gegeven AST-typen."""
        ret_ty = self._get_llvm_type(ret_type_node.value)

        llvm_param_tys = []
        for p in param_decl_nodes:
            base, dims = parse_array_type(p.type.value)
            if dims:  # T arr[]  ->  T*
                llvm_param_tys.append(
                    ir.PointerType(self._get_llvm_type(base))
                )
            else:
                llvm_param_tys.append(
                    self._get_llvm_type(p.type.value)
                )

        return ir.FunctionType(ret_ty, llvm_param_tys)

    def visit_FunctionDeclarationNode(self, node):
        """
        Prototype zonder body; alleen in de module opnemen als nog niet aanwezig.
        """
        fname = node.function_name.value
        if fname in self.functions:  # al eerder gemaakt
            return self.functions[fname]

        ftype = self._llvm_fun_type(node.return_type, node.args)
        func = ir.Function(self.module, ftype, name=fname)
        func.linkage = "external"
        self.functions[fname] = func
        return func

    def visit_FunctionDefinitionNode(self, node):
        fname = node.function_name.value

        # -------- 1  prototype ophalen of maken --------
        if fname in self.functions:
            func = self.functions[fname]
            if func.is_declaration is False:  # dubbel gedefinieerd
                raise RuntimeError(f"functie '{fname}' al gedefinieerd")
            # signatuur check
            if func.function_type != self._llvm_fun_type(node.return_type,
                                                         node.parameters):
                raise TypeError(f"signature‐mismatch bij '{fname}'")
        else:
            ftype = self._llvm_fun_type(node.return_type, node.parameters)
            func = ir.Function(self.module, ftype, name=fname)
            self.functions[fname] = func
        func.linkage = "dso_local"

        # -------- 2  entry-blok + scopes --------
        entry_bb = func.append_basic_block("entry")
        old_builder, old_func = self.builder, self.current_function
        old_scopes, old_vars = self.scopes, self.variables

        self.builder = ir.IRBuilder(entry_bb)
        self.current_function = func
        self.scopes = [{}]
        self.variables = {}

        # -------- 3  parameters op de stack --------
        for idx, param_decl in enumerate(node.parameters):
            llvm_param = func.args[idx]
            llvm_param.name = param_decl.identifier.value

            alloca = self.builder.alloca(llvm_param.type, name=llvm_param.name)
            alloca.align = max(llvm_param.type.get_abi_alignment(self.target_data), 1)
            self.builder.store(llvm_param, alloca)

            self.define_variable(llvm_param.name, alloca)

            self.variables[llvm_param.name] = {
                "ptr": alloca,
                "type": llvm_param.type,
                "is_const": False,
                "align": alloca.align,
            }
        # -------- 4  functie-body --------
        self.visit(node.body)

        # implicit return (C-style)
        if not self.builder.block.is_terminated:
            rty = func.function_type.return_type
            if isinstance(rty, ir.VoidType):
                self.builder.ret_void()
            else:
                zero = ir.Constant(rty, None) if isinstance(rty, ir.PointerType) \
                    else ir.Constant(rty, 0)
                self.builder.ret(zero)

        # -------- 5  restore vorige builder/scope --------
        self.builder, self.current_function = old_builder, old_func
        self.scopes, self.variables = old_scopes, old_vars
        return func

    def visit_FunctionCallNode(self, node):
        fname = node.function_name.value
        if fname not in self.functions:
            raise RuntimeError(f"onbekende functie '{fname}'")

        callee = self.functions[fname]
        arg_vals = [self.visit(a) for a in node.parameters]

        # simpele promoties/int<->ptr casts
        fixed_args = []
        for given, expect in zip(arg_vals, callee.function_type.args):
            if given.type == expect:
                fixed_args.append(given);
                continue

            # int breedte
            if isinstance(given.type, ir.IntType) and isinstance(expect, ir.IntType):
                casted = self.builder.zext(given, expect) if \
                    given.type.width < expect.width else \
                    self.builder.trunc(given, expect)
                fixed_args.append(casted);
                continue

            # int ↔ pointer
            if isinstance(given.type, ir.IntType) and isinstance(expect, ir.PointerType):
                fixed_args.append(self.builder.inttoptr(given, expect));
                continue
            if isinstance(given.type, ir.PointerType) and isinstance(expect, ir.IntType):
                fixed_args.append(self.builder.ptrtoint(given, expect));
                continue

            # laatste redmiddel: bitcast
            fixed_args.append(self.builder.bitcast(given, expect))

        return self.builder.call(callee, fixed_args)
    # def add_ret_to_merge_block(self, merge_block):
    #     if not merge_block.instructions or not isinstance(merge_block.instructions[-1], ir.ReturnInstr):
    #         # Add a return instruction to the merge block
    #         self.builder.position_at_end(merge_block)
    #         self.builder.ret_void()

    def visit_StructNode(self, node):
        """Visit a Struct node"""
        # Validate that the node has members
        if not hasattr(node, 'members') or not node.members:
            print(f"Error: Struct '{node.name}' has no members.")
            return None

        struct_name = node.name
        struct_type = self.struct_types.get(struct_name)

        self.define_struct_type(struct_name, struct_type.elements)

        if not struct_type:
            print(f"Error: Struct '{struct_name}' not found in pre-declared types.")
            return None

        # Create a global variable for the struct
        struct_var = ir.GlobalVariable(self.module, struct_type, name=f'struct_{node.name}')
        struct_var.linkage = 'internal'  # Set linkage to internal for local use

        # Create properly formatted initializer values
        initializer_values = []
        for element_type in struct_type.elements:
            if isinstance(element_type, ir.PointerType):
                initializer_values.append(ir.Constant(element_type, None))
            elif isinstance(element_type, ir.ArrayType):
                # Initialize arrays with zeroes
                array_size = element_type.count
                array_element_type = element_type.element
                initializer_values.append(ir.Constant(element_type, [ir.Constant(array_element_type, 0)] * array_size))
            else:
                initializer_values.append(ir.Constant(element_type, 0))

        # Create a proper struct constant with these values
        struct_initializer = ir.Constant(struct_type, initializer_values)
        struct_var.initializer = struct_initializer

        # Store the struct in the variables dictionary for later use
        self.variables[node.name] = {'ptr': struct_var, 'type': struct_type}
        return struct_var

    def define_struct_type(self, struct_name, field_types):
        """Define a struct type at the module level"""
        struct_type = ir.global_context.get_identified_type(f"struct_{struct_name}")

        struct_type.set_body(*field_types)

        self.struct_types[struct_name] = struct_type

        return struct_type


    def visit_StructMemberNode(self, node):
        """Visit a StructMember node"""
        # Validate that the parent node and struct name exist
        if not hasattr(node, 'parent_node') or not node.parent_node:
            print("Error: Struct member access requires a parent node.")
            return None

        struct_name = node.parent_node.name
        struct_var = self.variables.get(struct_name)

        if not struct_var:
            print(f"Error: Struct '{struct_name}' is not declared.")
            return None

        # Validate that the struct has a pointer
        if 'ptr' not in struct_var:
            print(f"Error: Struct '{struct_name}' does not have a pointer.")
            return None

        struct_ptr = struct_var['ptr']

        # Validate that the member index is within bounds
        if not hasattr(node, 'member_index') or node.member_index < 0:
            print(f"Error: Invalid member index for struct '{struct_name}'.")
            return None

        # Access the member using GEP (GetElementPtr)
        try:
            member_ptr = self.builder.gep(struct_ptr, [
                ir.Constant(ir.IntType(32), 0),  # First index for the struct
                ir.Constant(ir.IntType(32), node.member_index)  # Index for the member
            ])
        except Exception as e:
            print(f"Error: Failed to access member index {node.member_index} of struct '{struct_name}': {e}")
            return None

        # Load the value of the member
        try:
            return self.builder.load(member_ptr)
        except Exception as e:
            print(f"Error: Failed to load member index {node.member_index} of struct '{struct_name}': {e}")
            return None

    def visit_StructAndUnionFieldAssignmentNode(self, node):
        """Field assignment for both Structs and Unions"""
        left = self.visit(node.child_nodes[0])
        right = self.visit(node.child_nodes[1])

        self.builder.store(right, left)
        return None


    def visit_StructAndUnionFieldAccessNode(self, node):
        """Unified handler for field access in Structs and Unions (with optional array indexing)"""
        array_access = False
        array_indices_values = []

        # Extract struct/union and field identifiers
        struct_or_union_id_node = node.struct_id_node
        field_id_node = node.field_id_node
        struct_or_union_name = struct_or_union_id_node.value
        field_name = None

        if isinstance(field_id_node, ArrayAccessNode):
            field_name = field_id_node.identifier.value
            array_access = True

            for index_expr in field_id_node.indices:
                index_val = self.visit(index_expr)
                # Handle loaded values (from variables) and constants
                if isinstance(index_val, ir.LoadInstr):
                    array_indices_values.append(index_val)
                elif isinstance(index_val, ir.Constant) and isinstance(index_val.type, ir.IntType):
                    array_indices_values.append(index_val)
                elif hasattr(index_expr, 'value') and isinstance(index_expr.value, int):
                    array_indices_values.append(ir.Constant(ir.IntType(32), index_expr.value))
                else:
                    try:
                        int_val = int(index_val)
                        array_indices_values.append(ir.Constant(ir.IntType(32), int_val))
                    except (ValueError, TypeError):
                        print(f"Error: Array index must be an integer, got {index_val}")
                        return None
        else:
            field_name = field_id_node.value

        # Get struct/union info
        info = self.variables.get(struct_or_union_name)
        if not info or 'ptr' not in info or 'type' not in info:
            print(f"Error: '{struct_or_union_name}' is not declared properly.")
            return None

        var_ptr = info['ptr']
        var_type = info['type']
        field_index = getattr(node, 'index', -1)

        try:
            # UNION: GEP [0,0] and bitcast to correct member pointer type
            if 'union' in var_type.name:
                member_type = self._get_union_member_type(struct_or_union_name, field_name)
                raw_ptr = self.builder.gep(var_ptr, [
                    ir.Constant(ir.IntType(32), 0),
                    ir.Constant(ir.IntType(32), 0)
                ])
                final_ptr = self.builder.bitcast(raw_ptr, member_type.as_pointer())

            # STRUCT: GEP to specific field index
            else:
                if field_index == -1:
                    print(f"Error: Field '{field_name}' not found in struct '{struct_or_union_name}'.")
                    return None

                indices = [
                    ir.Constant(ir.IntType(32), 0),
                    ir.Constant(ir.IntType(32), field_index)
                ]
                final_ptr = self.builder.gep(var_ptr, indices, name=f"{struct_or_union_name}.{field_name}")

            # Handle optional array access on the field
            if array_access:
                additional_indices = [ir.Constant(ir.IntType(32), 0)] + array_indices_values
                element_ptr = self.builder.gep(final_ptr, additional_indices,
                                               name=f"{struct_or_union_name}.{field_name}.element")
                return element_ptr

            return final_ptr

        except Exception as e:
            print(f"Error accessing '{field_name}' in '{struct_or_union_name}': {e}")
            return None

    def visit_StructAndUnionPointerAssignmentNode(self, node):
        """Pointer assignment for Structs and Unions"""
        left = self.visit(node.child_nodes[0])
        right = self.visit(node.child_nodes[1])

        # Check if left is a pointer
        if not left or not isinstance(left.type, ir.PointerType):
            print(f"Error: Left side of assignment is not a pointer.")
            return None

        if left.type.pointee != right.type:
            print(f"Type mismatch: can't store {right.type} into {left.type}")
            return None

        self.builder.store(right, left)

        # # Handle struct or union pointer assignment
        # struct_or_union_info = self.variables.get(left.name)
        #
        # if not struct_or_union_info:
        #     print(f"Error: Variable '{left.name}' is not declared.")
        #     # return None
        #
        # struct_or_union_type = struct_or_union_info['type']
        #
        # if isinstance(struct_or_union_type, ir.LiteralStructType):
        #     self.builder.store(right, left)
        # else:
        #     print(f"Error: '{left.name}' is neither a struct nor a union.")
        #     return None

        return None

    def visit_StructAndUnionPointerAccessNode(self, node):
        """Unified pointer field access for Structs and Unions (supports arrays)"""
        array_access = False
        array_indices_values = []

        struct_or_union_ptr_var = node.struct_id_node.value
        field_id_node = node.field_id_node

        # Determine field name and array access
        if isinstance(field_id_node, ArrayAccessNode):
            field_name = field_id_node.identifier.value
            array_access = True
            for index_expr in field_id_node.indices:
                index_val = self.visit(index_expr)
                if isinstance(index_val, ir.LoadInstr):
                    array_indices_values.append(index_val)
                elif isinstance(index_val, ir.Constant) and isinstance(index_val.type, ir.IntType):
                    array_indices_values.append(index_val)
                elif hasattr(index_expr, 'value') and isinstance(index_expr.value, int):
                    array_indices_values.append(ir.Constant(ir.IntType(32), index_expr.value))
                else:
                    try:
                        int_val = int(index_val)
                        array_indices_values.append(ir.Constant(ir.IntType(32), int_val))
                    except (ValueError, TypeError):
                        print(f"Error: Array index must be an integer, got {index_val}")
                        return None
        else:
            field_name = field_id_node.value

        # Get variable info
        ptr_info = self.variables.get(struct_or_union_ptr_var)
        if not ptr_info or 'ptr' not in ptr_info or 'type' not in ptr_info:
            print(f"Error: Variable '{struct_or_union_ptr_var}' is not declared properly.")
            return None

        # Load the actual struct or union pointer
        ptr_ptr = ptr_info['ptr']
        actual_ptr = self.dereference_to_struct(ptr_ptr)

        if not isinstance(ptr_info['type'], ir.PointerType):
            print(f"Error: Variable '{struct_or_union_ptr_var}' is not a pointer.")
            return None

        pointee_type = ptr_info['type'].pointee
        if not isinstance(pointee_type, (ir.LiteralStructType, ir.IdentifiedStructType)):
            print(f"Error: Variable '{struct_or_union_ptr_var}' does not point to a struct or union.")
            return None

        field_index = getattr(node, 'index', -1)
        if field_index == -1:
            print(f"Error: Field '{field_name}' not found in '{struct_or_union_ptr_var}'.")
            return None

        try:
            # UNION: always access [0, 0] and bitcast
            if 'union' in pointee_type.name:
                member_type = self._get_union_member_type(struct_or_union_ptr_var, field_name)
                raw_ptr = self.builder.gep(actual_ptr, [
                    ir.Constant(ir.IntType(32), 0),
                    ir.Constant(ir.IntType(32), 0)
                ])
                final_ptr = self.builder.bitcast(raw_ptr, member_type.as_pointer())

            # STRUCT: GEP directly to field index
            else:
                final_ptr = self.builder.gep(actual_ptr, [
                    ir.Constant(ir.IntType(32), 0),
                    ir.Constant(ir.IntType(32), field_index)
                ], name=f"{struct_or_union_ptr_var}->{field_name}")

            # Optional array indexing
            if array_access:
                additional_indices = [ir.Constant(ir.IntType(32), 0)] + array_indices_values
                element_ptr = self.builder.gep(final_ptr, additional_indices,
                                               name=f"{struct_or_union_ptr_var}->{field_name}.element")
                return element_ptr

            return final_ptr

        except Exception as e:
            print(f"Error accessing '{field_name}' via pointer in '{struct_or_union_ptr_var}': {e}")
            return None

    def dereference_to_struct(self, ptr_value):
        """
        Recursively dereference a pointer to get the struct type.
        """
        current_ptr = ptr_value

        while isinstance(current_ptr.type.pointee, ir.PointerType):
            current_ptr = self.builder.load(current_ptr)
        return current_ptr

    def visit_UnionNode(self, node):
        """Visit a Union node"""
        # Validate that the node has members
        if not hasattr(node, 'members') or not node.members:
            print(f"Error: Union '{node.name}' has no members.")
            return None

        union_name = node.name
        union_type = self.union_types.get(union_name)

        if not union_type:
            print(f"Error: Union '{union_name}' not found in pre-declared types.")
            return None

        # Define the union type (this includes its members)
        self.define_union_type(union_name, union_type.elements)

        # Create a global variable for the union
        union_var = ir.GlobalVariable(self.module, union_type, name=f'union_{union_name}')
        union_var.linkage = 'internal'  # Set linkage to internal for local use

        # Store the union member names
        self.union_member_names[union_name] = [member.identifier_node.value for member in node.members]

        # Create properly formatted initializer values
        initializer_values = []
        for element_type in union_type.elements:
            if isinstance(element_type, ir.PointerType):
                initializer_values.append(ir.Constant(element_type, None))
            elif isinstance(element_type, ir.ArrayType):
                # Initialize arrays with zeroes
                array_size = element_type.count
                array_element_type = element_type.element
                initializer_values.append(ir.Constant(element_type, [ir.Constant(array_element_type, 0)] * array_size))
            else:
                initializer_values.append(ir.Constant(element_type, 0))

        # Create a proper union constant with these values
        union_initializer = ir.Constant(union_type, initializer_values)
        union_var.initializer = union_initializer

        # Store the union in the variables dictionary for later use
        self.variables[node.name] = {'ptr': union_var, 'type': union_type}
        return union_var

    def define_union_type(self, union_name, field_types):
        """Define a union type at the module level"""
        union_type = ir.global_context.get_identified_type(f"union_{union_name}")

        union_type.set_body(*field_types)

        self.union_types[union_name] = union_type

        return union_type

    def visit_UnionMemberNode(self, node):
        """Visit a UnionMember node (all members share the same address)"""
        if not hasattr(node, 'parent_node') or not node.parent_node:
            print("Error: Union member access requires a parent node.")
            return None

        union_name = node.parent_node.name
        union_var = self.variables.get(union_name)

        if not union_var or 'ptr' not in union_var or 'type' not in union_var:
            print(f"Error: Union variable '{union_name}' is not properly declared.")
            return None

        union_ptr = union_var['ptr']
        union_type = union_var['type']

        # Member name (e.g., 'f' in d.f)
        field_name = node.member_name

        # Lookup the member's LLVM type using the union type
        member_type = self._get_union_member_type(union_type.name, field_name)
        if member_type is None:
            return None

        try:
            raw_ptr = self.builder.gep(union_ptr, [
                ir.Constant(ir.IntType(32), 0),
                ir.Constant(ir.IntType(32), 0)
            ])

            # Bitcast to the desired member type's pointer
            cast_ptr = self.builder.bitcast(raw_ptr, ir.PointerType(member_type), name="union_cast")
            cast_ptr._is_union_access = True

            # Load the member
            return self.builder.load(cast_ptr)

        except Exception as e:
            print(f"Error: Failed to access union member: {e}")
            return None

    def _get_union_member_type(self, union_type_name, field_name):
        """
        Given a union type name and a member field name, return the LLVM type of the field.
        This assumes self.union_types maps union names to a list of (field_name, type_str).
        """
        union_info = self.union_types.get(union_type_name)
        clean_name = ""
        if not union_info:
            if self.variables.get(union_type_name):
                union_type_name = self.variables[union_type_name]['type'].name
                clean_name = union_type_name.removeprefix("union_")
                union_info = self.union_types.get(clean_name)

        if self.union_member_names[clean_name]:
            counter = 0
            for name in self.union_member_names[clean_name]:
                if name == field_name:
                    type_str = str(union_info.elements[counter])
                    return self._get_llvm_type(type_str)
                counter += 1

        print(f"Error: Field '{field_name}' not found in union '{union_type_name}'.")
        return None

    def visit_EnumNode(self, node):
        return None

    def visit_TypedefNode(self, node):
        """Typedef declaration"""
        self.typedefs[node.identifier_node.value] = node.type_node.value
        return None

    def _begin_stmt(self, ast_node):
        """
        Call vlak vóór je een statement bezoekt.
        We strippen inline‑comments zodat ze niet dubbel
        worden toegevoegd (ze zitten al in CommentNodeʼs).
        """
        raw = getattr(ast_node, "source_text", None)
        if raw is None:
            self._pending_comment = None
            self._instr_idx_before = len(self.builder.block.instructions)
            return

        # alles na // … of /* … */ wegknippen
        # 1) éénregelige  //‑comment
        raw = re.sub(r"//.*?$", "", raw)
        # 2) inline  /* … */
        raw = re.sub(r"/\*.*?\*/", "", raw)

        # als er nog wat code‑tekst overblijft, bewaren;
        # anders zetten we _pending_comment op None
        stripped = raw.strip()
        self._pending_comment = stripped if stripped else None
        self._instr_idx_before = len(self.builder.block.instructions)

    def _end_stmt(self):
        """Call vlak ná het statement.  Plakt comment na 1e nieuwe instr."""
        if not self._pending_comment:
            return

        block = self.builder.block
        new_instrs = block.instructions[self._instr_idx_before:]

        if new_instrs:  # er is echt code gegenereerd
            first = new_instrs[0]
            self.builder.position_after(first)

            escaped = self._pending_comment.replace('"', r'\"')

            # NEW: guarantee single‑line comments
            for line in escaped.split('\n'):
                line = line.strip()
                if line:  # skip blank lines
                    self.builder.comment(line)

            self.builder.position_at_end(block)

        self._pending_comment = None