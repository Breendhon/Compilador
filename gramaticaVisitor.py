# Generated from gramatica.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .gramaticaParser import gramaticaParser
else:
    from gramaticaParser import gramaticaParser

# This class defines a complete generic visitor for a parse tree produced by gramaticaParser.

class gramaticaVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by gramaticaParser#program.
    def visitProgram(self, ctx:gramaticaParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#statement.
    def visitStatement(self, ctx:gramaticaParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#block.
    def visitBlock(self, ctx:gramaticaParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#variableDeclaration.
    def visitVariableDeclaration(self, ctx:gramaticaParser.VariableDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#assignment.
    def visitAssignment(self, ctx:gramaticaParser.AssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#compoundAssignment.
    def visitCompoundAssignment(self, ctx:gramaticaParser.CompoundAssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#ifStatement.
    def visitIfStatement(self, ctx:gramaticaParser.IfStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#forStatement.
    def visitForStatement(self, ctx:gramaticaParser.ForStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#whileStatement.
    def visitWhileStatement(self, ctx:gramaticaParser.WhileStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#printStatement.
    def visitPrintStatement(self, ctx:gramaticaParser.PrintStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#expressionStatement.
    def visitExpressionStatement(self, ctx:gramaticaParser.ExpressionStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#returnStatement.
    def visitReturnStatement(self, ctx:gramaticaParser.ReturnStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#functionDeclaration.
    def visitFunctionDeclaration(self, ctx:gramaticaParser.FunctionDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#parameterList.
    def visitParameterList(self, ctx:gramaticaParser.ParameterListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#parameter.
    def visitParameter(self, ctx:gramaticaParser.ParameterContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#intType.
    def visitIntType(self, ctx:gramaticaParser.IntTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#stringType.
    def visitStringType(self, ctx:gramaticaParser.StringTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#boolType.
    def visitBoolType(self, ctx:gramaticaParser.BoolTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#doubleType.
    def visitDoubleType(self, ctx:gramaticaParser.DoubleTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#arrayType.
    def visitArrayType(self, ctx:gramaticaParser.ArrayTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#voidType.
    def visitVoidType(self, ctx:gramaticaParser.VoidTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#logicalOrExpr.
    def visitLogicalOrExpr(self, ctx:gramaticaParser.LogicalOrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#halfOpenRangeExpr.
    def visitHalfOpenRangeExpr(self, ctx:gramaticaParser.HalfOpenRangeExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#unaryExpr.
    def visitUnaryExpr(self, ctx:gramaticaParser.UnaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#primaryExpr.
    def visitPrimaryExpr(self, ctx:gramaticaParser.PrimaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#logicalAndExpr.
    def visitLogicalAndExpr(self, ctx:gramaticaParser.LogicalAndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#closedRangeExpr.
    def visitClosedRangeExpr(self, ctx:gramaticaParser.ClosedRangeExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#postfixExpr.
    def visitPostfixExpr(self, ctx:gramaticaParser.PostfixExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#additiveExpr.
    def visitAdditiveExpr(self, ctx:gramaticaParser.AdditiveExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#relationalExpr.
    def visitRelationalExpr(self, ctx:gramaticaParser.RelationalExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#multiplicativeExpr.
    def visitMultiplicativeExpr(self, ctx:gramaticaParser.MultiplicativeExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#equalityExpr.
    def visitEqualityExpr(self, ctx:gramaticaParser.EqualityExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#parenExpr.
    def visitParenExpr(self, ctx:gramaticaParser.ParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#literalExpr.
    def visitLiteralExpr(self, ctx:gramaticaParser.LiteralExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#functionCallExpr.
    def visitFunctionCallExpr(self, ctx:gramaticaParser.FunctionCallExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#arrayAccessExpr.
    def visitArrayAccessExpr(self, ctx:gramaticaParser.ArrayAccessExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#identifierExpr.
    def visitIdentifierExpr(self, ctx:gramaticaParser.IdentifierExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#arrayLiteralExpr.
    def visitArrayLiteralExpr(self, ctx:gramaticaParser.ArrayLiteralExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#readIntExpr.
    def visitReadIntExpr(self, ctx:gramaticaParser.ReadIntExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#readStringExpr.
    def visitReadStringExpr(self, ctx:gramaticaParser.ReadStringExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#argumentList.
    def visitArgumentList(self, ctx:gramaticaParser.ArgumentListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#intLiteral.
    def visitIntLiteral(self, ctx:gramaticaParser.IntLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#doubleLiteral.
    def visitDoubleLiteral(self, ctx:gramaticaParser.DoubleLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#stringLiteral.
    def visitStringLiteral(self, ctx:gramaticaParser.StringLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#trueLiteral.
    def visitTrueLiteral(self, ctx:gramaticaParser.TrueLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#falseLiteral.
    def visitFalseLiteral(self, ctx:gramaticaParser.FalseLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#nilLiteral.
    def visitNilLiteral(self, ctx:gramaticaParser.NilLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by gramaticaParser#arrayLiteral.
    def visitArrayLiteral(self, ctx:gramaticaParser.ArrayLiteralContext):
        return self.visitChildren(ctx)



del gramaticaParser