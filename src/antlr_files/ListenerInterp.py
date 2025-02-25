import sys
from antlr4 import *
from src.antlr_files.GrammarParser import GrammarParser
from src.antlr_files.GrammarListener import GrammarListener


class ListenerInterpreter(GrammarListener):
    def __init__(self):
        self.stack = []

    def exitStart(self, ctx: GrammarParser.StartContext):
        print("Listener Result: ", self.stack.pop())

    def exitNumber(self, ctx: GrammarParser.NumberContext):
        value = int(ctx.getText())
        self.stack.append(value)

    def exitParens(self, ctx: GrammarParser.ParensContext):
        pass

    def exitUnary(self, ctx: GrammarParser.UnaryContext):
        value = self.stack.pop()
        if ctx.getChild(0).getText() == '-':
            self.stack.append(-value)
        else:
            self.stack.append(value)

    def exitPower(self, ctx: GrammarParser.PowerContext):
        right = self.stack.pop()
        left = self.stack.pop()
        self.stack.append(left ** right)

    def exitAddSub(self, ctx: GrammarParser.AddSubContext):
        right = self.stack.pop()
        left = self.stack.pop()
        if ctx.getChild(1).getText() == '+':
            self.stack.append(left + right)
        else:
            self.stack.append(left - right)

    def exitMulDiv(self, ctx: GrammarParser.MulDivContext):
        right = self.stack.pop()
        left = self.stack.pop()
        if ctx.getChild(1).getText() == '*':
            self.stack.append(left * right)
        else:
            self.stack.append(left / right if right != 0 else "Division by zero error.")

    def exitRelational(self, ctx: GrammarParser.RelationalContext):
        right = self.stack.pop()
        left = self.stack.pop()
        if ctx.getChild(1).getText() == '<':
            self.stack.append(left < right)
        elif ctx.getChild(1).getText() == '>':
            self.stack.append(left > right)
        elif ctx.getChild(1).getText() == '<=':
            self.stack.append(left <= right)
        elif ctx.getChild(1).getText() == '>=':
            self.stack.append(left >= right)
        elif ctx.getChild(1).getText() == '==':
            self.stack.append(left == right)
        elif ctx.getChild(1).getText() == '!=':
            self.stack.append(left != right)

    def exitAndOr(self, ctx: GrammarParser.AndOrContext):
        right = self.stack.pop()
        left = self.stack.pop()
        if ctx.getChild(1).getText() == '&&':
            self.stack.append(left and right)
        else:
            self.stack.append(left or right)

    def exitNot(self, ctx: GrammarParser.NotContext):
        value = self.stack.pop()
        self.stack.append(not value)

    def exitMod(self, ctx: GrammarParser.ModContext):
        right = self.stack.pop()
        left = self.stack.pop()
        self.stack.append(left % right)

    def exitShift(self, ctx: GrammarParser.ShiftContext):
        right = self.stack.pop()
        left = self.stack.pop()
        if ctx.getChild(1).getText() == '<<':
            self.stack.append(left << right)
        else:
            self.stack.append(left >> right)

    def exitBitwise(self, ctx: GrammarParser.BitwiseContext):
        right = self.stack.pop()
        left = self.stack.pop()
        if ctx.getChild(1).getText() == '&':
            self.stack.append(left & right)
        elif ctx.getChild(1).getText() == '|':
            self.stack.append(left | right)
        elif ctx.getChild(1).getText() == '^':
            self.stack.append(left ^ right)

    def exitBitwiseNot(self, ctx: GrammarParser.BitwiseNotContext):
        value = self.stack.pop()
        self.stack.append(~value)
