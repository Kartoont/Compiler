# Generated from Assignment1.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .Assignment1Parser import Assignment1Parser
else:
    from Assignment1Parser import Assignment1Parser

# This class defines a complete generic visitor for a parse tree produced by Assignment1Parser.

class Assignment1Visitor(ParseTreeVisitor):

    # Visit a parse tree produced by Assignment1Parser#start.
    def visitStart(self, ctx:Assignment1Parser.StartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#Shift.
    def visitShift(self, ctx:Assignment1Parser.ShiftContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#Mod.
    def visitMod(self, ctx:Assignment1Parser.ModContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#MulDiv.
    def visitMulDiv(self, ctx:Assignment1Parser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#AddSub.
    def visitAddSub(self, ctx:Assignment1Parser.AddSubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#Parens.
    def visitParens(self, ctx:Assignment1Parser.ParensContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#Relational.
    def visitRelational(self, ctx:Assignment1Parser.RelationalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#Unary.
    def visitUnary(self, ctx:Assignment1Parser.UnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#Not.
    def visitNot(self, ctx:Assignment1Parser.NotContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#Bitwise.
    def visitBitwise(self, ctx:Assignment1Parser.BitwiseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#Number.
    def visitNumber(self, ctx:Assignment1Parser.NumberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#BitwiseNot.
    def visitBitwiseNot(self, ctx:Assignment1Parser.BitwiseNotContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#AndOr.
    def visitAndOr(self, ctx:Assignment1Parser.AndOrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Assignment1Parser#Power.
    def visitPower(self, ctx:Assignment1Parser.PowerContext):
        return self.visitChildren(ctx)



del Assignment1Parser