# Generated from FlowPolicy.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .FlowPolicyParser import FlowPolicyParser
else:
    from FlowPolicyParser import FlowPolicyParser

# This class defines a complete generic visitor for a parse tree produced by FlowPolicyParser.

class FlowPolicyVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by FlowPolicyParser#program.
    def visitProgram(self, ctx:FlowPolicyParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by FlowPolicyParser#statement.
    def visitStatement(self, ctx:FlowPolicyParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by FlowPolicyParser#rule.
    def visitRule(self, ctx:FlowPolicyParser.RuleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by FlowPolicyParser#guard.
    def visitGuard(self, ctx:FlowPolicyParser.GuardContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by FlowPolicyParser#labeling.
    def visitLabeling(self, ctx:FlowPolicyParser.LabelingContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by FlowPolicyParser#validation.
    def visitValidation(self, ctx:FlowPolicyParser.ValidationContext):
        return self.visitChildren(ctx)



del FlowPolicyParser