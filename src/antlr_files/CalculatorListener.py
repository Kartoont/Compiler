# Generated from Calculator.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .CalculatorParser import CalculatorParser
else:
    from CalculatorParser import CalculatorParser

# This class defines a complete listener for a parse tree produced by CalculatorParser.
class CalculatorListener(ParseTreeListener):

    # Enter a parse tree produced by CalculatorParser#start.
    def enterStart(self, ctx:CalculatorParser.StartContext):
        pass

    # Exit a parse tree produced by CalculatorParser#start.
    def exitStart(self, ctx:CalculatorParser.StartContext):
        pass


    # Enter a parse tree produced by CalculatorParser#Number.
    def enterNumber(self, ctx:CalculatorParser.NumberContext):
        pass

    # Exit a parse tree produced by CalculatorParser#Number.
    def exitNumber(self, ctx:CalculatorParser.NumberContext):
        pass


    # Enter a parse tree produced by CalculatorParser#MulDiv.
    def enterMulDiv(self, ctx:CalculatorParser.MulDivContext):
        pass

    # Exit a parse tree produced by CalculatorParser#MulDiv.
    def exitMulDiv(self, ctx:CalculatorParser.MulDivContext):
        pass


    # Enter a parse tree produced by CalculatorParser#AddSub.
    def enterAddSub(self, ctx:CalculatorParser.AddSubContext):
        pass

    # Exit a parse tree produced by CalculatorParser#AddSub.
    def exitAddSub(self, ctx:CalculatorParser.AddSubContext):
        pass


    # Enter a parse tree produced by CalculatorParser#Parens.
    def enterParens(self, ctx:CalculatorParser.ParensContext):
        pass

    # Exit a parse tree produced by CalculatorParser#Parens.
    def exitParens(self, ctx:CalculatorParser.ParensContext):
        pass


    # Enter a parse tree produced by CalculatorParser#Unary.
    def enterUnary(self, ctx:CalculatorParser.UnaryContext):
        pass

    # Exit a parse tree produced by CalculatorParser#Unary.
    def exitUnary(self, ctx:CalculatorParser.UnaryContext):
        pass


    # Enter a parse tree produced by CalculatorParser#Power.
    def enterPower(self, ctx:CalculatorParser.PowerContext):
        pass

    # Exit a parse tree produced by CalculatorParser#Power.
    def exitPower(self, ctx:CalculatorParser.PowerContext):
        pass



del CalculatorParser