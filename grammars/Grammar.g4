grammar Grammar;

start : mainFunction EOF;

mainFunction : 'int' 'main' '(' ')' '{' statement* '}' ;

statement
    : definition ';'
    | expr ';'
    | declaration ';'
    | assignment ';'
    ;

// EXPRESSION
expr
    : expr STAR STAR expr                               # Power
    | expr ('*' | '/' | '%') expr                  # MulDiv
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
    | '&' ID                                       # AddressOf
    | '*' ID                                     # DerefenceOf
    | literal                                      # LiteralSupport
    | ID                                           # Identifier
    ;

literal
    : INTEGER
    | FLOAT
    | CHAR
    ;


declaration : (const)? type ID ;

definition
    : declaration '=' expr ;

type
    : ('char' | 'int' | 'float') STAR*;

const : 'const';

// ASSIGNMENT
assignment : ID '=' expr # SimpleAssignment
           | '*' ID '=' expr # DereferenceAssignment
           ;

// TOKENS / LEXER RULES
STAR    : '*' ;
INTEGER : [0-9]+;
FLOAT   : [0-9]+ ('.' [0-9]*)?;
CHAR    : '\'' ( ~['\\] | '\\' . ) '\'';
ID      : [a-zA-Z_][a-zA-Z0-9_]*;
WS      : [ \t\r\n]+ -> skip;
