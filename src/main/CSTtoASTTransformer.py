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
        number_node = NumberNode(int(ctx.getText()))
        return number_node

    def visitAddSub(self, ctx: Assignment1Parser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if self.folding:
            if type(left.value) is int and type(right.value) is int:
                sign = ctx.getChild(1).getText()
                if sign == '+':
                    node = NumberNode(left.value + right.value)
                else:
                    node = NumberNode(left.value - right.value)
        else:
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
                        raise ZeroDivisionError("Deling door nul is niet toegestaan.")
        if node is None:
            node = MulDivNode(ctx.getChild(1).getText(), left, right)

        self.ast = node
        return node

    # TODO: this isn't implemented correctly (I think)
    def visitParens(self, ctx: Assignment1Parser.ParensContext):
        child = ctx.getChild(1)
        if type(child) is int:
            value = ctx.getChild(0).getText()
        else:
            value = child
        node = ParensNode(self.visit(ctx.expr()))
        self.ast = node
        return node

    def visitUnary(self, ctx: Assignment1Parser.UnaryContext):
        child = self.visit(ctx.expr())
        node = UnaryNode(ctx.getChild(0).getText(), child)
        self.ast = node
        return node

    def visitPower(self, ctx: Assignment1Parser.PowerContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = PowerNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitRelational(self, ctx: Assignment1Parser.RelationalContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = RelationalNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitAndOr(self, ctx: Assignment1Parser.AndOrContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = AndOrNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitNot(self, ctx: Assignment1Parser.NotContext):
        child = self.visit(ctx.expr())
        node = NotNode(child)
        self.ast = node
        return node

    def visitMod(self, ctx: Assignment1Parser.ModContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = ModNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitShift(self, ctx: Assignment1Parser.ShiftContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = ShiftNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitBitwise(self, ctx: Assignment1Parser.BitwiseContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = BitwiseNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitParens(self, ctx:Assignment1Parser.ParensContext):
        node = ParensNode(self.visit(ctx.expr()))
        self.ast = node
        return node



    def visitBitwiseNot(self, ctx: Assignment1Parser.BitwiseNotContext):
        child = self.visit(ctx.expr())
        node = BitwiseNotNode(child)
        self.ast = node
        return node
