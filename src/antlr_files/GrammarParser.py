# Generated from Grammar.g4 by ANTLR 4.13.2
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
        4,1,49,290,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,1,0,3,0,40,8,0,
        1,0,3,0,43,8,0,1,0,3,0,46,8,0,1,0,1,0,3,0,50,8,0,1,0,1,0,1,1,1,1,
        1,1,1,1,1,1,1,2,1,2,1,2,1,2,1,2,1,2,5,2,65,8,2,10,2,12,2,68,9,2,
        1,2,3,2,71,8,2,1,2,1,2,1,3,1,3,1,3,3,3,78,8,3,1,3,1,3,1,3,3,3,83,
        8,3,1,3,1,3,1,3,3,3,88,8,3,1,3,1,3,1,3,3,3,93,8,3,1,3,1,3,1,3,3,
        3,98,8,3,1,3,3,3,101,8,3,1,4,1,4,1,4,1,4,3,4,107,8,4,1,5,1,5,1,6,
        1,6,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,3,7,123,8,7,1,8,1,8,
        1,8,1,8,1,8,1,8,1,8,1,8,5,8,133,8,8,10,8,12,8,136,9,8,3,8,138,8,
        8,5,8,140,8,8,10,8,12,8,143,9,8,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,
        1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,5,9,167,
        8,9,10,9,12,9,170,9,9,1,9,1,9,5,9,174,8,9,10,9,12,9,177,9,9,1,9,
        1,9,3,9,181,8,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,4,9,190,8,9,11,9,12,
        9,191,3,9,194,8,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,
        9,1,9,1,9,1,9,1,9,1,9,1,9,5,9,214,8,9,10,9,12,9,217,9,9,1,10,1,10,
        1,11,3,11,222,8,11,1,11,1,11,3,11,226,8,11,1,11,1,11,1,11,3,11,231,
        8,11,1,11,5,11,234,8,11,10,11,12,11,237,9,11,1,12,1,12,1,12,1,12,
        3,12,243,8,12,1,13,1,13,3,13,247,8,13,1,13,1,13,1,14,1,14,1,14,5,
        14,254,8,14,10,14,12,14,257,9,14,1,15,1,15,3,15,261,8,15,1,16,1,
        16,5,16,265,8,16,10,16,12,16,268,9,16,1,17,1,17,1,18,1,18,1,18,1,
        18,1,18,5,18,277,8,18,10,18,12,18,280,9,18,1,18,1,18,1,18,1,18,1,
        18,1,18,3,18,288,8,18,1,18,0,1,18,19,0,2,4,6,8,10,12,14,16,18,20,
        22,24,26,28,30,32,34,36,0,11,1,0,47,48,1,0,33,34,2,0,20,21,35,36,
        2,0,18,19,41,41,1,0,20,21,1,0,22,23,1,0,24,26,3,0,2,2,4,4,27,30,
        1,0,31,32,2,0,42,44,46,46,2,0,5,5,38,39,321,0,39,1,0,0,0,2,53,1,
        0,0,0,4,58,1,0,0,0,6,100,1,0,0,0,8,102,1,0,0,0,10,108,1,0,0,0,12,
        110,1,0,0,0,14,122,1,0,0,0,16,124,1,0,0,0,18,193,1,0,0,0,20,218,
        1,0,0,0,22,221,1,0,0,0,24,238,1,0,0,0,26,244,1,0,0,0,28,250,1,0,
        0,0,30,260,1,0,0,0,32,262,1,0,0,0,34,269,1,0,0,0,36,287,1,0,0,0,
        38,40,3,12,6,0,39,38,1,0,0,0,39,40,1,0,0,0,40,42,1,0,0,0,41,43,3,
        2,1,0,42,41,1,0,0,0,42,43,1,0,0,0,43,45,1,0,0,0,44,46,3,12,6,0,45,
        44,1,0,0,0,45,46,1,0,0,0,46,47,1,0,0,0,47,49,3,4,2,0,48,50,3,12,
        6,0,49,48,1,0,0,0,49,50,1,0,0,0,50,51,1,0,0,0,51,52,5,0,0,1,52,1,
        1,0,0,0,53,54,5,1,0,0,54,55,5,2,0,0,55,56,5,3,0,0,56,57,5,4,0,0,
        57,3,1,0,0,0,58,59,5,5,0,0,59,60,5,6,0,0,60,61,5,7,0,0,61,62,5,8,
        0,0,62,66,5,9,0,0,63,65,3,6,3,0,64,63,1,0,0,0,65,68,1,0,0,0,66,64,
        1,0,0,0,66,67,1,0,0,0,67,70,1,0,0,0,68,66,1,0,0,0,69,71,3,8,4,0,
        70,69,1,0,0,0,70,71,1,0,0,0,71,72,1,0,0,0,72,73,5,10,0,0,73,5,1,
        0,0,0,74,75,3,24,12,0,75,77,5,11,0,0,76,78,3,12,6,0,77,76,1,0,0,
        0,77,78,1,0,0,0,78,101,1,0,0,0,79,80,3,18,9,0,80,82,5,11,0,0,81,
        83,3,12,6,0,82,81,1,0,0,0,82,83,1,0,0,0,83,101,1,0,0,0,84,85,3,22,
        11,0,85,87,5,11,0,0,86,88,3,12,6,0,87,86,1,0,0,0,87,88,1,0,0,0,88,
        101,1,0,0,0,89,90,3,36,18,0,90,92,5,11,0,0,91,93,3,12,6,0,92,91,
        1,0,0,0,92,93,1,0,0,0,93,101,1,0,0,0,94,95,3,14,7,0,95,97,5,11,0,
        0,96,98,3,12,6,0,97,96,1,0,0,0,97,98,1,0,0,0,98,101,1,0,0,0,99,101,
        3,10,5,0,100,74,1,0,0,0,100,79,1,0,0,0,100,84,1,0,0,0,100,89,1,0,
        0,0,100,94,1,0,0,0,100,99,1,0,0,0,101,7,1,0,0,0,102,103,5,12,0,0,
        103,104,3,18,9,0,104,106,5,11,0,0,105,107,3,12,6,0,106,105,1,0,0,
        0,106,107,1,0,0,0,107,9,1,0,0,0,108,109,7,0,0,0,109,11,1,0,0,0,110,
        111,5,47,0,0,111,13,1,0,0,0,112,113,5,13,0,0,113,114,5,7,0,0,114,
        115,3,16,8,0,115,116,5,8,0,0,116,123,1,0,0,0,117,118,5,14,0,0,118,
        119,5,7,0,0,119,120,3,16,8,0,120,121,5,8,0,0,121,123,1,0,0,0,122,
        112,1,0,0,0,122,117,1,0,0,0,123,15,1,0,0,0,124,141,3,18,9,0,125,
        137,5,15,0,0,126,138,3,18,9,0,127,134,5,45,0,0,128,129,5,16,0,0,
        129,130,3,18,9,0,130,131,5,17,0,0,131,133,1,0,0,0,132,128,1,0,0,
        0,133,136,1,0,0,0,134,132,1,0,0,0,134,135,1,0,0,0,135,138,1,0,0,
        0,136,134,1,0,0,0,137,126,1,0,0,0,137,127,1,0,0,0,138,140,1,0,0,
        0,139,125,1,0,0,0,140,143,1,0,0,0,141,139,1,0,0,0,141,142,1,0,0,
        0,142,17,1,0,0,0,143,141,1,0,0,0,144,145,6,9,-1,0,145,146,7,1,0,
        0,146,194,5,45,0,0,147,148,5,45,0,0,148,194,7,1,0,0,149,150,7,2,
        0,0,150,194,3,18,9,8,151,152,5,7,0,0,152,153,3,18,9,0,153,154,5,
        8,0,0,154,194,1,0,0,0,155,156,5,7,0,0,156,157,3,32,16,0,157,158,
        5,8,0,0,158,159,3,18,9,6,159,194,1,0,0,0,160,161,5,24,0,0,161,168,
        5,45,0,0,162,163,5,16,0,0,163,164,3,18,9,0,164,165,5,17,0,0,165,
        167,1,0,0,0,166,162,1,0,0,0,167,170,1,0,0,0,168,166,1,0,0,0,168,
        169,1,0,0,0,169,194,1,0,0,0,170,168,1,0,0,0,171,175,5,41,0,0,172,
        174,5,41,0,0,173,172,1,0,0,0,174,177,1,0,0,0,175,173,1,0,0,0,175,
        176,1,0,0,0,176,180,1,0,0,0,177,175,1,0,0,0,178,181,5,45,0,0,179,
        181,3,18,9,0,180,178,1,0,0,0,180,179,1,0,0,0,181,194,1,0,0,0,182,
        194,3,20,10,0,183,194,5,45,0,0,184,189,5,45,0,0,185,186,5,16,0,0,
        186,187,3,18,9,0,187,188,5,17,0,0,188,190,1,0,0,0,189,185,1,0,0,
        0,190,191,1,0,0,0,191,189,1,0,0,0,191,192,1,0,0,0,192,194,1,0,0,
        0,193,144,1,0,0,0,193,147,1,0,0,0,193,149,1,0,0,0,193,151,1,0,0,
        0,193,155,1,0,0,0,193,160,1,0,0,0,193,171,1,0,0,0,193,182,1,0,0,
        0,193,183,1,0,0,0,193,184,1,0,0,0,194,215,1,0,0,0,195,196,10,16,
        0,0,196,197,7,3,0,0,197,214,3,18,9,17,198,199,10,15,0,0,199,200,
        7,4,0,0,200,214,3,18,9,16,201,202,10,14,0,0,202,203,7,5,0,0,203,
        214,3,18,9,15,204,205,10,13,0,0,205,206,7,6,0,0,206,214,3,18,9,14,
        207,208,10,12,0,0,208,209,7,7,0,0,209,214,3,18,9,13,210,211,10,11,
        0,0,211,212,7,8,0,0,212,214,3,18,9,12,213,195,1,0,0,0,213,198,1,
        0,0,0,213,201,1,0,0,0,213,204,1,0,0,0,213,207,1,0,0,0,213,210,1,
        0,0,0,214,217,1,0,0,0,215,213,1,0,0,0,215,216,1,0,0,0,216,19,1,0,
        0,0,217,215,1,0,0,0,218,219,7,9,0,0,219,21,1,0,0,0,220,222,3,34,
        17,0,221,220,1,0,0,0,221,222,1,0,0,0,222,223,1,0,0,0,223,225,3,32,
        16,0,224,226,3,34,17,0,225,224,1,0,0,0,225,226,1,0,0,0,226,227,1,
        0,0,0,227,235,5,45,0,0,228,230,5,16,0,0,229,231,3,18,9,0,230,229,
        1,0,0,0,230,231,1,0,0,0,231,232,1,0,0,0,232,234,5,17,0,0,233,228,
        1,0,0,0,234,237,1,0,0,0,235,233,1,0,0,0,235,236,1,0,0,0,236,23,1,
        0,0,0,237,235,1,0,0,0,238,239,3,22,11,0,239,242,5,37,0,0,240,243,
        3,18,9,0,241,243,3,26,13,0,242,240,1,0,0,0,242,241,1,0,0,0,243,25,
        1,0,0,0,244,246,5,9,0,0,245,247,3,28,14,0,246,245,1,0,0,0,246,247,
        1,0,0,0,247,248,1,0,0,0,248,249,5,10,0,0,249,27,1,0,0,0,250,255,
        3,30,15,0,251,252,5,15,0,0,252,254,3,30,15,0,253,251,1,0,0,0,254,
        257,1,0,0,0,255,253,1,0,0,0,255,256,1,0,0,0,256,29,1,0,0,0,257,255,
        1,0,0,0,258,261,3,18,9,0,259,261,3,26,13,0,260,258,1,0,0,0,260,259,
        1,0,0,0,261,31,1,0,0,0,262,266,7,10,0,0,263,265,5,41,0,0,264,263,
        1,0,0,0,265,268,1,0,0,0,266,264,1,0,0,0,266,267,1,0,0,0,267,33,1,
        0,0,0,268,266,1,0,0,0,269,270,5,40,0,0,270,35,1,0,0,0,271,278,5,
        45,0,0,272,273,5,16,0,0,273,274,3,18,9,0,274,275,5,17,0,0,275,277,
        1,0,0,0,276,272,1,0,0,0,277,280,1,0,0,0,278,276,1,0,0,0,278,279,
        1,0,0,0,279,281,1,0,0,0,280,278,1,0,0,0,281,282,5,37,0,0,282,288,
        3,18,9,0,283,284,5,41,0,0,284,285,5,45,0,0,285,286,5,37,0,0,286,
        288,3,18,9,0,287,271,1,0,0,0,287,283,1,0,0,0,288,37,1,0,0,0,35,39,
        42,45,49,66,70,77,82,87,92,97,100,106,122,134,137,141,168,175,180,
        191,193,213,215,221,225,230,235,242,246,255,260,266,278,287
    ]

class GrammarParser ( Parser ):

    grammarFileName = "Grammar.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'#include'", "'<'", "'stdio.h'", "'>'", 
                     "'int'", "'main'", "'('", "')'", "'{'", "'}'", "';'", 
                     "'return'", "'printf'", "'scanf'", "','", "'['", "']'", 
                     "'/'", "'%'", "'+'", "'-'", "'>>'", "'<<'", "'&'", 
                     "'|'", "'^'", "'>='", "'<='", "'!='", "'=='", "'&&'", 
                     "'||'", "'++'", "'--'", "'!'", "'~'", "'='", "'char'", 
                     "'float'", "'const'", "'*'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "STAR", "INTEGER", "FLOAT", "CHAR", "ID", 
                      "STRING_LITERAL", "SINGLE_LINE_COMMENT", "BLOCK_COMMENT", 
                      "WS" ]

    RULE_start = 0
    RULE_includes = 1
    RULE_mainFunction = 2
    RULE_statement = 3
    RULE_ret = 4
    RULE_standaloneComment = 5
    RULE_inlineComment = 6
    RULE_functionCall = 7
    RULE_argumentList = 8
    RULE_expr = 9
    RULE_literal = 10
    RULE_declaration = 11
    RULE_definition = 12
    RULE_initializer = 13
    RULE_initList = 14
    RULE_initElement = 15
    RULE_type = 16
    RULE_const = 17
    RULE_assignment = 18

    ruleNames =  [ "start", "includes", "mainFunction", "statement", "ret", 
                   "standaloneComment", "inlineComment", "functionCall", 
                   "argumentList", "expr", "literal", "declaration", "definition", 
                   "initializer", "initList", "initElement", "type", "const", 
                   "assignment" ]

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
    T__38=39
    T__39=40
    STAR=41
    INTEGER=42
    FLOAT=43
    CHAR=44
    ID=45
    STRING_LITERAL=46
    SINGLE_LINE_COMMENT=47
    BLOCK_COMMENT=48
    WS=49

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class StartContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def mainFunction(self):
            return self.getTypedRuleContext(GrammarParser.MainFunctionContext,0)


        def EOF(self):
            return self.getToken(GrammarParser.EOF, 0)

        def inlineComment(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.InlineCommentContext)
            else:
                return self.getTypedRuleContext(GrammarParser.InlineCommentContext,i)


        def includes(self):
            return self.getTypedRuleContext(GrammarParser.IncludesContext,0)


        def getRuleIndex(self):
            return GrammarParser.RULE_start

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStart" ):
                listener.enterStart(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStart" ):
                listener.exitStart(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStart" ):
                return visitor.visitStart(self)
            else:
                return visitor.visitChildren(self)




    def start(self):

        localctx = GrammarParser.StartContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_start)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 39
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,0,self._ctx)
            if la_ == 1:
                self.state = 38
                self.inlineComment()


            self.state = 42
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==1:
                self.state = 41
                self.includes()


            self.state = 45
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==47:
                self.state = 44
                self.inlineComment()


            self.state = 47
            self.mainFunction()
            self.state = 49
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==47:
                self.state = 48
                self.inlineComment()


            self.state = 51
            self.match(GrammarParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IncludesContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return GrammarParser.RULE_includes

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIncludes" ):
                listener.enterIncludes(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIncludes" ):
                listener.exitIncludes(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIncludes" ):
                return visitor.visitIncludes(self)
            else:
                return visitor.visitChildren(self)




    def includes(self):

        localctx = GrammarParser.IncludesContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_includes)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 53
            self.match(GrammarParser.T__0)
            self.state = 54
            self.match(GrammarParser.T__1)
            self.state = 55
            self.match(GrammarParser.T__2)
            self.state = 56
            self.match(GrammarParser.T__3)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MainFunctionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.StatementContext)
            else:
                return self.getTypedRuleContext(GrammarParser.StatementContext,i)


        def ret(self):
            return self.getTypedRuleContext(GrammarParser.RetContext,0)


        def getRuleIndex(self):
            return GrammarParser.RULE_mainFunction

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMainFunction" ):
                listener.enterMainFunction(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMainFunction" ):
                listener.exitMainFunction(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMainFunction" ):
                return visitor.visitMainFunction(self)
            else:
                return visitor.visitChildren(self)




    def mainFunction(self):

        localctx = GrammarParser.MainFunctionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_mainFunction)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
            self.match(GrammarParser.T__4)
            self.state = 59
            self.match(GrammarParser.T__5)
            self.state = 60
            self.match(GrammarParser.T__6)
            self.state = 61
            self.match(GrammarParser.T__7)
            self.state = 62
            self.match(GrammarParser.T__8)
            self.state = 66
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 562803944480928) != 0):
                self.state = 63
                self.statement()
                self.state = 68
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 70
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==12:
                self.state = 69
                self.ret()


            self.state = 72
            self.match(GrammarParser.T__9)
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

        def definition(self):
            return self.getTypedRuleContext(GrammarParser.DefinitionContext,0)


        def inlineComment(self):
            return self.getTypedRuleContext(GrammarParser.InlineCommentContext,0)


        def expr(self):
            return self.getTypedRuleContext(GrammarParser.ExprContext,0)


        def declaration(self):
            return self.getTypedRuleContext(GrammarParser.DeclarationContext,0)


        def assignment(self):
            return self.getTypedRuleContext(GrammarParser.AssignmentContext,0)


        def functionCall(self):
            return self.getTypedRuleContext(GrammarParser.FunctionCallContext,0)


        def standaloneComment(self):
            return self.getTypedRuleContext(GrammarParser.StandaloneCommentContext,0)


        def getRuleIndex(self):
            return GrammarParser.RULE_statement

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

        localctx = GrammarParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_statement)
        try:
            self.state = 100
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 74
                self.definition()
                self.state = 75
                self.match(GrammarParser.T__10)
                self.state = 77
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
                if la_ == 1:
                    self.state = 76
                    self.inlineComment()


                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 79
                self.expr(0)
                self.state = 80
                self.match(GrammarParser.T__10)
                self.state = 82
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
                if la_ == 1:
                    self.state = 81
                    self.inlineComment()


                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 84
                self.declaration()
                self.state = 85
                self.match(GrammarParser.T__10)
                self.state = 87
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
                if la_ == 1:
                    self.state = 86
                    self.inlineComment()


                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 89
                self.assignment()
                self.state = 90
                self.match(GrammarParser.T__10)
                self.state = 92
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
                if la_ == 1:
                    self.state = 91
                    self.inlineComment()


                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 94
                self.functionCall()
                self.state = 95
                self.match(GrammarParser.T__10)
                self.state = 97
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                if la_ == 1:
                    self.state = 96
                    self.inlineComment()


                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 99
                self.standaloneComment()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RetContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(GrammarParser.ExprContext,0)


        def inlineComment(self):
            return self.getTypedRuleContext(GrammarParser.InlineCommentContext,0)


        def getRuleIndex(self):
            return GrammarParser.RULE_ret

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRet" ):
                listener.enterRet(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRet" ):
                listener.exitRet(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRet" ):
                return visitor.visitRet(self)
            else:
                return visitor.visitChildren(self)




    def ret(self):

        localctx = GrammarParser.RetContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_ret)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 102
            self.match(GrammarParser.T__11)
            self.state = 103
            self.expr(0)
            self.state = 104
            self.match(GrammarParser.T__10)
            self.state = 106
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==47:
                self.state = 105
                self.inlineComment()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StandaloneCommentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SINGLE_LINE_COMMENT(self):
            return self.getToken(GrammarParser.SINGLE_LINE_COMMENT, 0)

        def BLOCK_COMMENT(self):
            return self.getToken(GrammarParser.BLOCK_COMMENT, 0)

        def getRuleIndex(self):
            return GrammarParser.RULE_standaloneComment

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStandaloneComment" ):
                listener.enterStandaloneComment(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStandaloneComment" ):
                listener.exitStandaloneComment(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStandaloneComment" ):
                return visitor.visitStandaloneComment(self)
            else:
                return visitor.visitChildren(self)




    def standaloneComment(self):

        localctx = GrammarParser.StandaloneCommentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_standaloneComment)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 108
            _la = self._input.LA(1)
            if not(_la==47 or _la==48):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InlineCommentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SINGLE_LINE_COMMENT(self):
            return self.getToken(GrammarParser.SINGLE_LINE_COMMENT, 0)

        def getRuleIndex(self):
            return GrammarParser.RULE_inlineComment

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInlineComment" ):
                listener.enterInlineComment(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInlineComment" ):
                listener.exitInlineComment(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInlineComment" ):
                return visitor.visitInlineComment(self)
            else:
                return visitor.visitChildren(self)




    def inlineComment(self):

        localctx = GrammarParser.InlineCommentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_inlineComment)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 110
            self.match(GrammarParser.SINGLE_LINE_COMMENT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FunctionCallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return GrammarParser.RULE_functionCall

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class PrintfCallContext(FunctionCallContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.FunctionCallContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def argumentList(self):
            return self.getTypedRuleContext(GrammarParser.ArgumentListContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrintfCall" ):
                listener.enterPrintfCall(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrintfCall" ):
                listener.exitPrintfCall(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintfCall" ):
                return visitor.visitPrintfCall(self)
            else:
                return visitor.visitChildren(self)


    class ScanfCallContext(FunctionCallContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.FunctionCallContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def argumentList(self):
            return self.getTypedRuleContext(GrammarParser.ArgumentListContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterScanfCall" ):
                listener.enterScanfCall(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitScanfCall" ):
                listener.exitScanfCall(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitScanfCall" ):
                return visitor.visitScanfCall(self)
            else:
                return visitor.visitChildren(self)



    def functionCall(self):

        localctx = GrammarParser.FunctionCallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_functionCall)
        try:
            self.state = 122
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [13]:
                localctx = GrammarParser.PrintfCallContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 112
                self.match(GrammarParser.T__12)
                self.state = 113
                self.match(GrammarParser.T__6)
                self.state = 114
                self.argumentList()
                self.state = 115
                self.match(GrammarParser.T__7)
                pass
            elif token in [14]:
                localctx = GrammarParser.ScanfCallContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 117
                self.match(GrammarParser.T__13)
                self.state = 118
                self.match(GrammarParser.T__6)
                self.state = 119
                self.argumentList()
                self.state = 120
                self.match(GrammarParser.T__7)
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


    class ArgumentListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(GrammarParser.ID)
            else:
                return self.getToken(GrammarParser.ID, i)

        def getRuleIndex(self):
            return GrammarParser.RULE_argumentList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgumentList" ):
                listener.enterArgumentList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgumentList" ):
                listener.exitArgumentList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgumentList" ):
                return visitor.visitArgumentList(self)
            else:
                return visitor.visitChildren(self)




    def argumentList(self):

        localctx = GrammarParser.ArgumentListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_argumentList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 124
            self.expr(0)
            self.state = 141
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==15:
                self.state = 125
                self.match(GrammarParser.T__14)
                self.state = 137
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,15,self._ctx)
                if la_ == 1:
                    self.state = 126
                    self.expr(0)
                    pass

                elif la_ == 2:
                    self.state = 127
                    self.match(GrammarParser.ID)
                    self.state = 134
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==16:
                        self.state = 128
                        self.match(GrammarParser.T__15)
                        self.state = 129
                        self.expr(0)
                        self.state = 130
                        self.match(GrammarParser.T__16)
                        self.state = 136
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)

                    pass


                self.state = 143
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return GrammarParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class CastContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def type_(self):
            return self.getTypedRuleContext(GrammarParser.TypeContext,0)

        def expr(self):
            return self.getTypedRuleContext(GrammarParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCast" ):
                listener.enterCast(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCast" ):
                listener.exitCast(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCast" ):
                return visitor.visitCast(self)
            else:
                return visitor.visitChildren(self)


    class ShiftContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterShift" ):
                listener.enterShift(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitShift" ):
                listener.exitShift(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitShift" ):
                return visitor.visitShift(self)
            else:
                return visitor.visitChildren(self)


    class MulDivContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)

        def STAR(self):
            return self.getToken(GrammarParser.STAR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMulDiv" ):
                listener.enterMulDiv(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMulDiv" ):
                listener.exitMulDiv(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulDiv" ):
                return visitor.visitMulDiv(self)
            else:
                return visitor.visitChildren(self)


    class AddSubContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAddSub" ):
                listener.enterAddSub(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAddSub" ):
                listener.exitAddSub(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddSub" ):
                return visitor.visitAddSub(self)
            else:
                return visitor.visitChildren(self)


    class ParensContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(GrammarParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParens" ):
                listener.enterParens(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParens" ):
                listener.exitParens(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParens" ):
                return visitor.visitParens(self)
            else:
                return visitor.visitChildren(self)


    class RelationalContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRelational" ):
                listener.enterRelational(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRelational" ):
                listener.exitRelational(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelational" ):
                return visitor.visitRelational(self)
            else:
                return visitor.visitChildren(self)


    class PostfixIncDecContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(GrammarParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPostfixIncDec" ):
                listener.enterPostfixIncDec(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPostfixIncDec" ):
                listener.exitPostfixIncDec(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPostfixIncDec" ):
                return visitor.visitPostfixIncDec(self)
            else:
                return visitor.visitChildren(self)


    class UnaryContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(GrammarParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnary" ):
                listener.enterUnary(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnary" ):
                listener.exitUnary(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnary" ):
                return visitor.visitUnary(self)
            else:
                return visitor.visitChildren(self)


    class DerefenceOfContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STAR(self, i:int=None):
            if i is None:
                return self.getTokens(GrammarParser.STAR)
            else:
                return self.getToken(GrammarParser.STAR, i)
        def ID(self):
            return self.getToken(GrammarParser.ID, 0)
        def expr(self):
            return self.getTypedRuleContext(GrammarParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDerefenceOf" ):
                listener.enterDerefenceOf(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDerefenceOf" ):
                listener.exitDerefenceOf(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDerefenceOf" ):
                return visitor.visitDerefenceOf(self)
            else:
                return visitor.visitChildren(self)


    class ArrayAccessContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(GrammarParser.ID, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArrayAccess" ):
                listener.enterArrayAccess(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArrayAccess" ):
                listener.exitArrayAccess(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayAccess" ):
                return visitor.visitArrayAccess(self)
            else:
                return visitor.visitChildren(self)


    class IdentifierContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(GrammarParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdentifier" ):
                listener.enterIdentifier(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdentifier" ):
                listener.exitIdentifier(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdentifier" ):
                return visitor.visitIdentifier(self)
            else:
                return visitor.visitChildren(self)


    class BitwiseContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBitwise" ):
                listener.enterBitwise(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBitwise" ):
                listener.exitBitwise(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBitwise" ):
                return visitor.visitBitwise(self)
            else:
                return visitor.visitChildren(self)


    class PrefixIncDecContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(GrammarParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrefixIncDec" ):
                listener.enterPrefixIncDec(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrefixIncDec" ):
                listener.exitPrefixIncDec(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrefixIncDec" ):
                return visitor.visitPrefixIncDec(self)
            else:
                return visitor.visitChildren(self)


    class AddressOfContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(GrammarParser.ID, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAddressOf" ):
                listener.enterAddressOf(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAddressOf" ):
                listener.exitAddressOf(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddressOf" ):
                return visitor.visitAddressOf(self)
            else:
                return visitor.visitChildren(self)


    class LiteralSupportContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def literal(self):
            return self.getTypedRuleContext(GrammarParser.LiteralContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLiteralSupport" ):
                listener.enterLiteralSupport(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLiteralSupport" ):
                listener.exitLiteralSupport(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLiteralSupport" ):
                return visitor.visitLiteralSupport(self)
            else:
                return visitor.visitChildren(self)


    class AndOrContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAndOr" ):
                listener.enterAndOr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAndOr" ):
                listener.exitAndOr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndOr" ):
                return visitor.visitAndOr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = GrammarParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 18
        self.enterRecursionRule(localctx, 18, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 193
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,21,self._ctx)
            if la_ == 1:
                localctx = GrammarParser.PrefixIncDecContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 145
                _la = self._input.LA(1)
                if not(_la==33 or _la==34):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 146
                self.match(GrammarParser.ID)
                pass

            elif la_ == 2:
                localctx = GrammarParser.PostfixIncDecContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 147
                self.match(GrammarParser.ID)
                self.state = 148
                _la = self._input.LA(1)
                if not(_la==33 or _la==34):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 3:
                localctx = GrammarParser.UnaryContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 149
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 103082360832) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 150
                self.expr(8)
                pass

            elif la_ == 4:
                localctx = GrammarParser.ParensContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 151
                self.match(GrammarParser.T__6)
                self.state = 152
                self.expr(0)
                self.state = 153
                self.match(GrammarParser.T__7)
                pass

            elif la_ == 5:
                localctx = GrammarParser.CastContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 155
                self.match(GrammarParser.T__6)
                self.state = 156
                self.type_()
                self.state = 157
                self.match(GrammarParser.T__7)
                self.state = 158
                self.expr(6)
                pass

            elif la_ == 6:
                localctx = GrammarParser.AddressOfContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 160
                self.match(GrammarParser.T__23)

                self.state = 161
                self.match(GrammarParser.ID)
                self.state = 168
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,17,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 162
                        self.match(GrammarParser.T__15)
                        self.state = 163
                        self.expr(0)
                        self.state = 164
                        self.match(GrammarParser.T__16) 
                    self.state = 170
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,17,self._ctx)

                pass

            elif la_ == 7:
                localctx = GrammarParser.DerefenceOfContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 171
                self.match(GrammarParser.STAR)
                self.state = 175
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,18,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 172
                        self.match(GrammarParser.STAR) 
                    self.state = 177
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,18,self._ctx)

                self.state = 180
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,19,self._ctx)
                if la_ == 1:
                    self.state = 178
                    self.match(GrammarParser.ID)
                    pass

                elif la_ == 2:
                    self.state = 179
                    self.expr(0)
                    pass


                pass

            elif la_ == 8:
                localctx = GrammarParser.LiteralSupportContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 182
                self.literal()
                pass

            elif la_ == 9:
                localctx = GrammarParser.IdentifierContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 183
                self.match(GrammarParser.ID)
                pass

            elif la_ == 10:
                localctx = GrammarParser.ArrayAccessContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 184
                self.match(GrammarParser.ID)
                self.state = 189 
                self._errHandler.sync(self)
                _alt = 1
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt == 1:
                        self.state = 185
                        self.match(GrammarParser.T__15)
                        self.state = 186
                        self.expr(0)
                        self.state = 187
                        self.match(GrammarParser.T__16)

                    else:
                        raise NoViableAltException(self)
                    self.state = 191 
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,20,self._ctx)

                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 215
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,23,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 213
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,22,self._ctx)
                    if la_ == 1:
                        localctx = GrammarParser.MulDivContext(self, GrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 195
                        if not self.precpred(self._ctx, 16):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 16)")
                        self.state = 196
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 2199024041984) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 197
                        self.expr(17)
                        pass

                    elif la_ == 2:
                        localctx = GrammarParser.AddSubContext(self, GrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 198
                        if not self.precpred(self._ctx, 15):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 15)")
                        self.state = 199
                        _la = self._input.LA(1)
                        if not(_la==20 or _la==21):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 200
                        self.expr(16)
                        pass

                    elif la_ == 3:
                        localctx = GrammarParser.ShiftContext(self, GrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 201
                        if not self.precpred(self._ctx, 14):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 14)")
                        self.state = 202
                        _la = self._input.LA(1)
                        if not(_la==22 or _la==23):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 203
                        self.expr(15)
                        pass

                    elif la_ == 4:
                        localctx = GrammarParser.BitwiseContext(self, GrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 204
                        if not self.precpred(self._ctx, 13):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 13)")
                        self.state = 205
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 117440512) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 206
                        self.expr(14)
                        pass

                    elif la_ == 5:
                        localctx = GrammarParser.RelationalContext(self, GrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 207
                        if not self.precpred(self._ctx, 12):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 12)")
                        self.state = 208
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 2013265940) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 209
                        self.expr(13)
                        pass

                    elif la_ == 6:
                        localctx = GrammarParser.AndOrContext(self, GrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 210
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 211
                        _la = self._input.LA(1)
                        if not(_la==31 or _la==32):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 212
                        self.expr(12)
                        pass

             
                self.state = 217
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,23,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class LiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INTEGER(self):
            return self.getToken(GrammarParser.INTEGER, 0)

        def FLOAT(self):
            return self.getToken(GrammarParser.FLOAT, 0)

        def CHAR(self):
            return self.getToken(GrammarParser.CHAR, 0)

        def STRING_LITERAL(self):
            return self.getToken(GrammarParser.STRING_LITERAL, 0)

        def getRuleIndex(self):
            return GrammarParser.RULE_literal

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLiteral" ):
                listener.enterLiteral(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLiteral" ):
                listener.exitLiteral(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLiteral" ):
                return visitor.visitLiteral(self)
            else:
                return visitor.visitChildren(self)




    def literal(self):

        localctx = GrammarParser.LiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_literal)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 218
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 101155069755392) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclarationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def type_(self):
            return self.getTypedRuleContext(GrammarParser.TypeContext,0)


        def ID(self):
            return self.getToken(GrammarParser.ID, 0)

        def const(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ConstContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ConstContext,i)


        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def getRuleIndex(self):
            return GrammarParser.RULE_declaration

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeclaration" ):
                listener.enterDeclaration(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeclaration" ):
                listener.exitDeclaration(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclaration" ):
                return visitor.visitDeclaration(self)
            else:
                return visitor.visitChildren(self)




    def declaration(self):

        localctx = GrammarParser.DeclarationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_declaration)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 221
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==40:
                self.state = 220
                self.const()


            self.state = 223
            self.type_()
            self.state = 225
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==40:
                self.state = 224
                self.const()


            self.state = 227
            self.match(GrammarParser.ID)
            self.state = 235
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==16:
                self.state = 228
                self.match(GrammarParser.T__15)
                self.state = 230
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 138667334041728) != 0):
                    self.state = 229
                    self.expr(0)


                self.state = 232
                self.match(GrammarParser.T__16)
                self.state = 237
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefinitionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def declaration(self):
            return self.getTypedRuleContext(GrammarParser.DeclarationContext,0)


        def expr(self):
            return self.getTypedRuleContext(GrammarParser.ExprContext,0)


        def initializer(self):
            return self.getTypedRuleContext(GrammarParser.InitializerContext,0)


        def getRuleIndex(self):
            return GrammarParser.RULE_definition

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefinition" ):
                listener.enterDefinition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefinition" ):
                listener.exitDefinition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefinition" ):
                return visitor.visitDefinition(self)
            else:
                return visitor.visitChildren(self)




    def definition(self):

        localctx = GrammarParser.DefinitionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_definition)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 238
            self.declaration()

            self.state = 239
            self.match(GrammarParser.T__36)
            self.state = 242
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7, 20, 21, 24, 33, 34, 35, 36, 41, 42, 43, 44, 45, 46]:
                self.state = 240
                self.expr(0)
                pass
            elif token in [9]:
                self.state = 241
                self.initializer()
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


    class InitializerContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def initList(self):
            return self.getTypedRuleContext(GrammarParser.InitListContext,0)


        def getRuleIndex(self):
            return GrammarParser.RULE_initializer

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInitializer" ):
                listener.enterInitializer(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInitializer" ):
                listener.exitInitializer(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInitializer" ):
                return visitor.visitInitializer(self)
            else:
                return visitor.visitChildren(self)




    def initializer(self):

        localctx = GrammarParser.InitializerContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_initializer)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 244
            self.match(GrammarParser.T__8)
            self.state = 246
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 138667334042240) != 0):
                self.state = 245
                self.initList()


            self.state = 248
            self.match(GrammarParser.T__9)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InitListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def initElement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.InitElementContext)
            else:
                return self.getTypedRuleContext(GrammarParser.InitElementContext,i)


        def getRuleIndex(self):
            return GrammarParser.RULE_initList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInitList" ):
                listener.enterInitList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInitList" ):
                listener.exitInitList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInitList" ):
                return visitor.visitInitList(self)
            else:
                return visitor.visitChildren(self)




    def initList(self):

        localctx = GrammarParser.InitListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_initList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 250
            self.initElement()
            self.state = 255
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==15:
                self.state = 251
                self.match(GrammarParser.T__14)
                self.state = 252
                self.initElement()
                self.state = 257
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InitElementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(GrammarParser.ExprContext,0)


        def initializer(self):
            return self.getTypedRuleContext(GrammarParser.InitializerContext,0)


        def getRuleIndex(self):
            return GrammarParser.RULE_initElement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInitElement" ):
                listener.enterInitElement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInitElement" ):
                listener.exitInitElement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInitElement" ):
                return visitor.visitInitElement(self)
            else:
                return visitor.visitChildren(self)




    def initElement(self):

        localctx = GrammarParser.InitElementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_initElement)
        try:
            self.state = 260
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7, 20, 21, 24, 33, 34, 35, 36, 41, 42, 43, 44, 45, 46]:
                self.enterOuterAlt(localctx, 1)
                self.state = 258
                self.expr(0)
                pass
            elif token in [9]:
                self.enterOuterAlt(localctx, 2)
                self.state = 259
                self.initializer()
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


    class TypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STAR(self, i:int=None):
            if i is None:
                return self.getTokens(GrammarParser.STAR)
            else:
                return self.getToken(GrammarParser.STAR, i)

        def getRuleIndex(self):
            return GrammarParser.RULE_type

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterType" ):
                listener.enterType(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitType" ):
                listener.exitType(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitType" ):
                return visitor.visitType(self)
            else:
                return visitor.visitChildren(self)




    def type_(self):

        localctx = GrammarParser.TypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_type)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 262
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 824633720864) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 266
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==41:
                self.state = 263
                self.match(GrammarParser.STAR)
                self.state = 268
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConstContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return GrammarParser.RULE_const

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConst" ):
                listener.enterConst(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConst" ):
                listener.exitConst(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConst" ):
                return visitor.visitConst(self)
            else:
                return visitor.visitChildren(self)




    def const(self):

        localctx = GrammarParser.ConstContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_const)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 269
            self.match(GrammarParser.T__39)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignmentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return GrammarParser.RULE_assignment

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class DereferenceAssignmentContext(AssignmentContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.AssignmentContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STAR(self):
            return self.getToken(GrammarParser.STAR, 0)
        def ID(self):
            return self.getToken(GrammarParser.ID, 0)
        def expr(self):
            return self.getTypedRuleContext(GrammarParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDereferenceAssignment" ):
                listener.enterDereferenceAssignment(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDereferenceAssignment" ):
                listener.exitDereferenceAssignment(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDereferenceAssignment" ):
                return visitor.visitDereferenceAssignment(self)
            else:
                return visitor.visitChildren(self)


    class SimpleAssignmentContext(AssignmentContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a GrammarParser.AssignmentContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(GrammarParser.ID, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(GrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(GrammarParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSimpleAssignment" ):
                listener.enterSimpleAssignment(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSimpleAssignment" ):
                listener.exitSimpleAssignment(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSimpleAssignment" ):
                return visitor.visitSimpleAssignment(self)
            else:
                return visitor.visitChildren(self)



    def assignment(self):

        localctx = GrammarParser.AssignmentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_assignment)
        self._la = 0 # Token type
        try:
            self.state = 287
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [45]:
                localctx = GrammarParser.SimpleAssignmentContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 271
                self.match(GrammarParser.ID)
                self.state = 278
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==16:
                    self.state = 272
                    self.match(GrammarParser.T__15)
                    self.state = 273
                    self.expr(0)
                    self.state = 274
                    self.match(GrammarParser.T__16)
                    self.state = 280
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 281
                self.match(GrammarParser.T__36)
                self.state = 282
                self.expr(0)
                pass
            elif token in [41]:
                localctx = GrammarParser.DereferenceAssignmentContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 283
                self.match(GrammarParser.STAR)
                self.state = 284
                self.match(GrammarParser.ID)
                self.state = 285
                self.match(GrammarParser.T__36)
                self.state = 286
                self.expr(0)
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



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[9] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 16)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 15)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 14)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 13)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 12)
         

            if predIndex == 5:
                return self.precpred(self._ctx, 11)
         




