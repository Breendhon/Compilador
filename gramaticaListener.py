# Generated from gramatica.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .gramaticaParser import gramaticaParser
else:
    from gramaticaParser import gramaticaParser

# This class defines a complete listener for a parse tree produced by gramaticaParser.
class gramaticaListener(ParseTreeListener):

    # Enter a parse tree produced by gramaticaParser#program.
    def enterProgram(self, ctx:gramaticaParser.ProgramContext):
        pass

    # Exit a parse tree produced by gramaticaParser#program.
    def exitProgram(self, ctx:gramaticaParser.ProgramContext):
        pass


    # Enter a parse tree produced by gramaticaParser#statement.
    def enterStatement(self, ctx:gramaticaParser.StatementContext):
        pass

    # Exit a parse tree produced by gramaticaParser#statement.
    def exitStatement(self, ctx:gramaticaParser.StatementContext):
        pass


    # Enter a parse tree produced by gramaticaParser#block.
    def enterBlock(self, ctx:gramaticaParser.BlockContext):
        pass

    # Exit a parse tree produced by gramaticaParser#block.
    def exitBlock(self, ctx:gramaticaParser.BlockContext):
        pass


    # Enter a parse tree produced by gramaticaParser#variableDeclaration.
    def enterVariableDeclaration(self, ctx:gramaticaParser.VariableDeclarationContext):
        pass

    # Exit a parse tree produced by gramaticaParser#variableDeclaration.
    def exitVariableDeclaration(self, ctx:gramaticaParser.VariableDeclarationContext):
        pass


    # Enter a parse tree produced by gramaticaParser#assignment.
    def enterAssignment(self, ctx:gramaticaParser.AssignmentContext):
        pass

    # Exit a parse tree produced by gramaticaParser#assignment.
    def exitAssignment(self, ctx:gramaticaParser.AssignmentContext):
        pass


    # Enter a parse tree produced by gramaticaParser#compoundAssignment.
    def enterCompoundAssignment(self, ctx:gramaticaParser.CompoundAssignmentContext):
        pass

    # Exit a parse tree produced by gramaticaParser#compoundAssignment.
    def exitCompoundAssignment(self, ctx:gramaticaParser.CompoundAssignmentContext):
        pass


    # Enter a parse tree produced by gramaticaParser#ifStatement.
    def enterIfStatement(self, ctx:gramaticaParser.IfStatementContext):
        pass

    # Exit a parse tree produced by gramaticaParser#ifStatement.
    def exitIfStatement(self, ctx:gramaticaParser.IfStatementContext):
        pass


    # Enter a parse tree produced by gramaticaParser#forStatement.
    def enterForStatement(self, ctx:gramaticaParser.ForStatementContext):
        pass

    # Exit a parse tree produced by gramaticaParser#forStatement.
    def exitForStatement(self, ctx:gramaticaParser.ForStatementContext):
        pass


    # Enter a parse tree produced by gramaticaParser#whileStatement.
    def enterWhileStatement(self, ctx:gramaticaParser.WhileStatementContext):
        pass

    # Exit a parse tree produced by gramaticaParser#whileStatement.
    def exitWhileStatement(self, ctx:gramaticaParser.WhileStatementContext):
        pass


    # Enter a parse tree produced by gramaticaParser#printStatement.
    def enterPrintStatement(self, ctx:gramaticaParser.PrintStatementContext):
        pass

    # Exit a parse tree produced by gramaticaParser#printStatement.
    def exitPrintStatement(self, ctx:gramaticaParser.PrintStatementContext):
        pass


    # Enter a parse tree produced by gramaticaParser#expressionStatement.
    def enterExpressionStatement(self, ctx:gramaticaParser.ExpressionStatementContext):
        pass

    # Exit a parse tree produced by gramaticaParser#expressionStatement.
    def exitExpressionStatement(self, ctx:gramaticaParser.ExpressionStatementContext):
        pass


    # Enter a parse tree produced by gramaticaParser#returnStatement.
    def enterReturnStatement(self, ctx:gramaticaParser.ReturnStatementContext):
        pass

    # Exit a parse tree produced by gramaticaParser#returnStatement.
    def exitReturnStatement(self, ctx:gramaticaParser.ReturnStatementContext):
        pass


    # Enter a parse tree produced by gramaticaParser#functionDeclaration.
    def enterFunctionDeclaration(self, ctx:gramaticaParser.FunctionDeclarationContext):
        pass

    # Exit a parse tree produced by gramaticaParser#functionDeclaration.
    def exitFunctionDeclaration(self, ctx:gramaticaParser.FunctionDeclarationContext):
        pass


    # Enter a parse tree produced by gramaticaParser#parameterList.
    def enterParameterList(self, ctx:gramaticaParser.ParameterListContext):
        pass

    # Exit a parse tree produced by gramaticaParser#parameterList.
    def exitParameterList(self, ctx:gramaticaParser.ParameterListContext):
        pass


    # Enter a parse tree produced by gramaticaParser#parameter.
    def enterParameter(self, ctx:gramaticaParser.ParameterContext):
        pass

    # Exit a parse tree produced by gramaticaParser#parameter.
    def exitParameter(self, ctx:gramaticaParser.ParameterContext):
        pass


    # Enter a parse tree produced by gramaticaParser#intType.
    def enterIntType(self, ctx:gramaticaParser.IntTypeContext):
        pass

    # Exit a parse tree produced by gramaticaParser#intType.
    def exitIntType(self, ctx:gramaticaParser.IntTypeContext):
        pass


    # Enter a parse tree produced by gramaticaParser#stringType.
    def enterStringType(self, ctx:gramaticaParser.StringTypeContext):
        pass

    # Exit a parse tree produced by gramaticaParser#stringType.
    def exitStringType(self, ctx:gramaticaParser.StringTypeContext):
        pass


    # Enter a parse tree produced by gramaticaParser#boolType.
    def enterBoolType(self, ctx:gramaticaParser.BoolTypeContext):
        pass

    # Exit a parse tree produced by gramaticaParser#boolType.
    def exitBoolType(self, ctx:gramaticaParser.BoolTypeContext):
        pass


    # Enter a parse tree produced by gramaticaParser#doubleType.
    def enterDoubleType(self, ctx:gramaticaParser.DoubleTypeContext):
        pass

    # Exit a parse tree produced by gramaticaParser#doubleType.
    def exitDoubleType(self, ctx:gramaticaParser.DoubleTypeContext):
        pass


    # Enter a parse tree produced by gramaticaParser#arrayType.
    def enterArrayType(self, ctx:gramaticaParser.ArrayTypeContext):
        pass

    # Exit a parse tree produced by gramaticaParser#arrayType.
    def exitArrayType(self, ctx:gramaticaParser.ArrayTypeContext):
        pass


    # Enter a parse tree produced by gramaticaParser#voidType.
    def enterVoidType(self, ctx:gramaticaParser.VoidTypeContext):
        pass

    # Exit a parse tree produced by gramaticaParser#voidType.
    def exitVoidType(self, ctx:gramaticaParser.VoidTypeContext):
        pass


    # Enter a parse tree produced by gramaticaParser#logicalOrExpr.
    def enterLogicalOrExpr(self, ctx:gramaticaParser.LogicalOrExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#logicalOrExpr.
    def exitLogicalOrExpr(self, ctx:gramaticaParser.LogicalOrExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#halfOpenRangeExpr.
    def enterHalfOpenRangeExpr(self, ctx:gramaticaParser.HalfOpenRangeExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#halfOpenRangeExpr.
    def exitHalfOpenRangeExpr(self, ctx:gramaticaParser.HalfOpenRangeExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#unaryExpr.
    def enterUnaryExpr(self, ctx:gramaticaParser.UnaryExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#unaryExpr.
    def exitUnaryExpr(self, ctx:gramaticaParser.UnaryExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#primaryExpr.
    def enterPrimaryExpr(self, ctx:gramaticaParser.PrimaryExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#primaryExpr.
    def exitPrimaryExpr(self, ctx:gramaticaParser.PrimaryExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#logicalAndExpr.
    def enterLogicalAndExpr(self, ctx:gramaticaParser.LogicalAndExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#logicalAndExpr.
    def exitLogicalAndExpr(self, ctx:gramaticaParser.LogicalAndExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#closedRangeExpr.
    def enterClosedRangeExpr(self, ctx:gramaticaParser.ClosedRangeExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#closedRangeExpr.
    def exitClosedRangeExpr(self, ctx:gramaticaParser.ClosedRangeExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#postfixExpr.
    def enterPostfixExpr(self, ctx:gramaticaParser.PostfixExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#postfixExpr.
    def exitPostfixExpr(self, ctx:gramaticaParser.PostfixExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#additiveExpr.
    def enterAdditiveExpr(self, ctx:gramaticaParser.AdditiveExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#additiveExpr.
    def exitAdditiveExpr(self, ctx:gramaticaParser.AdditiveExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#relationalExpr.
    def enterRelationalExpr(self, ctx:gramaticaParser.RelationalExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#relationalExpr.
    def exitRelationalExpr(self, ctx:gramaticaParser.RelationalExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#multiplicativeExpr.
    def enterMultiplicativeExpr(self, ctx:gramaticaParser.MultiplicativeExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#multiplicativeExpr.
    def exitMultiplicativeExpr(self, ctx:gramaticaParser.MultiplicativeExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#equalityExpr.
    def enterEqualityExpr(self, ctx:gramaticaParser.EqualityExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#equalityExpr.
    def exitEqualityExpr(self, ctx:gramaticaParser.EqualityExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#parenExpr.
    def enterParenExpr(self, ctx:gramaticaParser.ParenExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#parenExpr.
    def exitParenExpr(self, ctx:gramaticaParser.ParenExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#literalExpr.
    def enterLiteralExpr(self, ctx:gramaticaParser.LiteralExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#literalExpr.
    def exitLiteralExpr(self, ctx:gramaticaParser.LiteralExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#functionCallExpr.
    def enterFunctionCallExpr(self, ctx:gramaticaParser.FunctionCallExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#functionCallExpr.
    def exitFunctionCallExpr(self, ctx:gramaticaParser.FunctionCallExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#arrayAccessExpr.
    def enterArrayAccessExpr(self, ctx:gramaticaParser.ArrayAccessExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#arrayAccessExpr.
    def exitArrayAccessExpr(self, ctx:gramaticaParser.ArrayAccessExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#identifierExpr.
    def enterIdentifierExpr(self, ctx:gramaticaParser.IdentifierExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#identifierExpr.
    def exitIdentifierExpr(self, ctx:gramaticaParser.IdentifierExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#arrayLiteralExpr.
    def enterArrayLiteralExpr(self, ctx:gramaticaParser.ArrayLiteralExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#arrayLiteralExpr.
    def exitArrayLiteralExpr(self, ctx:gramaticaParser.ArrayLiteralExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#readIntExpr.
    def enterReadIntExpr(self, ctx:gramaticaParser.ReadIntExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#readIntExpr.
    def exitReadIntExpr(self, ctx:gramaticaParser.ReadIntExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#readStringExpr.
    def enterReadStringExpr(self, ctx:gramaticaParser.ReadStringExprContext):
        pass

    # Exit a parse tree produced by gramaticaParser#readStringExpr.
    def exitReadStringExpr(self, ctx:gramaticaParser.ReadStringExprContext):
        pass


    # Enter a parse tree produced by gramaticaParser#argumentList.
    def enterArgumentList(self, ctx:gramaticaParser.ArgumentListContext):
        pass

    # Exit a parse tree produced by gramaticaParser#argumentList.
    def exitArgumentList(self, ctx:gramaticaParser.ArgumentListContext):
        pass


    # Enter a parse tree produced by gramaticaParser#intLiteral.
    def enterIntLiteral(self, ctx:gramaticaParser.IntLiteralContext):
        pass

    # Exit a parse tree produced by gramaticaParser#intLiteral.
    def exitIntLiteral(self, ctx:gramaticaParser.IntLiteralContext):
        pass


    # Enter a parse tree produced by gramaticaParser#doubleLiteral.
    def enterDoubleLiteral(self, ctx:gramaticaParser.DoubleLiteralContext):
        pass

    # Exit a parse tree produced by gramaticaParser#doubleLiteral.
    def exitDoubleLiteral(self, ctx:gramaticaParser.DoubleLiteralContext):
        pass


    # Enter a parse tree produced by gramaticaParser#stringLiteral.
    def enterStringLiteral(self, ctx:gramaticaParser.StringLiteralContext):
        pass

    # Exit a parse tree produced by gramaticaParser#stringLiteral.
    def exitStringLiteral(self, ctx:gramaticaParser.StringLiteralContext):
        pass


    # Enter a parse tree produced by gramaticaParser#trueLiteral.
    def enterTrueLiteral(self, ctx:gramaticaParser.TrueLiteralContext):
        pass

    # Exit a parse tree produced by gramaticaParser#trueLiteral.
    def exitTrueLiteral(self, ctx:gramaticaParser.TrueLiteralContext):
        pass


    # Enter a parse tree produced by gramaticaParser#falseLiteral.
    def enterFalseLiteral(self, ctx:gramaticaParser.FalseLiteralContext):
        pass

    # Exit a parse tree produced by gramaticaParser#falseLiteral.
    def exitFalseLiteral(self, ctx:gramaticaParser.FalseLiteralContext):
        pass


    # Enter a parse tree produced by gramaticaParser#nilLiteral.
    def enterNilLiteral(self, ctx:gramaticaParser.NilLiteralContext):
        pass

    # Exit a parse tree produced by gramaticaParser#nilLiteral.
    def exitNilLiteral(self, ctx:gramaticaParser.NilLiteralContext):
        pass


    # Enter a parse tree produced by gramaticaParser#arrayLiteral.
    def enterArrayLiteral(self, ctx:gramaticaParser.ArrayLiteralContext):
        pass

    # Exit a parse tree produced by gramaticaParser#arrayLiteral.
    def exitArrayLiteral(self, ctx:gramaticaParser.ArrayLiteralContext):
        pass



del gramaticaParser