grammar Grammar;

start : inlineComment? includes?  inlineComment? mainFunction inlineComment? EOF ;

includes
    : '#include' '<' 'stdio.h' '>' ;

mainFunction : 'int' 'main' '(' ')' '{' statement* (ret)? '}' ;

statement
    : definition ';' inlineComment?
    | expr ';' inlineComment?
    | declaration ';' inlineComment?
    | assignment ';' inlineComment?
    | functionCall ';' inlineComment?
    | conditionalStatement inlineComment?
    | standaloneComment
    ;


conditionalStatement
    : ifStatement
    ;

ifStatement
    : 'if' '(' condition=expr ')' '{' thenBranch=statementBlock '}'
      elseIfStatement*
      elseStatement?                                    # IfStmt
    ;

elseIfStatement
    : 'else' 'if' '(' condition=expr ')' '{' thenBranch=statementBlock '}'  # ElseIfStmt
    ;

elseStatement
    : 'else' '{' elseBranch=statementBlock '}'           # ElseStmt
    ;

statementBlock
    : statement*
    ;






ret : 'return' expr ';' inlineComment?;

standaloneComment : SINGLE_LINE_COMMENT | BLOCK_COMMENT;

inlineComment : SINGLE_LINE_COMMENT;

functionCall
    : 'printf' '(' argumentList ')'               # PrintfCall
    | 'scanf' '(' argumentList ')'                # ScanfCall
    ;
argumentList
    : expr (',' (expr | ID ('[' expr ']')* ) )*
    ;

// EXPRESSION
expr
//    : expr STAR STAR expr                          # Power // NOT IN LLVM
    : expr ('*' | '/' | '%') expr                  # MulDiv
    | expr ('+' | '-') expr                        # AddSub
    | expr ('>>' | '<<') expr                      # Shift
    | expr ('&' | '|' | '^') expr                  # Bitwise
    | expr ('>' | '<' | '>=' | '<=' | '!=' | '==') expr  # Relational
    | expr ('&&' | '||') expr                      # AndOr
    | ('++' | '--') ID                           # PrefixIncDec
    | ID ('++' | '--')                           # PostfixIncDec
    | ('+' | '-' | '!' | '~' ) expr                # Unary
    | '(' expr ')'                                 # Parens
    | '(' type ')' expr                            # Cast
    | '&' (ID ('[' expr ']')*)                     # AddressOf
    | STAR(STAR)* (ID | expr)                               # DerefenceOf
    | literal                                      # LiteralSupport
    | ID                                           # Identifier
    | ID ('[' expr ']')+                           # ArrayAccess
    ;

literal
    : INTEGER
    | FLOAT
    | CHAR
    | STRING_LITERAL
    ;


declaration : (const)? type (const)? ID ('[' expr? ']')* ;

definition : declaration ('=' (expr | initializer)) ;

initializer
    : '{' initList? '}'
    ;

initList
    : initElement (',' initElement)*
    ;

initElement
    : expr
    | initializer
    ;
type
    : ('char' | 'int' | 'float') STAR*;

const : 'const';

// ASSIGNMENT
assignment
    : ID ( '[' expr ']' )* '=' expr           # SimpleAssignment
    | '*' ID '=' expr                         # DereferenceAssignment
    ;

// TOKENS / LEXER RULES
STAR    : '*' ;
INTEGER : [0-9]+;
FLOAT   : [0-9]+ ('.' [0-9]*)?;
CHAR    : '\'' ( ~['\\] | '\\' . ) '\'';
ID      : [a-zA-Z_][a-zA-Z0-9_]*;

STRING_LITERAL

    : '"' ( ~["\\] | '\\' . )* '"'

    ;

// Comment support
SINGLE_LINE_COMMENT : '//' ~[\r\n]* ;
BLOCK_COMMENT : '/*' .*? '*/' ;



WS      : [ \t\r\n]+ -> skip;