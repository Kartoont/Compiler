# Generated from Grammar.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .GrammarParser import GrammarParser
else:
    from GrammarParser import GrammarParser

# This class defines a complete generic visitor for a parse tree produced by GrammarParser.

class GrammarVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by GrammarParser#start.
    def visitStart(self, ctx:GrammarParser.StartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#mainFunction.
    def visitMainFunction(self, ctx:GrammarParser.MainFunctionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Shift.
    def visitShift(self, ctx:GrammarParser.ShiftContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Variable.
    def visitVariable(self, ctx:GrammarParser.VariableContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Mod.
    def visitMod(self, ctx:GrammarParser.ModContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#MulDiv.
    def visitMulDiv(self, ctx:GrammarParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#AddSub.
    def visitAddSub(self, ctx:GrammarParser.AddSubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Parens.
    def visitParens(self, ctx:GrammarParser.ParensContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Relational.
    def visitRelational(self, ctx:GrammarParser.RelationalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Unary.
    def visitUnary(self, ctx:GrammarParser.UnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Not.
    def visitNot(self, ctx:GrammarParser.NotContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Bitwise.
    def visitBitwise(self, ctx:GrammarParser.BitwiseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Number.
    def visitNumber(self, ctx:GrammarParser.NumberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#BitwiseNot.
    def visitBitwiseNot(self, ctx:GrammarParser.BitwiseNotContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#AndOr.
    def visitAndOr(self, ctx:GrammarParser.AndOrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Power.
    def visitPower(self, ctx:GrammarParser.PowerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#declaration.
    def visitDeclaration(self, ctx:GrammarParser.DeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#type.
    def visitType(self, ctx:GrammarParser.TypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#varDecl.
    def visitVarDecl(self, ctx:GrammarParser.VarDeclContext):
        return self.visitChildren(ctx)



del GrammarParser