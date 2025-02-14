# Generated from Calculator.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .CalculatorParser import CalculatorParser
else:
    from CalculatorParser import CalculatorParser

# This class defines a complete generic visitor for a parse tree produced by CalculatorParser.

class CalculatorVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by CalculatorParser#start.
    def visitStart(self, ctx:CalculatorParser.StartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalculatorParser#Number.
    def visitNumber(self, ctx:CalculatorParser.NumberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalculatorParser#MulDiv.
    def visitMulDiv(self, ctx:CalculatorParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalculatorParser#AddSub.
    def visitAddSub(self, ctx:CalculatorParser.AddSubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalculatorParser#Parens.
    def visitParens(self, ctx:CalculatorParser.ParensContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalculatorParser#Unary.
    def visitUnary(self, ctx:CalculatorParser.UnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalculatorParser#Power.
    def visitPower(self, ctx:CalculatorParser.PowerContext):
        return self.visitChildren(ctx)



del CalculatorParser