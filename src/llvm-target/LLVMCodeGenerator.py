import os
from typing import Dict, Any, List, Optional

class LLVMCodeGenerator:
    """Generates LLVM IR code from an AST"""

    def __init__(self, ast, output_file=None):
        self.ast = ast
        self.output_file = output_file
        self.code = []
        self.indent_level = 0
        self.temp_counter = 0
        self.label_counter = 0
        self.variables = {}  # Symbol table
        self.current_function = None

    def generate(self) -> str:
        """Generate LLVM IR code from the AST"""
        # Add standard LLVM header
        self._add_llvm_header()

        # Visit the AST
        self.visit(self.ast)

        # Get the complete LLVM IR code
        llvm_code = "\n".join(self.code)

        # Write to file if specified
        if self.output_file:
            with open(self.output_file, 'w') as f:
                f.write(llvm_code)

        return llvm_code

    def _add_llvm_header(self):
        """Add standard LLVM IR header"""
        self.code.append('; ModuleID = \'main\'')
        self.code.append('source_filename = "main.c"')
        self.code.append('target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"')
        self.code.append('target triple = "x86_64-pc-linux-gnu"')
        self.code.append('')

    def _get_new_temp(self) -> str:
        """Generate a new temporary variable name"""
        temp = f"%t{self.temp_counter}"
        self.temp_counter += 1
        return temp

    def _get_new_label(self) -> str:
        """Generate a new label name"""
        label = f"label{self.label_counter}"
        self.label_counter += 1
        return label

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
        if hasattr(node, 'children'):
            for child in node.children:
                self.visit(child)

    def visit_Program(self, node):
        """Visit the root Program node"""
        for child in node.children:
            self.visit(child)

    def visit_FunctionDefinition(self, node):
        """Visit a function definition node"""
        # Extract function name and return type
        function_name = node.name if hasattr(node, 'name') else "main"
        return_type = node.return_type if hasattr(node, 'return_type') else "i32"

        # Convert return type to LLVM type
        llvm_return_type = self._get_llvm_type(return_type)

        # Set current function
        self.current_function = function_name

        # Function parameters
        params = []
        if hasattr(node, 'params') and node.params:
            for param in node.params:
                param_type = self._get_llvm_type(param.type)
                params.append(f"{param_type} {param.name}")

        # Function declaration
        self.code.append(f"define {llvm_return_type} @{function_name}({', '.join(params)}) {{")
        self.indent_level += 1

        # Function body
        if hasattr(node, 'body'):
            self.visit(node.body)

        # Add return statement if not present
        if not self.code[-1].strip().startswith('ret '):
            self.code.append(f"{' ' * self.indent_level * 2}ret {llvm_return_type} 0")

        # Close function
        self.indent_level -= 1
        self.code.append("}")
        self.code.append("")

        # Reset current function
        self.current_function = None

    def visit_Block(self, node):
        """Visit a block of statements"""
        for child in node.children:
            self.visit(child)

    def visit_VariableDeclaration(self, node):
        """Visit a variable declaration"""
        var_name = node.name
        var_type = self._get_llvm_type(node.type)
        is_const = hasattr(node, 'is_const') and node.is_const

        # Allocate space for the variable
        alloca_instruction = f"{' ' * self.indent_level * 2}%{var_name} = alloca {var_type}, align {self._get_alignment(var_type)}"
        self.code.append(alloca_instruction)

        # Store the variable information
        self.variables[var_name] = {
            'name': f"%{var_name}",
            'type': var_type,
            'is_const': is_const
        }

        # Initialize if there's an initializer
        if hasattr(node, 'initializer') and node.initializer:
            init_value = self.visit(node.initializer)
            store_instruction = f"{' ' * self.indent_level * 2}store {var_type} {init_value}, {var_type}* %{var_name}, align {self._get_alignment(var_type)}"
            self.code.append(store_instruction)

    def visit_BinaryExpression(self, node):
        """Visit a binary expression"""
        # Visit the left and right operands
        left = self.visit(node.left)
        right = self.visit(node.right)

        # Get the operation type
        op = node.operator

        # Get result type (assuming same as operands for simplicity)
        result_type = self._infer_type(node.left)  # Simplified type inference

        # Generate LLVM instruction based on operator
        if op == '+':
            instruction = 'add'
        elif op == '-':
            instruction = 'sub'
        elif op == '*':
            instruction = 'mul'
        elif op == '/':
            if 'float' in result_type or 'double' in result_type:
                instruction = 'fdiv'
            else:
                instruction = 'sdiv'  # Signed division
        elif op == '%':
            instruction = 'srem'  # Signed remainder
        elif op == '<':
            if 'float' in result_type or 'double' in result_type:
                instruction = 'fcmp olt'
            else:
                instruction = 'icmp slt'  # Signed less than
            result_type = 'i1'  # Boolean result
        elif op == '>':
            if 'float' in result_type or 'double' in result_type:
                instruction = 'fcmp ogt'
            else:
                instruction = 'icmp sgt'  # Signed greater than
            result_type = 'i1'  # Boolean result
        elif op == '==':
            if 'float' in result_type or 'double' in result_type:
                instruction = 'fcmp oeq'
            else:
                instruction = 'icmp eq'
            result_type = 'i1'  # Boolean result
        else:
            # Default case
            instruction = 'add'

        # Get a new temporary variable
        temp = self._get_new_temp()

        # Generate the instruction
        llvm_type = self._get_llvm_type(result_type)
        instruction_line = f"{' ' * self.indent_level * 2}{temp} = {instruction} {llvm_type} {left}, {right}"
        self.code.append(instruction_line)

        return temp


    def visit_Identifier(self, node):
        """Visit an identifier node"""
        var_name = node.name

        if var_name in self.variables:
            var_info = self.variables[var_name]
            var_type = var_info['type']

            # Load the value from the variable
            temp = self._get_new_temp()
            load_instruction = f"{' ' * self.indent_level * 2}{temp} = load {var_type}, {var_type}* {var_info['name']}, align {self._get_alignment(var_type)}"
            self.code.append(load_instruction)

            return temp
        else:
            # This might be a function call or a global variable
            print(f"Warning: Undefined identifier '{var_name}'")
            return f"@{var_name}"  # Return as a global reference

    def visit_IntegerLiteral(self, node):
        """Visit an integer literal node"""
        return str(node.value)

    def visit_FloatLiteral(self, node):
        """Visit a float literal node"""
        # LLVM requires specific float format
        return str(float(node.value))

    def visit_StringLiteral(self, node):
        """Visit a string literal node"""
        # Escape the string for LLVM
        escaped_str = node.value.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\0A')

        # Create a global string constant
        str_name = f"@.str.{len(self.code)}"
        self.code.insert(1, f'{str_name} = private unnamed_addr constant [{len(node.value) + 1} x i8] c"{escaped_str}\\00", align 1')

        # Return a pointer to the string
        return str_name

    def visit_BooleanLiteral(self, node):
        """Visit a boolean literal node"""
        return "1" if node.value else "0"

    def visit_UnaryExpression(self, node):
        """Visit a unary expression"""
        operand = self.visit(node.operand)
        op = node.operator
        result_type = self._infer_type(node.operand)
        llvm_type = self._get_llvm_type(result_type)

        temp = self._get_new_temp()

        if op == '-':
            # Negation
            if 'float' in llvm_type or 'double' in llvm_type:
                instruction = f"{temp} = fneg {llvm_type} {operand}"
            else:
                instruction = f"{temp} = sub {llvm_type} 0, {operand}"
        elif op == '!':
            # Logical not
            instruction = f"{temp} = icmp eq {llvm_type} {operand}, 0"
            temp2 = self._get_new_temp()
            self.code.append(f"{' ' * self.indent_level * 2}{instruction}")
            instruction = f"{temp2} = zext i1 {temp} to i32"
            temp = temp2
        else:
            print(f"Warning: Unsupported unary operator '{op}'")
            return operand

        self.code.append(f"{' ' * self.indent_level * 2}{instruction}")
        return temp

    def visit_AssignmentExpression(self, node):
        """Visit an assignment expression"""
        # Get the right-hand side value
        right_value = self.visit(node.right)

        # Get the left-hand side identifier
        if hasattr(node.left, 'name'):
            var_name = node.left.name
            if var_name in self.variables:
                var_info = self.variables[var_name]

                if var_info['is_const']:
                    print(f"Error: Cannot assign to const variable '{var_name}'")
                    return right_value

                var_type = var_info['type']
                # Store the value to the variable
                store_instruction = f"{' ' * self.indent_level * 2}store {var_type} {right_value}, {var_type}* {var_info['name']}, align {self._get_alignment(var_type)}"
                self.code.append(store_instruction)
                return right_value
            else:
                print(f"Error: Undefined variable '{var_name}' in assignment")
                return right_value
        else:
            print("Error: Left-hand side of assignment is not an identifier")
            return right_value

    def visit_ReturnStatement(self, node):
        """Visit a return statement"""
        if hasattr(node, 'expression') and node.expression:
            return_value = self.visit(node.expression)
            return_type = self._infer_type(node.expression)
            llvm_type = self._get_llvm_type(return_type)
        else:
            return_value = "0"  # Default return value
            llvm_type = "i32"  # Default return type

        self.code.append(f"{' ' * self.indent_level * 2}ret {llvm_type} {return_value}")

    def visit_IfStatement(self, node):
        """Visit an if statement"""
        # Generate labels
        then_label = self._get_new_label()
        else_label = self._get_new_label()
        end_label = self._get_new_label()

        # Evaluate the condition
        condition = self.visit(node.condition)

        # Convert condition to i1 if needed
        if not hasattr(node.condition, 'operator') or node.condition.operator not in ['<', '>', '==', '!=', '<=', '>=']:
            temp = self._get_new_temp()
            self.code.append(f"{' ' * self.indent_level * 2}{temp} = icmp ne i32 {condition}, 0")
            condition = temp

        # Branch based on condition
        self.code.append(f"{' ' * self.indent_level * 2}br i1 {condition}, label %{then_label}, label %{else_label}")

        # Then block
        self.code.append(f"{then_label}:")
        self.visit(node.then_branch)
        self.code.append(f"{' ' * self.indent_level * 2}br label %{end_label}")

        # Else block
        self.code.append(f"{else_label}:")
        if hasattr(node, 'else_branch') and node.else_branch:
            self.visit(node.else_branch)
        self.code.append(f"{' ' * self.indent_level * 2}br label %{end_label}")

        # End block
        self.code.append(f"{end_label}:")

    def visit_WhileLoop(self, node):
        """Visit a while loop"""
        # Generate labels
        condition_label = self._get_new_label()
        body_label = self._get_new_label()
        end_label = self._get_new_label()

        # Jump to condition
        self.code.append(f"{' ' * self.indent_level * 2}br label %{condition_label}")

        # Condition block
        self.code.append(f"{condition_label}:")
        condition = self.visit(node.condition)

        # Convert condition to i1 if needed
        if not hasattr(node.condition, 'operator') or node.condition.operator not in ['<', '>', '==', '!=', '<=', '>=']:
            temp = self._get_new_temp()
            self.code.append(f"{' ' * self.indent_level * 2}{temp} = icmp ne i32 {condition}, 0")
            condition = temp

        # Branch based on condition
        self.code.append(f"{' ' * self.indent_level * 2}br i1 {condition}, label %{body_label}, label %{end_label}")

        # Body block
        self.code.append(f"{body_label}:")
        self.visit(node.body)
        self.code.append(f"{' ' * self.indent_level * 2}br label %{condition_label}")

        # End block
        self.code.append(f"{end_label}:")

    def visit_ForLoop(self, node):
        """Visit a for loop"""
        # Generate labels
        init_label = self._get_new_label()
        condition_label = self._get_new_label()
        body_label = self._get_new_label()
        update_label = self._get_new_label()
        end_label = self._get_new_label()

        # Initialize
        self.code.append(f"{' ' * self.indent_level * 2}br label %{init_label}")
        self.code.append(f"{init_label}:")
        if hasattr(node, 'initialization') and node.initialization:
            self.visit(node.initialization)
        self.code.append(f"{' ' * self.indent_level * 2}br label %{condition_label}")

        # Condition
        self.code.append(f"{condition_label}:")
        if hasattr(node, 'condition') and node.condition:
            condition = self.visit(node.condition)
            # Convert condition to i1 if needed
            temp = self._get_new_temp()
            self.code.append(f"{' ' * self.indent_level * 2}{temp} = icmp ne i32 {condition}, 0")
            condition = temp
        else:
            condition = "1"  # Always true if no condition

        self.code.append(f"{' ' * self.indent_level * 2}br i1 {condition}, label %{body_label}, label %{end_label}")

        # Body
        self.code.append(f"{body_label}:")
        self.visit(node.body)
        self.code.append(f"{' ' * self.indent_level * 2}br label %{update_label}")

        # Update
        self.code.append(f"{update_label}:")
        if hasattr(node, 'update') and node.update:
            self.visit(node.update)
        self.code.append(f"{' ' * self.indent_level * 2}br label %{condition_label}")

        # End
        self.code.append(f"{end_label}:")

    def visit_FunctionCall(self, node):
        """Visit a function call"""
        function_name = node.name if hasattr(node, 'name') else node.function.name

        # Process arguments
        args = []
        arg_types = []
        if hasattr(node, 'arguments') and node.arguments:
            for arg in node.arguments:
                arg_value = self.visit(arg)
                arg_type = self._infer_type(arg)
                llvm_type = self._get_llvm_type(arg_type)
                args.append(f"{llvm_type} {arg_value}")
                arg_types.append(llvm_type)

        # Assume return type for now (should be determined from function definition)
        return_type = "i32"  # Default to int

        # Generate call instruction
        temp = self._get_new_temp()
        call_instruction = f"{' ' * self.indent_level * 2}{temp} = call {return_type} @{function_name}({', '.join(args)})"
        self.code.append(call_instruction)

        return temp

    def _infer_type(self, node):
        """Infer the type of an AST node"""
        if node is None:
            return "void"

        node_type = type(node).__name__

        if node_type == "IntegerLiteral":
            return "int"
        elif node_type == "FloatLiteral":
            return "float"
        elif node_type == "StringLiteral":
            return "char*"
        elif node_type == "BooleanLiteral":
            return "bool"
        elif node_type == "Identifier":
            if node.name in self.variables:
                # Extract type from variable info
                var_type = self.variables[node.name]['type']
                if var_type == "i32":
                    return "int"
                elif var_type == "float":
                    return "float"
                return var_type
            return "int"  # Default
        elif node_type == "BinaryExpression":
            left_type = self._infer_type(node.left)
            right_type = self._infer_type(node.right)

            # Simple type promotion rules
            if left_type == "float" or right_type == "float":
                return "float"
            return "int"
        elif node_type == "UnaryExpression":
            return self._infer_type(node.operand)
        elif node_type == "FunctionCall":
            # For simplicity, assume int return type
            return "int"

        return "int"  # Default type

    def _get_llvm_type(self, c_type):
        """Convert C type to LLVM type"""
        if c_type == "int":
            return "i32"
        elif c_type == "char":
            return "i8"
        elif c_type == "float":
            return "float"
        elif c_type == "double":
            return "double"
        elif c_type == "void":
            return "void"
        elif c_type == "bool":
            return "i1"
        elif c_type == "i32":
            return "i32"  # Already LLVM type
        elif c_type == "i8":
            return "i8"  # Already LLVM type
        elif c_type == "i1":
            return "i1"  # Already LLVM type
        elif "*" in c_type:  # Pointer type
            base_type = c_type.replace("*", "").strip()
            return f"{self._get_llvm_type(base_type)}*"

        # Default to i32 for unknown types
        return "i32"

    def _get_alignment(self, llvm_type):
        """Get alignment for LLVM type"""
        if llvm_type == "i32":
            return 4
        elif llvm_type == "i8":
            return 1
        elif llvm_type == "i1":
            return 1
        elif llvm_type == "float":
            return 4
        elif llvm_type == "double":
            return 8
        elif llvm_type.endswith("*"):  # Pointer
            return 8  # 8-byte alignment for pointers on 64-bit systems

        # Default
        return 4

