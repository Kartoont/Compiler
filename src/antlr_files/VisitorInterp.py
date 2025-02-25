import sys
from antlr4 import *
from src.antlr_files.GrammarParser import GrammarParser
from src.antlr_files.GrammarVisitor import GrammarVisitor


class VisitorInterpreter(GrammarVisitor):

    def visitStart(self, ctx: GrammarParser.StartContext):
        results = [self.visit(expr) for expr in ctx.expr()]
        return results

    def visitNumber(self, ctx: GrammarParser.NumberContext):
        return int(ctx.getText())

    def visitParens(self, ctx: GrammarParser.ParensContext):
        return self.visit(ctx.expr())

    def visitUnary(self, ctx: GrammarParser.UnaryContext):
        value = self.visit(ctx.expr())
        if ctx.getChild(0).getText() == '-':
            return -value
        else:
            return value

    def visitPower(self, ctx: GrammarParser.PowerContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        return left ** right

    def visitAddSub(self, ctx: GrammarParser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '+':
            return left + right
        else:
            return left - right

    def visitMulDiv(self, ctx: GrammarParser.MulDivContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '*':
            return left * right
        else:
            return left / right if right != 0 else "Division by zero error."

    def visitMod(self, ctx: GrammarParser.ModContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        return left % right

    def visitRelational(self, ctx: GrammarParser.RelationalContext):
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

    def visitAndOr(self, ctx: GrammarParser.AndOrContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '&&':
            return left and right
        elif ctx.getChild(1).getText() == '||':
            return left or right

    def visitNot(self, ctx: GrammarParser.NotContext):
        value = self.visit(ctx.expr())
        return not value

    def visitShift(self, ctx: GrammarParser.ShiftContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '<<':
            return left << right
        elif ctx.getChild(1).getText() == '>>':
            return left >> right

    def visitBitwise(self, ctx: GrammarParser.BitwiseContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        if ctx.getChild(1).getText() == '&':
            return left & right
        elif ctx.getChild(1).getText() == '|':
            return left | right
        elif ctx.getChild(1).getText() == '^':
            return left ^ right

    def visitBitwiseNot(self, ctx: GrammarParser.BitwiseNotContext):
        value = self.visit(ctx.expr())
        return ~value
