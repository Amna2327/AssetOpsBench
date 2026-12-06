# Generated from Rules.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .RulesParser import RulesParser
else:
    from RulesParser import RulesParser

# This class defines a complete generic visitor for a parse tree produced by RulesParser.

class RulesVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by RulesParser#program.
    def visitProgram(self, ctx:RulesParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#statement.
    def visitStatement(self, ctx:RulesParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#rule.
    def visitRule(self, ctx:RulesParser.RuleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#guard.
    def visitGuard(self, ctx:RulesParser.GuardContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#labeling.
    def visitLabeling(self, ctx:RulesParser.LabelingContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#validation.
    def visitValidation(self, ctx:RulesParser.ValidationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#asset.
    def visitAsset(self, ctx:RulesParser.AssetContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#assetName.
    def visitAssetName(self, ctx:RulesParser.AssetNameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#source.
    def visitSource(self, ctx:RulesParser.SourceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#exhaustive.
    def visitExhaustive(self, ctx:RulesParser.ExhaustiveContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#modes.
    def visitModes(self, ctx:RulesParser.ModesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RulesParser#failureMode.
    def visitFailureMode(self, ctx:RulesParser.FailureModeContext):
        return self.visitChildren(ctx)



del RulesParser