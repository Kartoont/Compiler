from src.antlr_files.Assignment1Parser import Assignment1Parser
from src.antlr_files.VisitorInterp import VisitorInterpreter
from src.antlr_files.Assignment1Visitor import Assignment1Visitor
from src.main.TreeNode import *
from src.main.AST import AST


class CSTtoASTTransformer(Assignment1Visitor):  # new Visitor
    def __init__(self):
        self.ast = None
        self.astRoot = None
        self.folding = None

    def transform(self, tree, folding=False):
        self.folding = folding
        result = self.visit(tree)
        ast = AST(self.ast)
        return ast

    def visitStart(self, ctx: Assignment1Parser.StartContext):
        result = [self.visit(expr) for expr in ctx.expr()]
        return self.astRoot

    def visitNumber(self, ctx: Assignment1Parser.NumberContext):
        return NumberNode(int(ctx.getText()))

    def visitAddSub(self, ctx: Assignment1Parser.AddSubContext):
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

    def visitMulDiv(self, ctx: Assignment1Parser.MulDivContext):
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

    def visitParens(self, ctx: Assignment1Parser.ParensContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding and isinstance(child, NumberNode):
            node = child
        if node is None:
            node = ParensNode(child)
        self.ast = node
        return node

    def visitUnary(self, ctx: Assignment1Parser.UnaryContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            if isinstance(child, NumberNode):
                if ctx.getChild(0).getText() == '-':
                    node = NumberNode(-child.value)
                else:
                    node = child
        if node is None:
            node = child
        self.ast = node
        return node

    def visitPower(self, ctx: Assignment1Parser.PowerContext):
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

    def visitRelational(self, ctx: Assignment1Parser.RelationalContext):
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

    def visitAndOr(self, ctx: Assignment1Parser.AndOrContext):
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

    def visitNot(self, ctx: Assignment1Parser.NotContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            if isinstance(child, NumberNode):
                node = NumberNode(int(not child.value))
        if node is None:
            node = NotNode(child)
        self.ast = node
        return node

    def visitMod(self, ctx: Assignment1Parser.ModContext):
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

    def visitShift(self, ctx: Assignment1Parser.ShiftContext):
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

    def visitBitwise(self, ctx: Assignment1Parser.BitwiseContext):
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

    def visitBitwiseNot(self, ctx: Assignment1Parser.BitwiseNotContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            if isinstance(child, NumberNode):
                node = NumberNode(~child.value)
        if node is None:
            node = BitwiseNotNode(child)
        self.ast = node
        return node

