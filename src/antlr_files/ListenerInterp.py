import sys
from antlr4 import *
from src.antlr_files.Assignment1Parser import Assignment1Parser
from src.antlr_files.Assignment1Listener import Assignment1Listener


class ListenerInterpreter(Assignment1Listener):
    def __init__(self):
        self.stack = []

    def exitStart(self, ctx: Assignment1Parser.StartContext):
        print("Listener Result: ", self.stack.pop())

    def exitNumber(self, ctx: Assignment1Parser.NumberContext):
        value = int(ctx.getText())
        self.stack.append(value)

    def exitParens(self, ctx: Assignment1Parser.ParensContext):
        pass

    def exitUnary(self, ctx: Assignment1Parser.UnaryContext):
        value = self.stack.pop()
        if ctx.getChild(0).getText() == '-':
            self.stack.append(-value)
        else:
            self.stack.append(value)

    def exitPower(self, ctx: Assignment1Parser.PowerContext):
        right = self.stack.pop()
        left = self.stack.pop()
        self.stack.append(left ** right)

    def exitAddSub(self, ctx: Assignment1Parser.AddSubContext):
        right = self.stack.pop()
        left = self.stack.pop()
        if ctx.getChild(1).getText() == '+':
            self.stack.append(left + right)
        else:
            self.stack.append(left - right)

    def exitMulDiv(self, ctx: Assignment1Parser.MulDivContext):
        right = self.stack.pop()
        left = self.stack.pop()
        if ctx.getChild(1).getText() == '*':
            self.stack.append(left * right)
        else:
            self.stack.append(left / right if right != 0 else "Division by zero error.")
