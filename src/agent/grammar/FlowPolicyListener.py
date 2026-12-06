# Generated from FlowPolicy.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .FlowPolicyParser import FlowPolicyParser
else:
    from FlowPolicyParser import FlowPolicyParser

# This class defines a complete listener for a parse tree produced by FlowPolicyParser.
class FlowPolicyListener(ParseTreeListener):

    # Enter a parse tree produced by FlowPolicyParser#program.
    def enterProgram(self, ctx:FlowPolicyParser.ProgramContext):
        pass

    # Exit a parse tree produced by FlowPolicyParser#program.
    def exitProgram(self, ctx:FlowPolicyParser.ProgramContext):
        pass


    # Enter a parse tree produced by FlowPolicyParser#statement.
    def enterStatement(self, ctx:FlowPolicyParser.StatementContext):
        pass

    # Exit a parse tree produced by FlowPolicyParser#statement.
    def exitStatement(self, ctx:FlowPolicyParser.StatementContext):
        pass


    # Enter a parse tree produced by FlowPolicyParser#rule.
    def enterRule(self, ctx:FlowPolicyParser.RuleContext):
        pass

    # Exit a parse tree produced by FlowPolicyParser#rule.
    def exitRule(self, ctx:FlowPolicyParser.RuleContext):
        pass


    # Enter a parse tree produced by FlowPolicyParser#guard.
    def enterGuard(self, ctx:FlowPolicyParser.GuardContext):
        pass

    # Exit a parse tree produced by FlowPolicyParser#guard.
    def exitGuard(self, ctx:FlowPolicyParser.GuardContext):
        pass


    # Enter a parse tree produced by FlowPolicyParser#labeling.
    def enterLabeling(self, ctx:FlowPolicyParser.LabelingContext):
        pass

    # Exit a parse tree produced by FlowPolicyParser#labeling.
    def exitLabeling(self, ctx:FlowPolicyParser.LabelingContext):
        pass


    # Enter a parse tree produced by FlowPolicyParser#validation.
    def enterValidation(self, ctx:FlowPolicyParser.ValidationContext):
        pass

    # Exit a parse tree produced by FlowPolicyParser#validation.
    def exitValidation(self, ctx:FlowPolicyParser.ValidationContext):
        pass



del FlowPolicyParser