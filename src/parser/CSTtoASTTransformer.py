from src.antlr_files.GrammarParser import GrammarParser
from src.antlr_files.GrammarVisitor import GrammarVisitor
from src.parser.TreeNode import *
from src.parser.AST import AST

class SymbolTable:
    def __init__(self, function_name):
        self.function_name = function_name
        self.symbols = {}

    def define_symbol(self, var_name, var_type):
        if self.is_defined(var_name):
            print(f"\033[91mERROR: Variable '{var_name}' is already defined in function '{self.function_name}'.\033[0m")
        self.symbols[var_name] = var_type

    def is_defined(self, var_name):
        return var_name in self.symbols

    def __repr__(self):
        return f"SymbolTable({self.function_name}): {self.symbols}"


class CSTtoASTTransformer(GrammarVisitor):  # new Visitor
    def __init__(self):
        self.ast = None
        self.folding = None

        # per functienaam (als je later meer functies hebt).
        self.symbol_tables = {}
        self.current_function = None

        self.type_ranks = {
            'char': 0,
            'int': 1,
            'float': 2
        }

    def transform(self, tree, folding=False):
        self.folding = folding

        ast = TreeNode()
        ast.value = "Program"
        result = self.visit(tree)
        [ast.append_child(child) for child in result]
        self.ast = AST(ast)
        for func, table in self.symbol_tables.items():
            print(f"Symbol Table voor functie '{func}': {table}")

        return self.ast

    def visitStart(self, ctx: GrammarParser.StartContext):
        # Voorbeeld: we noemen de main function "main" en maken een symbol table aan.
        self.current_function = "main"
        self.symbol_tables[self.current_function] = SymbolTable(self.current_function)

        result = self.visit(ctx.mainFunction())
        return result

    def visitMainFunction(self, ctx: GrammarParser.MainFunctionContext):
        statements = []
        for statement in ctx.statement():
            statements.append(self.visit(statement))
        return statements

    def visitLiteralSupport(self, ctx: GrammarParser.LiteralSupportContext):
        node = LiteralNode(ctx.getText())
        t = self.infer_type(node)

        if isinstance(node.value, int):
            if t == 'float':
                node.value = float(node.value)
            elif t == 'char':
                node.value = chr(node.value)
        elif isinstance(node.value, float):
            if t == 'int':
                node.value = int(node.value)
            elif t == 'char':
                node.value = chr(int(node.value))
        elif isinstance(node.value, str):
            if t == 'int':
                node.value = int(node.value)
            elif t == 'float':
                node.value = float(node.value)
            elif t == 'char':
                node.value = node.value

        return node

    def visitStatement(self, ctx: GrammarParser.StatementContext):
        return self.visit(ctx.getChild(0))

    def visitAddressOf(self, ctx: GrammarParser.AddressOfContext):
        varNode = IdentifierNode(ctx.ID().getText())
        return AddressOfNode(varNode)

    def visitDerefenceOf(self, ctx: GrammarParser.DerefenceOfContext):
        varNode = IdentifierNode(ctx.ID().getText())
        return DereferenceOfNode(varNode)

    def visitAddSub(self, ctx: GrammarParser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:

            left = self.cast_to_literal(left)
            right = self.cast_to_literal(right)

            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '+':
                    node = LiteralNode(left.value + right.value)
                elif operator == '-':
                    node = LiteralNode(left.value - right.value)
        if node is None:
            node = AddSubNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitMulDiv(self, ctx: GrammarParser.MulDivContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '*':
                    node = LiteralNode(left.value * right.value)
                elif operator == '%':
                    node = LiteralNode(left.value % right.value)
                elif operator == '/':
                    if right.value != 0:
                        node = LiteralNode(left.value // right.value)
                    else:
                        raise ZeroDivisionError("Division by zero is not allowed.")
        if node is None:
            node = MulDivNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitParens(self, ctx: GrammarParser.ParensContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding and isinstance(child, LiteralNode):
            node = child
        if node is None:
            node = ParensNode(child)
        self.ast = node
        return node

    def visitUnary(self, ctx: GrammarParser.UnaryContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            if isinstance(child, LiteralNode):
                if ctx.getChild(0).getText() == '-':
                    node = LiteralNode(-child.value)
                elif ctx.getChild(0).getText() == '~':
                    node = LiteralNode(~child.value)
                elif ctx.getChild(0).getText() == '!':
                    node = LiteralNode(not child.value)
                else:
                    node = child
        if node is None:
            if isinstance(child, LiteralNode):
                if ctx.getChild(0).getText() == '-':
                    node = UnaryNode("-", child)
                elif ctx.getChild(0).getText() == '~':
                    node = UnaryNode("~", child)
                elif ctx.getChild(0).getText() == '!':
                    node = UnaryNode("!", child)
                else:
                    node = UnaryNode("+", child)
        return node

    def visitPower(self, ctx: GrammarParser.PowerContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                node = LiteralNode(left.value ** right.value)
        if node is None:
            node = PowerNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitRelational(self, ctx: GrammarParser.RelationalContext):
        left = self.visit(ctx.getChild(0))
        right = self.visit(ctx.getChild(2))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '<':
                    node = LiteralNode(left.value < right.value)
                elif operator == '>':
                    node = LiteralNode(left.value > right.value)
                elif operator == '<=':
                    node = LiteralNode(left.value <= right.value)
                elif operator == '>=':
                    node = LiteralNode(left.value >= right.value)
                elif operator == '==':
                    node = LiteralNode(left.value == right.value)
                elif operator == '!=':
                    node = LiteralNode(left.value != right.value)
        if node is None:
            node = RelationalNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitAndOr(self, ctx: GrammarParser.AndOrContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == "&&":
                    node = LiteralNode(True if left.value and right.value else False)
                elif operator == "||":
                    node = LiteralNode(True if left.value or right.value else False)
        if node is None:
            node = AndOrNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitShift(self, ctx: GrammarParser.ShiftContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '<<':
                    node = LiteralNode(left.value << right.value)
                elif operator == '>>':
                    node = LiteralNode(left.value >> right.value)
        if node is None:
            node = ShiftNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitBitwise(self, ctx: GrammarParser.BitwiseContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)


        node = None
        if self.folding:
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '&':
                    node = LiteralNode(left.value & right.value)
                elif operator == '|':
                    node = LiteralNode(left.value | right.value)
                elif operator == '^':
                    node = LiteralNode(left.value ^ right.value)
        if node is None:
            node = BitwiseNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitSimpleAssignment(self, ctx: GrammarParser.SimpleAssignmentContext):
        identifier = IdentifierNode(ctx.ID().getText())

        self.check_identifier_defined(identifier)
        expression = self.visit(ctx.expr())

        # Now apply implicit conversion so that expression matches the variable's type
        var_type = self.get_symbol_type_for_id(identifier.value)
        expr_type = self.infer_type(expression)
        if var_type and expr_type:
            if self.type_ranks[expr_type] < self.type_ranks[var_type]:
                # expression is less rich -> cast up
                expression = CastNode(TypeNode(var_type), expression)
            # If expression is more rich (float -> int) you could either do a forced cast,
            # or produce a warning. For example:
            elif self.type_ranks[expr_type] > self.type_ranks[var_type]:
                # Possibly do a forced cast down
                expression = CastNode(TypeNode(var_type), expression)

        return SimpleAssignmentNode(identifier, expression)

    def visitDereferenceAssignment(self, ctx: GrammarParser.DereferenceAssignmentContext):
        identifier = IdentifierNode(ctx.ID().getText())
        starNode = DereferenceOfNode(identifier)
        expression = self.visit(ctx.expr())
        return DereferenceAssignmentNode(starNode, expression)

    def visitIdentifier(self, ctx: GrammarParser.IdentifierContext):
        variable_name = ctx.getText()
        return IdentifierNode(variable_name)

    def visitPrefixIncDec(self, ctx: GrammarParser.PrefixIncDecContext):
        identifier = IdentifierNode(ctx.ID().getText())
        return PrefixIncDecNode(ctx.getChild(0).getText(), identifier)

    def visitPostfixIncDec(self, ctx: GrammarParser.PostfixIncDecContext):
        identifier = IdentifierNode(ctx.ID().getText())
        return PostfixIncDecNode(ctx.getChild(1).getText(), identifier)

    def visitDefinition(self, ctx: GrammarParser.DeclarationContext):
        # decNode = DeclarationNode(type_node, id_node)
        decNode = self.visit(ctx.getChild(0))  # e.g. "int d"
        exprNode = self.visit(ctx.getChild(2))  # e.g. "10" or "d" or some expression

        # Check if the identifier is already defined in the current function
        if isinstance(exprNode, IdentifierNode):
            self.check_identifier_defined(exprNode)

        # decNode.type_node.value is the declared type, e.g. "float" or "int"
        declared_type = decNode.type.value
        if declared_type.startswith("const "):
            declared_type = declared_type.replace("const ", "")

        # Infer the expression's type
        expr_type = self.infer_type(exprNode)

        if declared_type and expr_type:
            declared_rank = self.type_ranks[declared_type]
            expr_rank = self.type_ranks[expr_type]

            # If the expression is narrower or wider than what we declared, cast.
            # Typically you'd cast "up" if the declared type is richer, or cast "down" if the declared type is less rich.
            # So let's do it consistently with your assignment logic:
            if expr_rank < declared_rank:
                # e.g. expr is 'char' or 'int' and declared is 'float' -> cast up
                exprNode = CastNode(TypeNode(declared_type), exprNode)
            elif expr_rank > declared_rank:
                # e.g. expr is 'float' but declared is 'int' -> cast down
                exprNode = CastNode(TypeNode(declared_type), exprNode)

        if self.folding:
            if isinstance(exprNode, CastNode):
                exprNode = self.cast_to_literal(exprNode)

        # Return a new DefinitionNode that ties the DeclarationNode and the (possibly casted) expression
        return DefinitionNode(decNode, exprNode)

    def visitDeclaration(self, ctx: GrammarParser.DeclarationContext):
        if ctx.getChild(0).getText() == 'const':
            type_node = self.visit(ctx.getChild(1))
            type_node.value = 'const ' + type_node.value  #TODO: make more elegant
            id_node = self.visitConst(ctx.getChild(2))
        else:
            id_node = IdentifierNode(ctx.ID().getText())
            type_node = self.visit(ctx.getChild(0))

        if self.current_function is not None and (
            isinstance(id_node, IdentifierNode) or isinstance(id_node, ConstNode)
        ):
            st = self.symbol_tables[self.current_function]
            st.define_symbol(id_node.value, type_node.value)
        else:
            self.check_identifier_defined(id_node)

        return DeclarationNode(type_node, id_node)

    def visitType(self, ctx: GrammarParser.TypeContext):
        return TypeNode(ctx.getText())

    def visitConst(self, ctx: GrammarParser.ConstContext):
        return ConstNode(ctx.getText())

    def visitCast(self, ctx: GrammarParser.CastContext):
        child = self.visit(ctx.expr())
        type_node = self.visit(ctx.type_())
        return CastNode(type_node, child)

    def check_identifier_defined(self, identifier_node):
        '''
        gebruikt bij assignment om te kijken ofdat de variable al bestaat in de symbol table en ofdat het een const is
        '''
        if self.current_function is not None:
            st = self.symbol_tables[self.current_function]
            var_name = identifier_node.value
            if not st.is_defined(var_name):
                print(f"\033[91mError: Variable '{var_name}' is not declared in function '{self.current_function}'. "
                      "Assignment not allowed.\033[0m")
            # kijkt ofdat de variable een const is of niet
            elif "const" in st.symbols[var_name]:
                print(f"\033[91mError: Variable '{var_name}' is a constant in function '{self.current_function}'. "
                      "Assignment not allowed.\033[0m")

    def get_symbol_type_for_id(self, var_name):
        """
        Fetch the type of a variable from the symbol table (ignoring 'const ' prefix if any).
        """
        if self.current_function in self.symbol_tables:
            st = self.symbol_tables[self.current_function]
            if var_name in st.symbols:
                # e.g. "const int" -> strip off "const " if present
                t = st.symbols[var_name]
                if t.startswith("const "):
                    t = t.replace("const ", "")
                return t
        return None

    def infer_type(self, node):
        """
        Returns the 'char', 'int', or 'float' string if determinable,
        else returns None as fallback.
        """
        # 1) If it's a literal node
        if isinstance(node, LiteralNode):
            if type(node.value) is str:
                text = node.value
                # If it looks like a character literal: 'a'
                if len(text) >= 2 and text.startswith("\'") and text.endswith("\'"):
                    return 'char'
                # If it looks like a float (very naive check for a '.')
                if '.' in text:
                    # can confirm it's float by trying float(...)
                    # but let's do a minimal approach
                    return 'float'
                # Otherwise assume int
                return 'int'
            else:
                # If it's an int or float, we can determine the type
                if type(node.value) is int:
                    return 'int'
                if type(node.value) is float:
                    return 'float'

        # 2) If it's an identifier node
        if isinstance(node, IdentifierNode):
            return self.get_symbol_type_for_id(node.value)

        # 3) If it's a cast node, the node's type is the cast's target type
        if isinstance(node, CastNode):
            # if it's something like "const int", remove 'const '
            cast_type = node.type.value
            if cast_type.startswith("const "):
                cast_type = cast_type.replace("const ", "")
            return cast_type

        # 4) If it's a binary node (AddSub, etc.), the type is the
        #    richer type of the left/right.
        #    So we do a small recursion.
        if isinstance(node, (AddSubNode, MulDivNode, PowerNode,
                             RelationalNode, AndOrNode, ShiftNode,
                             BitwiseNode)):
            left_type = self.infer_type(node.leftChild)
            right_type = self.infer_type(node.rightChild)
            return self.richer_type(left_type, right_type)

        # 5) If it's a unary node, typically the type is the same
        #    as the child's type (for ~, +, -). For '!' we might say 'int'.
        if isinstance(node, UnaryNode):
            op = node.operator
            child_type = self.infer_type(node.operand)
            if op == '!':
                # Typically the result of '!' is int (0 or 1).
                return 'int'
            return child_type

        if isinstance(node, ParensNode):
            return self.infer_type(node.child)

        # 6) For AddressOfNode or DereferenceOfNode, you'd need pointer logic.
        #    We'll skip that for now, or just assume it's an int if you want.

        # Fallback
        return None

    def richer_type(self, t1, t2):
        """
        Return the "richer" (wider) type among t1 or t2, e.g. 'float' wins over 'int'.
        If either is None, return the other. If both None, return None.
        """
        if not t1:
            return t2
        if not t2:
            return t1
        if self.type_ranks[t1] >= self.type_ranks[t2]:
            return t1
        else:
            return t2

    def unify_types(self, left_node, right_node):
        left_type = self.infer_type(left_node)
        right_type = self.infer_type(right_node)

        # Als we niet kunnen bepalen, doe niets
        if not left_type or not right_type:
            return left_node, right_node

        # --- Extra: 'char' wordt direct 'int' ---
        # Zo boots je C's integer promotion na.
        # Eventueel: als je 'char' ontdekt, cast je die kant naar 'int'.
        if left_type == 'char':
            left_node = CastNode(TypeNode('int'), left_node)
            left_type = 'int'
        if right_type == 'char':
            right_node = CastNode(TypeNode('int'), right_node)
            right_type = 'int'
        # -----------------------------------------

        left_rank = self.type_ranks[left_type]
        right_rank = self.type_ranks[right_type]

        # Ranks: char=0, int=1, float=2
        if left_rank < right_rank:
            left_node = CastNode(TypeNode(right_type), left_node)
        elif left_rank > right_rank:
            right_node = CastNode(TypeNode(left_type), right_node)

        return left_node, right_node

    def parse_literal(self, text):
        """
        Helper used in folding.
        Tries to parse the text as int or float, or char.
        """
        if type(text) is str:
            text = text.strip()
            # char literal check
            if len(text) >= 2 and text.startswith("'") and text.endswith("'"):
                c = text[1:-1]  # the char in between
                return ord(c)  # return its ASCII integer for arithmetic
        # try float
        elif type(text) is float:
            try:
                return float(text)
            except ValueError:
                pass
        # else assume int
        try:
            return int(text)
        except ValueError:
            return 0  # fallback


    def change_type(self, node, new_type):
        """
        Change the type of a node to a new type.
        """
        if isinstance(node, LiteralNode):
            # If it's a literal, try to parse it as the new type
            new_value = self.parse_literal(node.value)
            if new_type == 'char':
                # Convert the integer to a character
                new_value = chr(new_value)
            if new_type == 'int':
                # Convert the float to an integer
                new_value = int(new_value)
            if new_type == 'float':
                # Convert the integer to a float
                new_value = float(new_value)
            # Update the node's value
            node.value = new_value
        elif isinstance(node, CastNode):
            # If it's a cast node, change the target type
            node.type.value = new_type
        return node

    def cast_to_literal(self, node):
        """
        If the node is a CastNode with a LiteralNode child, return the child with the correct type.
        """
        while isinstance(node, CastNode) and isinstance(node.child_nodes[1], CastNode):
            node = node.child_nodes[1]  # Doorgaan met de volgende CastNode

        if isinstance(node, CastNode) and isinstance(node.child_nodes[1], LiteralNode):
            literal_node = node.child_nodes[1]
            cast = node.child_nodes[0].value
            return self.change_type(literal_node, cast)

        return node
