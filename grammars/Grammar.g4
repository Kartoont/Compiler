grammar Grammar;

start : mainFunction EOF;

mainFunction : 'int' 'main' '(' ')' '{' statement* '}' ;

statement
    : varDecl ';'
    | expr ';'
    | assignment ';'
    ;

// EXPRESSION
expr
    : expr '**' expr                               # Power
    | expr ('*' | '/' | '%') expr                  # MulDiv
    | expr ('+' | '-') expr                        # AddSub
    | expr ('>>' | '<<') expr                      # Shift
    | expr ('&' | '|' | '^') expr                  # Bitwise
    | expr ('>' | '<' | '>=' | '<=' | '!=' | '==') expr  # Relational
    | expr ('&&' | '||') expr                      # AndOr
    | ('++' | '--') expr                           # PrefixIncDec
    | expr ('++' | '--')                           # PostfixIncDec
    | ('+' | '-' | '!' | '~' ) expr                # Unary
    | '(' expr ')'                                 # Parens
    | '(' type ')' expr                            # Cast
    | '&' ID                                       # AddressOf
    | literal                                      # LiteralSupport
    | ID                                           # Variable
    ;

literal
    : INTEGER
    | FLOAT
    | CHAR
    ;

// VARIABLE DECLARATION
varDecl
    : declaration
    | pdereclaration
    ;

declaration
    : (const)? type ID ('=' expr)? ;

pdereclaration
    : (const)? ptype ID ('=' expr)? ;

type
    : 'char' | 'int' | 'float';

ptype
    : ('char' | 'int' | 'float') pointer+;

const : 'const';
pointer : '*' ;

// ASSIGNMENT
assignment : ID '=' expr ;

// TOKENS
INTEGER : [0-9]+;
FLOAT   : [0-9]+ ('.' [0-9]*)?;
CHAR    : '\'' ( ~['\\] | '\\' . ) '\'';
ID      : [a-zA-Z_][a-zA-Z0-9_]*;
WS      : [ \t\r\n]+ -> skip;
