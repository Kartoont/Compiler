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


    # Visit a parse tree produced by GrammarParser#statement.
    def visitStatement(self, ctx:GrammarParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Cast.
    def visitCast(self, ctx:GrammarParser.CastContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Shift.
    def visitShift(self, ctx:GrammarParser.ShiftContext):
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


    # Visit a parse tree produced by GrammarParser#PostfixIncDec.
    def visitPostfixIncDec(self, ctx:GrammarParser.PostfixIncDecContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Unary.
    def visitUnary(self, ctx:GrammarParser.UnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Identifier.
    def visitIdentifier(self, ctx:GrammarParser.IdentifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Bitwise.
    def visitBitwise(self, ctx:GrammarParser.BitwiseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#PrefixIncDec.
    def visitPrefixIncDec(self, ctx:GrammarParser.PrefixIncDecContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#AddressOf.
    def visitAddressOf(self, ctx:GrammarParser.AddressOfContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#LiteralSupport.
    def visitLiteralSupport(self, ctx:GrammarParser.LiteralSupportContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#AndOr.
    def visitAndOr(self, ctx:GrammarParser.AndOrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Power.
    def visitPower(self, ctx:GrammarParser.PowerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#literal.
    def visitLiteral(self, ctx:GrammarParser.LiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#varDecl.
    def visitVarDecl(self, ctx:GrammarParser.VarDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#definition.
    def visitDefinition(self, ctx:GrammarParser.DefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#pdefinition.
    def visitPdefinition(self, ctx:GrammarParser.PdefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#declaration.
    def visitDeclaration(self, ctx:GrammarParser.DeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#pdereclaration.
    def visitPdereclaration(self, ctx:GrammarParser.PdereclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#type.
    def visitType(self, ctx:GrammarParser.TypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#ptype.
    def visitPtype(self, ctx:GrammarParser.PtypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#const.
    def visitConst(self, ctx:GrammarParser.ConstContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#pointer.
    def visitPointer(self, ctx:GrammarParser.PointerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#assignment.
    def visitAssignment(self, ctx:GrammarParser.AssignmentContext):
        return self.visitChildren(ctx)



del GrammarParser