# Generated from Rules.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .RulesParser import RulesParser
else:
    from RulesParser import RulesParser

# This class defines a complete listener for a parse tree produced by RulesParser.
class RulesListener(ParseTreeListener):

    # Enter a parse tree produced by RulesParser#program.
    def enterProgram(self, ctx:RulesParser.ProgramContext):
        pass

    # Exit a parse tree produced by RulesParser#program.
    def exitProgram(self, ctx:RulesParser.ProgramContext):
        pass


    # Enter a parse tree produced by RulesParser#statement.
    def enterStatement(self, ctx:RulesParser.StatementContext):
        pass

    # Exit a parse tree produced by RulesParser#statement.
    def exitStatement(self, ctx:RulesParser.StatementContext):
        pass


    # Enter a parse tree produced by RulesParser#rule.
    def enterRule(self, ctx:RulesParser.RuleContext):
        pass

    # Exit a parse tree produced by RulesParser#rule.
    def exitRule(self, ctx:RulesParser.RuleContext):
        pass


    # Enter a parse tree produced by RulesParser#guard.
    def enterGuard(self, ctx:RulesParser.GuardContext):
        pass

    # Exit a parse tree produced by RulesParser#guard.
    def exitGuard(self, ctx:RulesParser.GuardContext):
        pass


    # Enter a parse tree produced by RulesParser#labeling.
    def enterLabeling(self, ctx:RulesParser.LabelingContext):
        pass

    # Exit a parse tree produced by RulesParser#labeling.
    def exitLabeling(self, ctx:RulesParser.LabelingContext):
        pass


    # Enter a parse tree produced by RulesParser#validation.
    def enterValidation(self, ctx:RulesParser.ValidationContext):
        pass

    # Exit a parse tree produced by RulesParser#validation.
    def exitValidation(self, ctx:RulesParser.ValidationContext):
        pass


    # Enter a parse tree produced by RulesParser#asset.
    def enterAsset(self, ctx:RulesParser.AssetContext):
        pass

    # Exit a parse tree produced by RulesParser#asset.
    def exitAsset(self, ctx:RulesParser.AssetContext):
        pass


    # Enter a parse tree produced by RulesParser#assetName.
    def enterAssetName(self, ctx:RulesParser.AssetNameContext):
        pass

    # Exit a parse tree produced by RulesParser#assetName.
    def exitAssetName(self, ctx:RulesParser.AssetNameContext):
        pass


    # Enter a parse tree produced by RulesParser#source.
    def enterSource(self, ctx:RulesParser.SourceContext):
        pass

    # Exit a parse tree produced by RulesParser#source.
    def exitSource(self, ctx:RulesParser.SourceContext):
        pass


    # Enter a parse tree produced by RulesParser#exhaustive.
    def enterExhaustive(self, ctx:RulesParser.ExhaustiveContext):
        pass

    # Exit a parse tree produced by RulesParser#exhaustive.
    def exitExhaustive(self, ctx:RulesParser.ExhaustiveContext):
        pass


    # Enter a parse tree produced by RulesParser#modes.
    def enterModes(self, ctx:RulesParser.ModesContext):
        pass

    # Exit a parse tree produced by RulesParser#modes.
    def exitModes(self, ctx:RulesParser.ModesContext):
        pass


    # Enter a parse tree produced by RulesParser#failureMode.
    def enterFailureMode(self, ctx:RulesParser.FailureModeContext):
        pass

    # Exit a parse tree produced by RulesParser#failureMode.
    def exitFailureMode(self, ctx:RulesParser.FailureModeContext):
        pass



del RulesParser