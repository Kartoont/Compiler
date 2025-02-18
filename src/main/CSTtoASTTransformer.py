from src.antlr_files.Assignment1Parser import Assignment1Parser
from src.antlr_files.VisitorInterp import VisitorInterpreter
from src.antlr_files.Assignment1Visitor import Assignment1Visitor
from src.main.TreeNode import *
from src.main.AST import AST


class CSTtoASTTransformer(Assignment1Visitor):  # new Visitor
    def __init__(self):
        self.astRoot = None
        self.folding = None

    def transform(self, tree, folding=False):
        self.folding = folding
        result = self.visit(tree)
        ast = AST(self.astRoot)
        return ast

    def visitStart(self, ctx: Assignment1Parser.StartContext):
        result = [self.visit(expr) for expr in ctx.expr()]
        return self.ast

    def visitNumber(self, ctx: Assignment1Parser.NumberContext):
        number_node = NumberNode(int(ctx.getText()))
        return number_node

    def visitAddSub(self, ctx: Assignment1Parser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        node = None
        if (self.folding):
            if type(left.value) == int and type(right.value) == int:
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
        node = MulDivNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitBitwiseNot(self, ctx: Assignment1Parser.BitwiseNotContext):
        child = self.visit(ctx.expr())
        node = BitwiseNotNode(child)
        self.ast = node
        return node
