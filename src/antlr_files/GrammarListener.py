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


    # Enter a parse tree produced by GrammarParser#includes.
    def enterIncludes(self, ctx:GrammarParser.IncludesContext):
        pass

    # Exit a parse tree produced by GrammarParser#includes.
    def exitIncludes(self, ctx:GrammarParser.IncludesContext):
        pass


    # Enter a parse tree produced by GrammarParser#includeGuardStart.
    def enterIncludeGuardStart(self, ctx:GrammarParser.IncludeGuardStartContext):
        pass

    # Exit a parse tree produced by GrammarParser#includeGuardStart.
    def exitIncludeGuardStart(self, ctx:GrammarParser.IncludeGuardStartContext):
        pass


    # Enter a parse tree produced by GrammarParser#includeGuardEnd.
    def enterIncludeGuardEnd(self, ctx:GrammarParser.IncludeGuardEndContext):
        pass

    # Exit a parse tree produced by GrammarParser#includeGuardEnd.
    def exitIncludeGuardEnd(self, ctx:GrammarParser.IncludeGuardEndContext):
        pass


    # Enter a parse tree produced by GrammarParser#define.
    def enterDefine(self, ctx:GrammarParser.DefineContext):
        pass

    # Exit a parse tree produced by GrammarParser#define.
    def exitDefine(self, ctx:GrammarParser.DefineContext):
        pass


    # Enter a parse tree produced by GrammarParser#typedefDeclaration.
    def enterTypedefDeclaration(self, ctx:GrammarParser.TypedefDeclarationContext):
        pass

    # Exit a parse tree produced by GrammarParser#typedefDeclaration.
    def exitTypedefDeclaration(self, ctx:GrammarParser.TypedefDeclarationContext):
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


    # Enter a parse tree produced by GrammarParser#returnType.
    def enterReturnType(self, ctx:GrammarParser.ReturnTypeContext):
        pass

    # Exit a parse tree produced by GrammarParser#returnType.
    def exitReturnType(self, ctx:GrammarParser.ReturnTypeContext):
        pass


    # Enter a parse tree produced by GrammarParser#functionDeclaration.
    def enterFunctionDeclaration(self, ctx:GrammarParser.FunctionDeclarationContext):
        pass

    # Exit a parse tree produced by GrammarParser#functionDeclaration.
    def exitFunctionDeclaration(self, ctx:GrammarParser.FunctionDeclarationContext):
        pass


    # Enter a parse tree produced by GrammarParser#functionDefinition.
    def enterFunctionDefinition(self, ctx:GrammarParser.FunctionDefinitionContext):
        pass

    # Exit a parse tree produced by GrammarParser#functionDefinition.
    def exitFunctionDefinition(self, ctx:GrammarParser.FunctionDefinitionContext):
        pass


    # Enter a parse tree produced by GrammarParser#functionArgumentList.
    def enterFunctionArgumentList(self, ctx:GrammarParser.FunctionArgumentListContext):
        pass

    # Exit a parse tree produced by GrammarParser#functionArgumentList.
    def exitFunctionArgumentList(self, ctx:GrammarParser.FunctionArgumentListContext):
        pass


    # Enter a parse tree produced by GrammarParser#CustomFunction.
    def enterCustomFunction(self, ctx:GrammarParser.CustomFunctionContext):
        pass

    # Exit a parse tree produced by GrammarParser#CustomFunction.
    def exitCustomFunction(self, ctx:GrammarParser.CustomFunctionContext):
        pass


    # Enter a parse tree produced by GrammarParser#conditionalStatement.
    def enterConditionalStatement(self, ctx:GrammarParser.ConditionalStatementContext):
        pass

    # Exit a parse tree produced by GrammarParser#conditionalStatement.
    def exitConditionalStatement(self, ctx:GrammarParser.ConditionalStatementContext):
        pass


    # Enter a parse tree produced by GrammarParser#IfStmt.
    def enterIfStmt(self, ctx:GrammarParser.IfStmtContext):
        pass

    # Exit a parse tree produced by GrammarParser#IfStmt.
    def exitIfStmt(self, ctx:GrammarParser.IfStmtContext):
        pass


    # Enter a parse tree produced by GrammarParser#ElseIfStmt.
    def enterElseIfStmt(self, ctx:GrammarParser.ElseIfStmtContext):
        pass

    # Exit a parse tree produced by GrammarParser#ElseIfStmt.
    def exitElseIfStmt(self, ctx:GrammarParser.ElseIfStmtContext):
        pass


    # Enter a parse tree produced by GrammarParser#ElseStmt.
    def enterElseStmt(self, ctx:GrammarParser.ElseStmtContext):
        pass

    # Exit a parse tree produced by GrammarParser#ElseStmt.
    def exitElseStmt(self, ctx:GrammarParser.ElseStmtContext):
        pass


    # Enter a parse tree produced by GrammarParser#block.
    def enterBlock(self, ctx:GrammarParser.BlockContext):
        pass

    # Exit a parse tree produced by GrammarParser#block.
    def exitBlock(self, ctx:GrammarParser.BlockContext):
        pass


    # Enter a parse tree produced by GrammarParser#ret.
    def enterRet(self, ctx:GrammarParser.RetContext):
        pass

    # Exit a parse tree produced by GrammarParser#ret.
    def exitRet(self, ctx:GrammarParser.RetContext):
        pass


    # Enter a parse tree produced by GrammarParser#standaloneComment.
    def enterStandaloneComment(self, ctx:GrammarParser.StandaloneCommentContext):
        pass

    # Exit a parse tree produced by GrammarParser#standaloneComment.
    def exitStandaloneComment(self, ctx:GrammarParser.StandaloneCommentContext):
        pass


    # Enter a parse tree produced by GrammarParser#inlineComment.
    def enterInlineComment(self, ctx:GrammarParser.InlineCommentContext):
        pass

    # Exit a parse tree produced by GrammarParser#inlineComment.
    def exitInlineComment(self, ctx:GrammarParser.InlineCommentContext):
        pass


    # Enter a parse tree produced by GrammarParser#PrintfCall.
    def enterPrintfCall(self, ctx:GrammarParser.PrintfCallContext):
        pass

    # Exit a parse tree produced by GrammarParser#PrintfCall.
    def exitPrintfCall(self, ctx:GrammarParser.PrintfCallContext):
        pass


    # Enter a parse tree produced by GrammarParser#ScanfCall.
    def enterScanfCall(self, ctx:GrammarParser.ScanfCallContext):
        pass

    # Exit a parse tree produced by GrammarParser#ScanfCall.
    def exitScanfCall(self, ctx:GrammarParser.ScanfCallContext):
        pass


    # Enter a parse tree produced by GrammarParser#argumentList.
    def enterArgumentList(self, ctx:GrammarParser.ArgumentListContext):
        pass

    # Exit a parse tree produced by GrammarParser#argumentList.
    def exitArgumentList(self, ctx:GrammarParser.ArgumentListContext):
        pass


    # Enter a parse tree produced by GrammarParser#WhileLoop.
    def enterWhileLoop(self, ctx:GrammarParser.WhileLoopContext):
        pass

    # Exit a parse tree produced by GrammarParser#WhileLoop.
    def exitWhileLoop(self, ctx:GrammarParser.WhileLoopContext):
        pass


    # Enter a parse tree produced by GrammarParser#ForLoop.
    def enterForLoop(self, ctx:GrammarParser.ForLoopContext):
        pass

    # Exit a parse tree produced by GrammarParser#ForLoop.
    def exitForLoop(self, ctx:GrammarParser.ForLoopContext):
        pass


    # Enter a parse tree produced by GrammarParser#DoWhileLoop.
    def enterDoWhileLoop(self, ctx:GrammarParser.DoWhileLoopContext):
        pass

    # Exit a parse tree produced by GrammarParser#DoWhileLoop.
    def exitDoWhileLoop(self, ctx:GrammarParser.DoWhileLoopContext):
        pass


    # Enter a parse tree produced by GrammarParser#forInit.
    def enterForInit(self, ctx:GrammarParser.ForInitContext):
        pass

    # Exit a parse tree produced by GrammarParser#forInit.
    def exitForInit(self, ctx:GrammarParser.ForInitContext):
        pass


    # Enter a parse tree produced by GrammarParser#condition.
    def enterCondition(self, ctx:GrammarParser.ConditionContext):
        pass

    # Exit a parse tree produced by GrammarParser#condition.
    def exitCondition(self, ctx:GrammarParser.ConditionContext):
        pass


    # Enter a parse tree produced by GrammarParser#update.
    def enterUpdate(self, ctx:GrammarParser.UpdateContext):
        pass

    # Exit a parse tree produced by GrammarParser#update.
    def exitUpdate(self, ctx:GrammarParser.UpdateContext):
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


    # Enter a parse tree produced by GrammarParser#StructAndUnionFieldAccess.
    def enterStructAndUnionFieldAccess(self, ctx:GrammarParser.StructAndUnionFieldAccessContext):
        pass

    # Exit a parse tree produced by GrammarParser#StructAndUnionFieldAccess.
    def exitStructAndUnionFieldAccess(self, ctx:GrammarParser.StructAndUnionFieldAccessContext):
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


    # Enter a parse tree produced by GrammarParser#DereferenceOf.
    def enterDereferenceOf(self, ctx:GrammarParser.DereferenceOfContext):
        pass

    # Exit a parse tree produced by GrammarParser#DereferenceOf.
    def exitDereferenceOf(self, ctx:GrammarParser.DereferenceOfContext):
        pass


    # Enter a parse tree produced by GrammarParser#Unary.
    def enterUnary(self, ctx:GrammarParser.UnaryContext):
        pass

    # Exit a parse tree produced by GrammarParser#Unary.
    def exitUnary(self, ctx:GrammarParser.UnaryContext):
        pass


    # Enter a parse tree produced by GrammarParser#FunctionCall1.
    def enterFunctionCall1(self, ctx:GrammarParser.FunctionCall1Context):
        pass

    # Exit a parse tree produced by GrammarParser#FunctionCall1.
    def exitFunctionCall1(self, ctx:GrammarParser.FunctionCall1Context):
        pass


    # Enter a parse tree produced by GrammarParser#ArrayAccess.
    def enterArrayAccess(self, ctx:GrammarParser.ArrayAccessContext):
        pass

    # Exit a parse tree produced by GrammarParser#ArrayAccess.
    def exitArrayAccess(self, ctx:GrammarParser.ArrayAccessContext):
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


    # Enter a parse tree produced by GrammarParser#StructAndUnionPointerAccess.
    def enterStructAndUnionPointerAccess(self, ctx:GrammarParser.StructAndUnionPointerAccessContext):
        pass

    # Exit a parse tree produced by GrammarParser#StructAndUnionPointerAccess.
    def exitStructAndUnionPointerAccess(self, ctx:GrammarParser.StructAndUnionPointerAccessContext):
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


    # Enter a parse tree produced by GrammarParser#CustomFunctionCall1.
    def enterCustomFunctionCall1(self, ctx:GrammarParser.CustomFunctionCall1Context):
        pass

    # Exit a parse tree produced by GrammarParser#CustomFunctionCall1.
    def exitCustomFunctionCall1(self, ctx:GrammarParser.CustomFunctionCall1Context):
        pass


    # Enter a parse tree produced by GrammarParser#AndOr.
    def enterAndOr(self, ctx:GrammarParser.AndOrContext):
        pass

    # Exit a parse tree produced by GrammarParser#AndOr.
    def exitAndOr(self, ctx:GrammarParser.AndOrContext):
        pass


    # Enter a parse tree produced by GrammarParser#literal.
    def enterLiteral(self, ctx:GrammarParser.LiteralContext):
        pass

    # Exit a parse tree produced by GrammarParser#literal.
    def exitLiteral(self, ctx:GrammarParser.LiteralContext):
        pass


    # Enter a parse tree produced by GrammarParser#declaration.
    def enterDeclaration(self, ctx:GrammarParser.DeclarationContext):
        pass

    # Exit a parse tree produced by GrammarParser#declaration.
    def exitDeclaration(self, ctx:GrammarParser.DeclarationContext):
        pass


    # Enter a parse tree produced by GrammarParser#definition.
    def enterDefinition(self, ctx:GrammarParser.DefinitionContext):
        pass

    # Exit a parse tree produced by GrammarParser#definition.
    def exitDefinition(self, ctx:GrammarParser.DefinitionContext):
        pass


    # Enter a parse tree produced by GrammarParser#initializer.
    def enterInitializer(self, ctx:GrammarParser.InitializerContext):
        pass

    # Exit a parse tree produced by GrammarParser#initializer.
    def exitInitializer(self, ctx:GrammarParser.InitializerContext):
        pass


    # Enter a parse tree produced by GrammarParser#initList.
    def enterInitList(self, ctx:GrammarParser.InitListContext):
        pass

    # Exit a parse tree produced by GrammarParser#initList.
    def exitInitList(self, ctx:GrammarParser.InitListContext):
        pass


    # Enter a parse tree produced by GrammarParser#initElement.
    def enterInitElement(self, ctx:GrammarParser.InitElementContext):
        pass

    # Exit a parse tree produced by GrammarParser#initElement.
    def exitInitElement(self, ctx:GrammarParser.InitElementContext):
        pass


    # Enter a parse tree produced by GrammarParser#type.
    def enterType(self, ctx:GrammarParser.TypeContext):
        pass

    # Exit a parse tree produced by GrammarParser#type.
    def exitType(self, ctx:GrammarParser.TypeContext):
        pass


    # Enter a parse tree produced by GrammarParser#const.
    def enterConst(self, ctx:GrammarParser.ConstContext):
        pass

    # Exit a parse tree produced by GrammarParser#const.
    def exitConst(self, ctx:GrammarParser.ConstContext):
        pass


    # Enter a parse tree produced by GrammarParser#SimpleAssignment.
    def enterSimpleAssignment(self, ctx:GrammarParser.SimpleAssignmentContext):
        pass

    # Exit a parse tree produced by GrammarParser#SimpleAssignment.
    def exitSimpleAssignment(self, ctx:GrammarParser.SimpleAssignmentContext):
        pass


    # Enter a parse tree produced by GrammarParser#DereferenceAssignment.
    def enterDereferenceAssignment(self, ctx:GrammarParser.DereferenceAssignmentContext):
        pass

    # Exit a parse tree produced by GrammarParser#DereferenceAssignment.
    def exitDereferenceAssignment(self, ctx:GrammarParser.DereferenceAssignmentContext):
        pass


    # Enter a parse tree produced by GrammarParser#CompoundAssignment.
    def enterCompoundAssignment(self, ctx:GrammarParser.CompoundAssignmentContext):
        pass

    # Exit a parse tree produced by GrammarParser#CompoundAssignment.
    def exitCompoundAssignment(self, ctx:GrammarParser.CompoundAssignmentContext):
        pass


    # Enter a parse tree produced by GrammarParser#StructAndUnionFieldAssignment.
    def enterStructAndUnionFieldAssignment(self, ctx:GrammarParser.StructAndUnionFieldAssignmentContext):
        pass

    # Exit a parse tree produced by GrammarParser#StructAndUnionFieldAssignment.
    def exitStructAndUnionFieldAssignment(self, ctx:GrammarParser.StructAndUnionFieldAssignmentContext):
        pass


    # Enter a parse tree produced by GrammarParser#StructAndUnionPointerAssignment.
    def enterStructAndUnionPointerAssignment(self, ctx:GrammarParser.StructAndUnionPointerAssignmentContext):
        pass

    # Exit a parse tree produced by GrammarParser#StructAndUnionPointerAssignment.
    def exitStructAndUnionPointerAssignment(self, ctx:GrammarParser.StructAndUnionPointerAssignmentContext):
        pass


    # Enter a parse tree produced by GrammarParser#enumDeclaration.
    def enterEnumDeclaration(self, ctx:GrammarParser.EnumDeclarationContext):
        pass

    # Exit a parse tree produced by GrammarParser#enumDeclaration.
    def exitEnumDeclaration(self, ctx:GrammarParser.EnumDeclarationContext):
        pass


    # Enter a parse tree produced by GrammarParser#enumList.
    def enterEnumList(self, ctx:GrammarParser.EnumListContext):
        pass

    # Exit a parse tree produced by GrammarParser#enumList.
    def exitEnumList(self, ctx:GrammarParser.EnumListContext):
        pass


    # Enter a parse tree produced by GrammarParser#enumValue.
    def enterEnumValue(self, ctx:GrammarParser.EnumValueContext):
        pass

    # Exit a parse tree produced by GrammarParser#enumValue.
    def exitEnumValue(self, ctx:GrammarParser.EnumValueContext):
        pass


    # Enter a parse tree produced by GrammarParser#switch.
    def enterSwitch(self, ctx:GrammarParser.SwitchContext):
        pass

    # Exit a parse tree produced by GrammarParser#switch.
    def exitSwitch(self, ctx:GrammarParser.SwitchContext):
        pass


    # Enter a parse tree produced by GrammarParser#CaseLabel.
    def enterCaseLabel(self, ctx:GrammarParser.CaseLabelContext):
        pass

    # Exit a parse tree produced by GrammarParser#CaseLabel.
    def exitCaseLabel(self, ctx:GrammarParser.CaseLabelContext):
        pass


    # Enter a parse tree produced by GrammarParser#DefaultLabel.
    def enterDefaultLabel(self, ctx:GrammarParser.DefaultLabelContext):
        pass

    # Exit a parse tree produced by GrammarParser#DefaultLabel.
    def exitDefaultLabel(self, ctx:GrammarParser.DefaultLabelContext):
        pass


    # Enter a parse tree produced by GrammarParser#constExpr.
    def enterConstExpr(self, ctx:GrammarParser.ConstExprContext):
        pass

    # Exit a parse tree produced by GrammarParser#constExpr.
    def exitConstExpr(self, ctx:GrammarParser.ConstExprContext):
        pass


    # Enter a parse tree produced by GrammarParser#break.
    def enterBreak(self, ctx:GrammarParser.BreakContext):
        pass

    # Exit a parse tree produced by GrammarParser#break.
    def exitBreak(self, ctx:GrammarParser.BreakContext):
        pass


    # Enter a parse tree produced by GrammarParser#continue.
    def enterContinue(self, ctx:GrammarParser.ContinueContext):
        pass

    # Exit a parse tree produced by GrammarParser#continue.
    def exitContinue(self, ctx:GrammarParser.ContinueContext):
        pass


    # Enter a parse tree produced by GrammarParser#globalDeclarations.
    def enterGlobalDeclarations(self, ctx:GrammarParser.GlobalDeclarationsContext):
        pass

    # Exit a parse tree produced by GrammarParser#globalDeclarations.
    def exitGlobalDeclarations(self, ctx:GrammarParser.GlobalDeclarationsContext):
        pass


    # Enter a parse tree produced by GrammarParser#structDeclaration.
    def enterStructDeclaration(self, ctx:GrammarParser.StructDeclarationContext):
        pass

    # Exit a parse tree produced by GrammarParser#structDeclaration.
    def exitStructDeclaration(self, ctx:GrammarParser.StructDeclarationContext):
        pass


    # Enter a parse tree produced by GrammarParser#structMemberList.
    def enterStructMemberList(self, ctx:GrammarParser.StructMemberListContext):
        pass

    # Exit a parse tree produced by GrammarParser#structMemberList.
    def exitStructMemberList(self, ctx:GrammarParser.StructMemberListContext):
        pass


    # Enter a parse tree produced by GrammarParser#structMember.
    def enterStructMember(self, ctx:GrammarParser.StructMemberContext):
        pass

    # Exit a parse tree produced by GrammarParser#structMember.
    def exitStructMember(self, ctx:GrammarParser.StructMemberContext):
        pass


    # Enter a parse tree produced by GrammarParser#structMemberType.
    def enterStructMemberType(self, ctx:GrammarParser.StructMemberTypeContext):
        pass

    # Exit a parse tree produced by GrammarParser#structMemberType.
    def exitStructMemberType(self, ctx:GrammarParser.StructMemberTypeContext):
        pass


    # Enter a parse tree produced by GrammarParser#unionDeclaration.
    def enterUnionDeclaration(self, ctx:GrammarParser.UnionDeclarationContext):
        pass

    # Exit a parse tree produced by GrammarParser#unionDeclaration.
    def exitUnionDeclaration(self, ctx:GrammarParser.UnionDeclarationContext):
        pass


    # Enter a parse tree produced by GrammarParser#unionMemberList.
    def enterUnionMemberList(self, ctx:GrammarParser.UnionMemberListContext):
        pass

    # Exit a parse tree produced by GrammarParser#unionMemberList.
    def exitUnionMemberList(self, ctx:GrammarParser.UnionMemberListContext):
        pass


    # Enter a parse tree produced by GrammarParser#unionMember.
    def enterUnionMember(self, ctx:GrammarParser.UnionMemberContext):
        pass

    # Exit a parse tree produced by GrammarParser#unionMember.
    def exitUnionMember(self, ctx:GrammarParser.UnionMemberContext):
        pass


    # Enter a parse tree produced by GrammarParser#unionMemberType.
    def enterUnionMemberType(self, ctx:GrammarParser.UnionMemberTypeContext):
        pass

    # Exit a parse tree produced by GrammarParser#unionMemberType.
    def exitUnionMemberType(self, ctx:GrammarParser.UnionMemberTypeContext):
        pass



del GrammarParser