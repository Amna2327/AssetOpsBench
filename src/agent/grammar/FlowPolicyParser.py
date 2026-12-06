# Generated from FlowPolicy.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,42,95,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,1,0,4,
        0,14,8,0,11,0,12,0,15,1,0,1,0,1,1,1,1,1,1,3,1,23,8,1,1,2,1,2,1,2,
        1,2,1,2,1,2,1,2,5,2,32,8,2,10,2,12,2,35,9,2,1,2,1,2,1,2,1,2,1,2,
        1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,
        1,2,1,2,1,2,1,2,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,
        1,3,1,3,1,3,3,3,77,8,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,
        5,1,5,1,5,1,5,1,5,1,5,1,5,0,0,6,0,2,4,6,8,10,0,0,93,0,13,1,0,0,0,
        2,22,1,0,0,0,4,24,1,0,0,0,6,76,1,0,0,0,8,78,1,0,0,0,10,88,1,0,0,
        0,12,14,3,2,1,0,13,12,1,0,0,0,14,15,1,0,0,0,15,13,1,0,0,0,15,16,
        1,0,0,0,16,17,1,0,0,0,17,18,5,0,0,1,18,1,1,0,0,0,19,23,3,4,2,0,20,
        23,3,8,4,0,21,23,3,10,5,0,22,19,1,0,0,0,22,20,1,0,0,0,22,21,1,0,
        0,0,23,3,1,0,0,0,24,25,5,1,0,0,25,26,5,39,0,0,26,27,5,2,0,0,27,28,
        5,41,0,0,28,29,5,3,0,0,29,33,5,41,0,0,30,32,3,6,3,0,31,30,1,0,0,
        0,32,35,1,0,0,0,33,31,1,0,0,0,33,34,1,0,0,0,34,36,1,0,0,0,35,33,
        1,0,0,0,36,37,5,4,0,0,37,38,5,5,0,0,38,39,5,6,0,0,39,40,5,41,0,0,
        40,41,5,7,0,0,41,42,5,41,0,0,42,43,5,8,0,0,43,44,5,9,0,0,44,45,5,
        10,0,0,45,46,5,11,0,0,46,47,5,12,0,0,47,48,5,40,0,0,48,49,5,13,0,
        0,49,50,5,14,0,0,50,51,5,40,0,0,51,52,5,15,0,0,52,53,5,40,0,0,53,
        54,5,16,0,0,54,55,5,17,0,0,55,56,5,18,0,0,56,57,5,19,0,0,57,58,5,
        20,0,0,58,59,5,21,0,0,59,60,5,22,0,0,60,5,1,0,0,0,61,62,5,23,0,0,
        62,63,5,24,0,0,63,64,5,25,0,0,64,65,5,40,0,0,65,66,5,26,0,0,66,67,
        5,6,0,0,67,68,5,27,0,0,68,77,5,22,0,0,69,70,5,23,0,0,70,71,5,28,
        0,0,71,72,5,40,0,0,72,73,5,29,0,0,73,74,5,30,0,0,74,75,5,40,0,0,
        75,77,5,22,0,0,76,61,1,0,0,0,76,69,1,0,0,0,77,7,1,0,0,0,78,79,5,
        31,0,0,79,80,5,41,0,0,80,81,5,4,0,0,81,82,5,41,0,0,82,83,5,32,0,
        0,83,84,5,10,0,0,84,85,5,33,0,0,85,86,5,34,0,0,86,87,5,22,0,0,87,
        9,1,0,0,0,88,89,5,35,0,0,89,90,5,36,0,0,90,91,5,37,0,0,91,92,5,38,
        0,0,92,93,5,22,0,0,93,11,1,0,0,0,4,15,22,33,76
    ]

class FlowPolicyParser ( Parser ):

    grammarFileName = "FlowPolicy.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'RULE'", "'ON'", "'WATCH'", "'USING'", 
                     "'LABELS'", "'OF'", "'AND'", "'WHEN'", "'NOT'", "'OFF'", 
                     "'AVERAGE'", "'OVER'", "'READINGS'", "'BELOW'", "'FOR'", 
                     "'IN'", "'A'", "'ROW'", "'THEN'", "'CREATE'", "'WORKORDER'", 
                     "';'", "'REQUIRE'", "'FRESH'", "'WITHIN'", "'HOURS'", 
                     "'REFERENCE'", "'INTERVAL'", "'SECONDS'", "'TOLERANCE'", 
                     "'LABEL'", "'AS'", "'DROPOUT'", "'RUNNING'", "'VALIDATE'", 
                     "'FAILURE_CODE'", "'AGAINST'", "'CATALOG'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "ID", "NUMBER", 
                      "STRING", "WS" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_rule = 2
    RULE_guard = 3
    RULE_labeling = 4
    RULE_validation = 5

    ruleNames =  [ "program", "statement", "rule", "guard", "labeling", 
                   "validation" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    T__25=26
    T__26=27
    T__27=28
    T__28=29
    T__29=30
    T__30=31
    T__31=32
    T__32=33
    T__33=34
    T__34=35
    T__35=36
    T__36=37
    T__37=38
    ID=39
    NUMBER=40
    STRING=41
    WS=42

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(FlowPolicyParser.EOF, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FlowPolicyParser.StatementContext)
            else:
                return self.getTypedRuleContext(FlowPolicyParser.StatementContext,i)


        def getRuleIndex(self):
            return FlowPolicyParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = FlowPolicyParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 13 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 12
                self.statement()
                self.state = 15 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 36507222018) != 0)):
                    break

            self.state = 17
            self.match(FlowPolicyParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def rule_(self):
            return self.getTypedRuleContext(FlowPolicyParser.RuleContext,0)


        def labeling(self):
            return self.getTypedRuleContext(FlowPolicyParser.LabelingContext,0)


        def validation(self):
            return self.getTypedRuleContext(FlowPolicyParser.ValidationContext,0)


        def getRuleIndex(self):
            return FlowPolicyParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = FlowPolicyParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 22
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 19
                self.rule_()
                pass
            elif token in [31]:
                self.enterOuterAlt(localctx, 2)
                self.state = 20
                self.labeling()
                pass
            elif token in [35]:
                self.enterOuterAlt(localctx, 3)
                self.state = 21
                self.validation()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RuleContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(FlowPolicyParser.ID, 0)

        def STRING(self, i:int=None):
            if i is None:
                return self.getTokens(FlowPolicyParser.STRING)
            else:
                return self.getToken(FlowPolicyParser.STRING, i)

        def NUMBER(self, i:int=None):
            if i is None:
                return self.getTokens(FlowPolicyParser.NUMBER)
            else:
                return self.getToken(FlowPolicyParser.NUMBER, i)

        def guard(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FlowPolicyParser.GuardContext)
            else:
                return self.getTypedRuleContext(FlowPolicyParser.GuardContext,i)


        def getRuleIndex(self):
            return FlowPolicyParser.RULE_rule

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRule" ):
                listener.enterRule(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRule" ):
                listener.exitRule(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRule" ):
                return visitor.visitRule(self)
            else:
                return visitor.visitChildren(self)




    def rule_(self):

        localctx = FlowPolicyParser.RuleContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_rule)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 24
            self.match(FlowPolicyParser.T__0)
            self.state = 25
            self.match(FlowPolicyParser.ID)
            self.state = 26
            self.match(FlowPolicyParser.T__1)
            self.state = 27
            self.match(FlowPolicyParser.STRING)
            self.state = 28
            self.match(FlowPolicyParser.T__2)
            self.state = 29
            self.match(FlowPolicyParser.STRING)
            self.state = 33
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==23:
                self.state = 30
                self.guard()
                self.state = 35
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 36
            self.match(FlowPolicyParser.T__3)
            self.state = 37
            self.match(FlowPolicyParser.T__4)
            self.state = 38
            self.match(FlowPolicyParser.T__5)
            self.state = 39
            self.match(FlowPolicyParser.STRING)
            self.state = 40
            self.match(FlowPolicyParser.T__6)
            self.state = 41
            self.match(FlowPolicyParser.STRING)
            self.state = 42
            self.match(FlowPolicyParser.T__7)
            self.state = 43
            self.match(FlowPolicyParser.T__8)
            self.state = 44
            self.match(FlowPolicyParser.T__9)
            self.state = 45
            self.match(FlowPolicyParser.T__10)
            self.state = 46
            self.match(FlowPolicyParser.T__11)
            self.state = 47
            self.match(FlowPolicyParser.NUMBER)
            self.state = 48
            self.match(FlowPolicyParser.T__12)
            self.state = 49
            self.match(FlowPolicyParser.T__13)
            self.state = 50
            self.match(FlowPolicyParser.NUMBER)
            self.state = 51
            self.match(FlowPolicyParser.T__14)
            self.state = 52
            self.match(FlowPolicyParser.NUMBER)
            self.state = 53
            self.match(FlowPolicyParser.T__15)
            self.state = 54
            self.match(FlowPolicyParser.T__16)
            self.state = 55
            self.match(FlowPolicyParser.T__17)
            self.state = 56
            self.match(FlowPolicyParser.T__18)
            self.state = 57
            self.match(FlowPolicyParser.T__19)
            self.state = 58
            self.match(FlowPolicyParser.T__20)
            self.state = 59
            self.match(FlowPolicyParser.T__21)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class GuardContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self, i:int=None):
            if i is None:
                return self.getTokens(FlowPolicyParser.NUMBER)
            else:
                return self.getToken(FlowPolicyParser.NUMBER, i)

        def getRuleIndex(self):
            return FlowPolicyParser.RULE_guard

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGuard" ):
                listener.enterGuard(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGuard" ):
                listener.exitGuard(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGuard" ):
                return visitor.visitGuard(self)
            else:
                return visitor.visitChildren(self)




    def guard(self):

        localctx = FlowPolicyParser.GuardContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_guard)
        try:
            self.state = 76
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 61
                self.match(FlowPolicyParser.T__22)
                self.state = 62
                self.match(FlowPolicyParser.T__23)
                self.state = 63
                self.match(FlowPolicyParser.T__24)
                self.state = 64
                self.match(FlowPolicyParser.NUMBER)
                self.state = 65
                self.match(FlowPolicyParser.T__25)
                self.state = 66
                self.match(FlowPolicyParser.T__5)
                self.state = 67
                self.match(FlowPolicyParser.T__26)
                self.state = 68
                self.match(FlowPolicyParser.T__21)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 69
                self.match(FlowPolicyParser.T__22)
                self.state = 70
                self.match(FlowPolicyParser.T__27)
                self.state = 71
                self.match(FlowPolicyParser.NUMBER)
                self.state = 72
                self.match(FlowPolicyParser.T__28)
                self.state = 73
                self.match(FlowPolicyParser.T__29)
                self.state = 74
                self.match(FlowPolicyParser.NUMBER)
                self.state = 75
                self.match(FlowPolicyParser.T__21)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LabelingContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self, i:int=None):
            if i is None:
                return self.getTokens(FlowPolicyParser.STRING)
            else:
                return self.getToken(FlowPolicyParser.STRING, i)

        def getRuleIndex(self):
            return FlowPolicyParser.RULE_labeling

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLabeling" ):
                listener.enterLabeling(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLabeling" ):
                listener.exitLabeling(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLabeling" ):
                return visitor.visitLabeling(self)
            else:
                return visitor.visitChildren(self)




    def labeling(self):

        localctx = FlowPolicyParser.LabelingContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_labeling)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 78
            self.match(FlowPolicyParser.T__30)
            self.state = 79
            self.match(FlowPolicyParser.STRING)
            self.state = 80
            self.match(FlowPolicyParser.T__3)
            self.state = 81
            self.match(FlowPolicyParser.STRING)
            self.state = 82
            self.match(FlowPolicyParser.T__31)
            self.state = 83
            self.match(FlowPolicyParser.T__9)
            self.state = 84
            self.match(FlowPolicyParser.T__32)
            self.state = 85
            self.match(FlowPolicyParser.T__33)
            self.state = 86
            self.match(FlowPolicyParser.T__21)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValidationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return FlowPolicyParser.RULE_validation

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValidation" ):
                listener.enterValidation(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValidation" ):
                listener.exitValidation(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValidation" ):
                return visitor.visitValidation(self)
            else:
                return visitor.visitChildren(self)




    def validation(self):

        localctx = FlowPolicyParser.ValidationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_validation)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 88
            self.match(FlowPolicyParser.T__34)
            self.state = 89
            self.match(FlowPolicyParser.T__35)
            self.state = 90
            self.match(FlowPolicyParser.T__36)
            self.state = 91
            self.match(FlowPolicyParser.T__37)
            self.state = 92
            self.match(FlowPolicyParser.T__21)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





