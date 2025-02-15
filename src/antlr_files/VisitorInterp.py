import sys
from antlr4 import *
from src.antlr_files.Assignment1Parser import Assignment1Parser
from src.antlr_files.Assignment1Visitor import Assignment1Visitor


class VisitorInterpreter(Assignment1Visitor):

    def visitStart(self, ctx: Assignment1Parser.StartContext):
        results = [self.visit(expr) for expr in ctx.expr()]
        return results

    def visitNumber(self, ctx: Assignment1Parser.NumberContext):
        return int(ctx.getText())

    def visitParens(self, ctx: Assignment1Parser.ParensContext):
        return self.visit(ctx.expr())

    def visitUnary(self, ctx: Assignment1Parser.UnaryContext):
        value = self.visit(ctx.expr())
        if ctx.getChild(0).getText() == '-':
            return -value
        else:
            return value

    def visitPower(self, ctx: Assignment1Parser.PowerContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        return left ** right

    def visitAddSub(self, ctx: Assignment1Parser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '+':
            return left + right
        else:
            return left - right

    def visitMulDiv(self, ctx: Assignment1Parser.MulDivContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '*':
            return left * right
        else:
            return left / right if right != 0 else "Division by zero error."

    def visitMod(self, ctx: Assignment1Parser.ModContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        return left % right

    def visitRelational(self, ctx: Assignment1Parser.RelationalContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '<':
            return left < right
        elif ctx.getChild(1).getText() == '>':
            return left > right
        elif ctx.getChild(1).getText() == '<=':
            return left <= right
        elif ctx.getChild(1).getText() == '>=':
            return left >= right
        elif ctx.getChild(1).getText() == '==':
            return left == right
        elif ctx.getChild(1).getText() == '!=':
            return left != right

    def visitAndOr(self, ctx: Assignment1Parser.AndOrContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '&&':
            return left and right
        elif ctx.getChild(1).getText() == '||':
            return left or right

    def visitNot(self, ctx: Assignment1Parser.NotContext):
        value = self.visit(ctx.expr())
        return not value

    def visitShift(self, ctx: Assignment1Parser.ShiftContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '<<':
            return left << right
        elif ctx.getChild(1).getText() == '>>':
            return left >> right

    def visitBitwise(self, ctx: Assignment1Parser.BitwiseContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '&':
            return left & right
        elif ctx.getChild(1).getText() == '|':
            return left | right
        elif ctx.getChild(1).getText() == '^':
            return left ^ right

    def visitBitwiseNot(self, ctx: Assignment1Parser.BitwiseNotContext):
        value = self.visit(ctx.expr())
        return ~value
