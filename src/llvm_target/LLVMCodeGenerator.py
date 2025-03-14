import llvmlite.ir as ir
import llvmlite.binding as llvm
import os


class LLVMCodeGenerator:
    """Generates LLVM IR code from an AST using llvmlite"""

    def __init__(self, ast, output_file=None):
        self.ast = ast
        self.output_file = output_file

        # Extract source filename from output file
        if output_file:
            input_file = os.path.basename(output_file.split('.')[0] + '.c')
        else:
            input_file = "test.c"

        # Initialize llvmlite structures
        self.module = ir.Module(name=input_file)

        self.module.source_filename = input_file

        self.module.data_layout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"
        self.module.triple = "x86_64-pc-linux-gnu"

        # Create builder (will be set in function contexts)
        self.builder = None

        # Symbol table for variables and functions
        self.variables = {}
        self.current_function = None
        self.function_counter = 0

        # Initialize LLVM
        llvm.initialize()
        llvm.initialize_native_target()
        llvm.initialize_native_asmprinter()

    def generate(self):
        """Generate LLVM IR code from the AST"""
        # Visit the AST
        self.visit(self.ast.root)

        # Get the complete LLVM IR code
        llvm_code = str(self.module)

        # Write to file if specified
        if self.output_file:
            with open(self.output_file, 'w') as f:
                f.write(llvm_code)

        return llvm_code

    def visit(self, node):
        """Visit an AST node and dispatch to the appropriate method"""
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

    def visit_ProgramNode(self, node):
        """Visit the root Program node"""
        # Define main function
        main_func_type = ir.FunctionType(ir.IntType(32), [])
        main_func = ir.Function(self.module, main_func_type, name="main")

        # Add function attributes
        main_func.attributes.add("noinline")
        main_func.attributes.add("nounwind")
        main_func.attributes.add("optnone")
        main_func.attributes.add("uwtable")

        # Create entry block
        entry_block = main_func.append_basic_block(name="entry")
        self.builder = ir.IRBuilder(entry_block)

        # Store main function as current function
        self.current_function = main_func

        # Visit all child nodes
        for child in node.child_nodes:
            self.visit(child)

        # Add return 0 if not already added
        if not entry_block.is_terminated:
            self.builder.ret(ir.Constant(ir.IntType(32), 0))

        return main_func

    def visit_Block(self, node):
        """Visit a block of statements"""
        last_result = None
        for child in node.child_nodes:
            last_result = self.visit(child)
        return last_result

    def visit_DeclarationNode(self, node):
        """Visit a variable declaration"""
        var_name = node.identifier.value
        var_type = self._get_llvm_type(node.type.value)
        is_const = hasattr(node, 'is_const') and node.is_const

        # Allocate space for the variable
        alloca = self.builder.alloca(var_type, name=var_name)

        # Store the variable information
        self.variables[var_name] = {
            'ptr': alloca,
            'type': var_type,
            'is_const': is_const
        }

        # Initialize if there's an initializer
        if hasattr(node, 'initializer') and node.initializer:
            init_value = self.visit(node.initializer)
            self.builder.store(init_value, alloca)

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

        # Store the value in the variable
        self.builder.store(expr_value, var_info['ptr'])

        return expr_value

    def visit_LiteralNode(self, node):
        """Visit a literal node"""
        # Detect the type and create appropriate LLVM constant
        if isinstance(node.value, int):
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
        pass

    def visit_AddSubNode(self, node):
        """Visit an AddSub node"""
        left = self.visit(node.leftChild)
        right = self.visit(node.rightChild)

        if node.value == '+':
            return self.builder.add(left, right)
        elif node.value == '-':
            return self.builder.sub(left, right)

    def visit_MulDivNode(self, node):
        """Visit a MulDiv node"""
        left = self.visit(node.leftChild)
        right = self.visit(node.rightChild)

        if node.value == '*':
            return self.builder.mul(left, right)
        elif node.value == '/':
            return self.builder.sdiv(left, right)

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


    def visit_IdentifierNode(self, node):
        """Visit an Identifier node"""
        var_name = node.value
        var_info = self.variables.get(var_name)

        if not var_info:
            print(f"Error: Variable '{var_name}' is not declared.")
            return None

        return self.builder.load(var_info['ptr'], name=var_name)



    def _get_llvm_type(self, c_type):
        """Convert C type to LLVM type"""
        if c_type == "int":
            return ir.IntType(32)
        elif c_type == "char":
            return ir.IntType(8)
        elif c_type == "float":
            return ir.FloatType()
        elif c_type == "double":
            return ir.DoubleType()
        elif c_type == "void":
            return ir.VoidType()
        elif c_type == "bool":
            return ir.IntType(1)
        elif "*" in c_type:  # Pointer type
            base_type = c_type.replace("*", "").strip()
            return ir.PointerType(self._get_llvm_type(base_type))

        # Default to i32 for unknown types
        return ir.IntType(32)
