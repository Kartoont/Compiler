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


    # Visit a parse tree produced by GrammarParser#includes.
    def visitIncludes(self, ctx:GrammarParser.IncludesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#includeGuardStart.
    def visitIncludeGuardStart(self, ctx:GrammarParser.IncludeGuardStartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#includeGuardEnd.
    def visitIncludeGuardEnd(self, ctx:GrammarParser.IncludeGuardEndContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#define.
    def visitDefine(self, ctx:GrammarParser.DefineContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#typedefDeclaration.
    def visitTypedefDeclaration(self, ctx:GrammarParser.TypedefDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#mainFunction.
    def visitMainFunction(self, ctx:GrammarParser.MainFunctionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#statement.
    def visitStatement(self, ctx:GrammarParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#returnType.
    def visitReturnType(self, ctx:GrammarParser.ReturnTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#functionDeclaration.
    def visitFunctionDeclaration(self, ctx:GrammarParser.FunctionDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#functionDefinition.
    def visitFunctionDefinition(self, ctx:GrammarParser.FunctionDefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#functionArgumentList.
    def visitFunctionArgumentList(self, ctx:GrammarParser.FunctionArgumentListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#CustomFunction.
    def visitCustomFunction(self, ctx:GrammarParser.CustomFunctionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#conditionalStatement.
    def visitConditionalStatement(self, ctx:GrammarParser.ConditionalStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#IfStmt.
    def visitIfStmt(self, ctx:GrammarParser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#ElseIfStmt.
    def visitElseIfStmt(self, ctx:GrammarParser.ElseIfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#ElseStmt.
    def visitElseStmt(self, ctx:GrammarParser.ElseStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#block.
    def visitBlock(self, ctx:GrammarParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#ret.
    def visitRet(self, ctx:GrammarParser.RetContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#standaloneComment.
    def visitStandaloneComment(self, ctx:GrammarParser.StandaloneCommentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#inlineComment.
    def visitInlineComment(self, ctx:GrammarParser.InlineCommentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#PrintfCall.
    def visitPrintfCall(self, ctx:GrammarParser.PrintfCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#ScanfCall.
    def visitScanfCall(self, ctx:GrammarParser.ScanfCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#argumentList.
    def visitArgumentList(self, ctx:GrammarParser.ArgumentListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#WhileLoop.
    def visitWhileLoop(self, ctx:GrammarParser.WhileLoopContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#ForLoop.
    def visitForLoop(self, ctx:GrammarParser.ForLoopContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#DoWhileLoop.
    def visitDoWhileLoop(self, ctx:GrammarParser.DoWhileLoopContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#forInit.
    def visitForInit(self, ctx:GrammarParser.ForInitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#condition.
    def visitCondition(self, ctx:GrammarParser.ConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#update.
    def visitUpdate(self, ctx:GrammarParser.UpdateContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Cast.
    def visitCast(self, ctx:GrammarParser.CastContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Shift.
    def visitShift(self, ctx:GrammarParser.ShiftContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#StructAndUnionFieldAccess.
    def visitStructAndUnionFieldAccess(self, ctx:GrammarParser.StructAndUnionFieldAccessContext):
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


    # Visit a parse tree produced by GrammarParser#DereferenceOf.
    def visitDereferenceOf(self, ctx:GrammarParser.DereferenceOfContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Unary.
    def visitUnary(self, ctx:GrammarParser.UnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#FunctionCall1.
    def visitFunctionCall1(self, ctx:GrammarParser.FunctionCall1Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#ArrayAccess.
    def visitArrayAccess(self, ctx:GrammarParser.ArrayAccessContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Identifier.
    def visitIdentifier(self, ctx:GrammarParser.IdentifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#Bitwise.
    def visitBitwise(self, ctx:GrammarParser.BitwiseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#StructAndUnionPointerAccess.
    def visitStructAndUnionPointerAccess(self, ctx:GrammarParser.StructAndUnionPointerAccessContext):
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


    # Visit a parse tree produced by GrammarParser#CustomFunctionCall1.
    def visitCustomFunctionCall1(self, ctx:GrammarParser.CustomFunctionCall1Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#AndOr.
    def visitAndOr(self, ctx:GrammarParser.AndOrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#literal.
    def visitLiteral(self, ctx:GrammarParser.LiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#declaration.
    def visitDeclaration(self, ctx:GrammarParser.DeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#definition.
    def visitDefinition(self, ctx:GrammarParser.DefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#initializer.
    def visitInitializer(self, ctx:GrammarParser.InitializerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#initList.
    def visitInitList(self, ctx:GrammarParser.InitListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#initElement.
    def visitInitElement(self, ctx:GrammarParser.InitElementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#type.
    def visitType(self, ctx:GrammarParser.TypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#const.
    def visitConst(self, ctx:GrammarParser.ConstContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#SimpleAssignment.
    def visitSimpleAssignment(self, ctx:GrammarParser.SimpleAssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#DereferenceAssignment.
    def visitDereferenceAssignment(self, ctx:GrammarParser.DereferenceAssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#CompoundAssignment.
    def visitCompoundAssignment(self, ctx:GrammarParser.CompoundAssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#StructAndUnionFieldAssignment.
    def visitStructAndUnionFieldAssignment(self, ctx:GrammarParser.StructAndUnionFieldAssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#StructAndUnionPointerAssignment.
    def visitStructAndUnionPointerAssignment(self, ctx:GrammarParser.StructAndUnionPointerAssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#enumDeclaration.
    def visitEnumDeclaration(self, ctx:GrammarParser.EnumDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#enumList.
    def visitEnumList(self, ctx:GrammarParser.EnumListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#enumValue.
    def visitEnumValue(self, ctx:GrammarParser.EnumValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#switch.
    def visitSwitch(self, ctx:GrammarParser.SwitchContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#CaseLabel.
    def visitCaseLabel(self, ctx:GrammarParser.CaseLabelContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#DefaultLabel.
    def visitDefaultLabel(self, ctx:GrammarParser.DefaultLabelContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#constExpr.
    def visitConstExpr(self, ctx:GrammarParser.ConstExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#break.
    def visitBreak(self, ctx:GrammarParser.BreakContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#continue.
    def visitContinue(self, ctx:GrammarParser.ContinueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#globalDeclarations.
    def visitGlobalDeclarations(self, ctx:GrammarParser.GlobalDeclarationsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#structDeclaration.
    def visitStructDeclaration(self, ctx:GrammarParser.StructDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#structMemberList.
    def visitStructMemberList(self, ctx:GrammarParser.StructMemberListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#structMember.
    def visitStructMember(self, ctx:GrammarParser.StructMemberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#structMemberType.
    def visitStructMemberType(self, ctx:GrammarParser.StructMemberTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#unionDeclaration.
    def visitUnionDeclaration(self, ctx:GrammarParser.UnionDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#unionMemberList.
    def visitUnionMemberList(self, ctx:GrammarParser.UnionMemberListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#unionMember.
    def visitUnionMember(self, ctx:GrammarParser.UnionMemberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GrammarParser#unionMemberType.
    def visitUnionMemberType(self, ctx:GrammarParser.UnionMemberTypeContext):
        return self.visitChildren(ctx)



del GrammarParser