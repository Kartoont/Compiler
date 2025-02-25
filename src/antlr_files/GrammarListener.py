# Generated from Grammar.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .GrammarParser import GrammarParser
else:
    from GrammarParser import GrammarParser

# This class defines a complete listener for a parse tree produced by GrammarParser.
class GrammarListener(ParseTreeListener):

    # Enter a parse tree produced by GrammarParser#start.
    def enterStart(self, ctx:GrammarParser.StartContext):
        pass

    # Exit a parse tree produced by GrammarParser#start.
    def exitStart(self, ctx:GrammarParser.StartContext):
        pass


    # Enter a parse tree produced by GrammarParser#mainFunction.
    def enterMainFunction(self, ctx:GrammarParser.MainFunctionContext):
        pass

    # Exit a parse tree produced by GrammarParser#mainFunction.
    def exitMainFunction(self, ctx:GrammarParser.MainFunctionContext):
        pass


    # Enter a parse tree produced by GrammarParser#Shift.
    def enterShift(self, ctx:GrammarParser.ShiftContext):
        pass

    # Exit a parse tree produced by GrammarParser#Shift.
    def exitShift(self, ctx:GrammarParser.ShiftContext):
        pass


    # Enter a parse tree produced by GrammarParser#Variable.
    def enterVariable(self, ctx:GrammarParser.VariableContext):
        pass

    # Exit a parse tree produced by GrammarParser#Variable.
    def exitVariable(self, ctx:GrammarParser.VariableContext):
        pass


    # Enter a parse tree produced by GrammarParser#Mod.
    def enterMod(self, ctx:GrammarParser.ModContext):
        pass

    # Exit a parse tree produced by GrammarParser#Mod.
    def exitMod(self, ctx:GrammarParser.ModContext):
        pass


    # Enter a parse tree produced by GrammarParser#MulDiv.
    def enterMulDiv(self, ctx:GrammarParser.MulDivContext):
        pass

    # Exit a parse tree produced by GrammarParser#MulDiv.
    def exitMulDiv(self, ctx:GrammarParser.MulDivContext):
        pass


    # Enter a parse tree produced by GrammarParser#AddSub.
    def enterAddSub(self, ctx:GrammarParser.AddSubContext):
        pass

    # Exit a parse tree produced by GrammarParser#AddSub.
    def exitAddSub(self, ctx:GrammarParser.AddSubContext):
        pass


    # Enter a parse tree produced by GrammarParser#Parens.
    def enterParens(self, ctx:GrammarParser.ParensContext):
        pass

    # Exit a parse tree produced by GrammarParser#Parens.
    def exitParens(self, ctx:GrammarParser.ParensContext):
        pass


    # Enter a parse tree produced by GrammarParser#Relational.
    def enterRelational(self, ctx:GrammarParser.RelationalContext):
        pass

    # Exit a parse tree produced by GrammarParser#Relational.
    def exitRelational(self, ctx:GrammarParser.RelationalContext):
        pass


    # Enter a parse tree produced by GrammarParser#Unary.
    def enterUnary(self, ctx:GrammarParser.UnaryContext):
        pass

    # Exit a parse tree produced by GrammarParser#Unary.
    def exitUnary(self, ctx:GrammarParser.UnaryContext):
        pass


    # Enter a parse tree produced by GrammarParser#Not.
    def enterNot(self, ctx:GrammarParser.NotContext):
        pass

    # Exit a parse tree produced by GrammarParser#Not.
    def exitNot(self, ctx:GrammarParser.NotContext):
        pass


    # Enter a parse tree produced by GrammarParser#Bitwise.
    def enterBitwise(self, ctx:GrammarParser.BitwiseContext):
        pass

    # Exit a parse tree produced by GrammarParser#Bitwise.
    def exitBitwise(self, ctx:GrammarParser.BitwiseContext):
        pass


    # Enter a parse tree produced by GrammarParser#Number.
    def enterNumber(self, ctx:GrammarParser.NumberContext):
        pass

    # Exit a parse tree produced by GrammarParser#Number.
    def exitNumber(self, ctx:GrammarParser.NumberContext):
        pass


    # Enter a parse tree produced by GrammarParser#BitwiseNot.
    def enterBitwiseNot(self, ctx:GrammarParser.BitwiseNotContext):
        pass

    # Exit a parse tree produced by GrammarParser#BitwiseNot.
    def exitBitwiseNot(self, ctx:GrammarParser.BitwiseNotContext):
        pass


    # Enter a parse tree produced by GrammarParser#AndOr.
    def enterAndOr(self, ctx:GrammarParser.AndOrContext):
        pass

    # Exit a parse tree produced by GrammarParser#AndOr.
    def exitAndOr(self, ctx:GrammarParser.AndOrContext):
        pass


    # Enter a parse tree produced by GrammarParser#Power.
    def enterPower(self, ctx:GrammarParser.PowerContext):
        pass

    # Exit a parse tree produced by GrammarParser#Power.
    def exitPower(self, ctx:GrammarParser.PowerContext):
        pass


    # Enter a parse tree produced by GrammarParser#declaration.
    def enterDeclaration(self, ctx:GrammarParser.DeclarationContext):
        pass

    # Exit a parse tree produced by GrammarParser#declaration.
    def exitDeclaration(self, ctx:GrammarParser.DeclarationContext):
        pass


    # Enter a parse tree produced by GrammarParser#type.
    def enterType(self, ctx:GrammarParser.TypeContext):
        pass

    # Exit a parse tree produced by GrammarParser#type.
    def exitType(self, ctx:GrammarParser.TypeContext):
        pass


    # Enter a parse tree produced by GrammarParser#varDecl.
    def enterVarDecl(self, ctx:GrammarParser.VarDeclContext):
        pass

    # Exit a parse tree produced by GrammarParser#varDecl.
    def exitVarDecl(self, ctx:GrammarParser.VarDeclContext):
        pass



del GrammarParser