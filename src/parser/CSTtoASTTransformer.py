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
        return LiteralNode(ctx.getText())

    def visitStatement(self, ctx: GrammarParser.StatementContext):
        return self.visit(ctx.getChild(0))

    def visitLiteral(self, ctx: GrammarParser.LiteralSupportContext):
        return LiteralNode(int(ctx.getText()))

    def visitAddressOf(self, ctx: GrammarParser.AddressOfContext):
        varNode = IdentifierNode(ctx.ID().getText())
        return AddressOfNode(varNode)

    def visitDerefenceOf(self, ctx: GrammarParser.DerefenceOfContext):
        varNode = IdentifierNode(ctx.ID().getText())
        return DereferenceOfNode(varNode)

    def visitAddSub(self, ctx: GrammarParser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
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
        decNode = self.visit(ctx.getChild(0))
        literalNode = self.visit(ctx.getChild(2))
        return DefinitionNode(decNode, literalNode)

    def visitDeclaration(self, ctx: GrammarParser.DeclarationContext):
        if ctx.getChild(0).getText() == 'const':
            type_node = self.visit(ctx.getChild(1))
            type_node.value = 'const ' + type_node.value #TODO KIJKEN OF ER EEN ANDERE MANIER IS OM DIT TE DOEN
            id_node = self.visitConst(ctx.getChild(2))

        else:
            id_node = IdentifierNode(ctx.ID().getText())
            type_node = self.visit(ctx.getChild(0))

        if self.current_function is not None and (type(id_node) == IdentifierNode or type(id_node) == ConstNode):
            st = self.symbol_tables[self.current_function]
            st.define_symbol(id_node.value, type_node.value)

        #kijk of dat de id_node al bestaat in de symbol table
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
