from src.antlr_files.GrammarParser import GrammarParser
from src.antlr_files.VisitorInterp import VisitorInterpreter
from src.antlr_files.GrammarVisitor import GrammarVisitor
from src.main.TreeNode import *
from src.main.AST import AST


class CSTtoASTTransformer(GrammarVisitor):  # new Visitor
    def __init__(self):
        self.ast = None
        self.folding = None

    def transform(self, tree, folding=False):
        self.folding = folding
        ast = TreeNode()
        ast.value = "Program"
        result = self.visit(tree)
        [ast.append_child(child) for child in result]
        self.ast = AST(ast)
        return self.ast

    def visitStart(self, ctx: GrammarParser.StartContext):
        result = [self.visit(expr) for expr in ctx.expr()]
        return result

    def visitNumber(self, ctx: GrammarParser.NumberContext):
        return NumberNode(int(ctx.getText()))

    def visitAddSub(self, ctx: GrammarParser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
            if isinstance(left, NumberNode) and isinstance(right, NumberNode):
                operator = ctx.getChild(1).getText()
                if operator == '+':
                    node = NumberNode(left.value + right.value)
                elif operator == '-':
                    node = NumberNode(left.value - right.value)
        if node is None:
            node = AddSubNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitMulDiv(self, ctx: GrammarParser.MulDivContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
            if isinstance(left, NumberNode) and isinstance(right, NumberNode):
                operator = ctx.getChild(1).getText()
                if operator == '*':
                    node = NumberNode(left.value * right.value)
                elif operator == '/':
                    if right.value != 0:
                        node = NumberNode(left.value // right.value)
                    else:
                        raise ZeroDivisionError("Division by zero is not allowed.")
        if node is None:
            node = MulDivNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitParens(self, ctx: GrammarParser.ParensContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding and isinstance(child, NumberNode):
            node = child
        if node is None:
            node = ParensNode(child)
        self.ast = node
        return node

    def visitUnary(self, ctx: GrammarParser.UnaryContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            if isinstance(child, NumberNode):
                if ctx.getChild(0).getText() == '-':
                    node = NumberNode(-child.value)
                else:
                    node = child
        if node is None:
            if isinstance(child, NumberNode):
                if ctx.getChild(0).getText() == '-':
                    node = UnaryNode("-", child)
                else:
                    node = UnaryNode("+", child)
        self.ast = node
        return node

    def visitPower(self, ctx: GrammarParser.PowerContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
            if isinstance(left, NumberNode) and isinstance(right, NumberNode):
                node = NumberNode(left.value ** right.value)
        if node is None:
            node = PowerNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitRelational(self, ctx: GrammarParser.RelationalContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
            if isinstance(left, NumberNode) and isinstance(right, NumberNode):
                operator = ctx.getChild(1).getText()
                if operator == '<':
                    node = NumberNode(left.value < right.value)
                elif operator == '>':
                    node = NumberNode(left.value > right.value)
                elif operator == '<=':
                    node = NumberNode(left.value <= right.value)
                elif operator == '>=':
                    node = NumberNode(left.value >= right.value)
                elif operator == '==':
                    node = NumberNode(left.value == right.value)
                elif operator == '!=':
                    node = NumberNode(left.value != right.value)
        if node is None:
            node = RelationalNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitAndOr(self, ctx: GrammarParser.AndOrContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
            if isinstance(left, NumberNode) and isinstance(right, NumberNode):
                operator = ctx.getChild(1).getText()
                if operator == "&&":
                    node = NumberNode(True if left.value and right.value else False)  # True or False
                elif operator == "||":
                    node = NumberNode(True if left.value or right.value else False)  # True or False
        if node is None:
            node = AndOrNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitNot(self, ctx: GrammarParser.NotContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            if isinstance(child, NumberNode):
                node = NumberNode(int(not child.value))
        if node is None:
            node = NotNode(child)
        self.ast = node
        return node

    def visitMod(self, ctx: GrammarParser.ModContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
            if isinstance(left, NumberNode) and isinstance(right, NumberNode):
                node = NumberNode(left.value % right.value)
        if node is None:
            node = ModNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitShift(self, ctx: GrammarParser.ShiftContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
            if isinstance(left, NumberNode) and isinstance(right, NumberNode):
                operator = ctx.getChild(1).getText()
                if operator == '<<':
                    node = NumberNode(left.value << right.value)
                elif operator == '>>':
                    node = NumberNode(left.value >> right.value)
        if node is None:
            node = ShiftNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitBitwise(self, ctx: GrammarParser.BitwiseContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
            if isinstance(left, NumberNode) and isinstance(right, NumberNode):
                operator = ctx.getChild(1).getText()
                if operator == '&':
                    node = NumberNode(left.value & right.value)
                elif operator == '|':
                    node = NumberNode(left.value | right.value)
                elif operator == '^':
                    node = NumberNode(left.value ^ right.value)
        if node is None:
            node = BitwiseNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitBitwiseNot(self, ctx: GrammarParser.BitwiseNotContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            if isinstance(child, NumberNode):
                node = NumberNode(~child.value)
        if node is None:
            node = BitwiseNotNode(child)
        self.ast = node
        return node

