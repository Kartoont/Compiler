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


    # Enter a parse tree produced by GrammarParser#statement.
    def enterStatement(self, ctx:GrammarParser.StatementContext):
        pass

    # Exit a parse tree produced by GrammarParser#statement.
    def exitStatement(self, ctx:GrammarParser.StatementContext):
        pass


    # Enter a parse tree produced by GrammarParser#Cast.
    def enterCast(self, ctx:GrammarParser.CastContext):
        pass

    # Exit a parse tree produced by GrammarParser#Cast.
    def exitCast(self, ctx:GrammarParser.CastContext):
        pass


    # Enter a parse tree produced by GrammarParser#Shift.
    def enterShift(self, ctx:GrammarParser.ShiftContext):
        pass

    # Exit a parse tree produced by GrammarParser#Shift.
    def exitShift(self, ctx:GrammarParser.ShiftContext):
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


    # Enter a parse tree produced by GrammarParser#PostfixIncDec.
    def enterPostfixIncDec(self, ctx:GrammarParser.PostfixIncDecContext):
        pass

    # Exit a parse tree produced by GrammarParser#PostfixIncDec.
    def exitPostfixIncDec(self, ctx:GrammarParser.PostfixIncDecContext):
        pass


    # Enter a parse tree produced by GrammarParser#Unary.
    def enterUnary(self, ctx:GrammarParser.UnaryContext):
        pass

    # Exit a parse tree produced by GrammarParser#Unary.
    def exitUnary(self, ctx:GrammarParser.UnaryContext):
        pass


    # Enter a parse tree produced by GrammarParser#Identifier.
    def enterIdentifier(self, ctx:GrammarParser.IdentifierContext):
        pass

    # Exit a parse tree produced by GrammarParser#Identifier.
    def exitIdentifier(self, ctx:GrammarParser.IdentifierContext):
        pass


    # Enter a parse tree produced by GrammarParser#Bitwise.
    def enterBitwise(self, ctx:GrammarParser.BitwiseContext):
        pass

    # Exit a parse tree produced by GrammarParser#Bitwise.
    def exitBitwise(self, ctx:GrammarParser.BitwiseContext):
        pass


    # Enter a parse tree produced by GrammarParser#PrefixIncDec.
    def enterPrefixIncDec(self, ctx:GrammarParser.PrefixIncDecContext):
        pass

    # Exit a parse tree produced by GrammarParser#PrefixIncDec.
    def exitPrefixIncDec(self, ctx:GrammarParser.PrefixIncDecContext):
        pass


    # Enter a parse tree produced by GrammarParser#AddressOf.
    def enterAddressOf(self, ctx:GrammarParser.AddressOfContext):
        pass

    # Exit a parse tree produced by GrammarParser#AddressOf.
    def exitAddressOf(self, ctx:GrammarParser.AddressOfContext):
        pass


    # Enter a parse tree produced by GrammarParser#LiteralSupport.
    def enterLiteralSupport(self, ctx:GrammarParser.LiteralSupportContext):
        pass

    # Exit a parse tree produced by GrammarParser#LiteralSupport.
    def exitLiteralSupport(self, ctx:GrammarParser.LiteralSupportContext):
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


    # Enter a parse tree produced by GrammarParser#literal.
    def enterLiteral(self, ctx:GrammarParser.LiteralContext):
        pass

    # Exit a parse tree produced by GrammarParser#literal.
    def exitLiteral(self, ctx:GrammarParser.LiteralContext):
        pass


    # Enter a parse tree produced by GrammarParser#varDecl.
    def enterVarDecl(self, ctx:GrammarParser.VarDeclContext):
        pass

    # Exit a parse tree produced by GrammarParser#varDecl.
    def exitVarDecl(self, ctx:GrammarParser.VarDeclContext):
        pass


    # Enter a parse tree produced by GrammarParser#definition.
    def enterDefinition(self, ctx:GrammarParser.DefinitionContext):
        pass

    # Exit a parse tree produced by GrammarParser#definition.
    def exitDefinition(self, ctx:GrammarParser.DefinitionContext):
        pass


    # Enter a parse tree produced by GrammarParser#pdefinition.
    def enterPdefinition(self, ctx:GrammarParser.PdefinitionContext):
        pass

    # Exit a parse tree produced by GrammarParser#pdefinition.
    def exitPdefinition(self, ctx:GrammarParser.PdefinitionContext):
        pass


    # Enter a parse tree produced by GrammarParser#declaration.
    def enterDeclaration(self, ctx:GrammarParser.DeclarationContext):
        pass

    # Exit a parse tree produced by GrammarParser#declaration.
    def exitDeclaration(self, ctx:GrammarParser.DeclarationContext):
        pass


    # Enter a parse tree produced by GrammarParser#pdereclaration.
    def enterPdereclaration(self, ctx:GrammarParser.PdereclarationContext):
        pass

    # Exit a parse tree produced by GrammarParser#pdereclaration.
    def exitPdereclaration(self, ctx:GrammarParser.PdereclarationContext):
        pass


    # Enter a parse tree produced by GrammarParser#type.
    def enterType(self, ctx:GrammarParser.TypeContext):
        pass

    # Exit a parse tree produced by GrammarParser#type.
    def exitType(self, ctx:GrammarParser.TypeContext):
        pass


    # Enter a parse tree produced by GrammarParser#ptype.
    def enterPtype(self, ctx:GrammarParser.PtypeContext):
        pass

    # Exit a parse tree produced by GrammarParser#ptype.
    def exitPtype(self, ctx:GrammarParser.PtypeContext):
        pass


    # Enter a parse tree produced by GrammarParser#const.
    def enterConst(self, ctx:GrammarParser.ConstContext):
        pass

    # Exit a parse tree produced by GrammarParser#const.
    def exitConst(self, ctx:GrammarParser.ConstContext):
        pass


    # Enter a parse tree produced by GrammarParser#pointer.
    def enterPointer(self, ctx:GrammarParser.PointerContext):
        pass

    # Exit a parse tree produced by GrammarParser#pointer.
    def exitPointer(self, ctx:GrammarParser.PointerContext):
        pass


    # Enter a parse tree produced by GrammarParser#assignment.
    def enterAssignment(self, ctx:GrammarParser.AssignmentContext):
        pass

    # Exit a parse tree produced by GrammarParser#assignment.
    def exitAssignment(self, ctx:GrammarParser.AssignmentContext):
        pass



del GrammarParser