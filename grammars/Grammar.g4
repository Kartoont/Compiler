grammar Grammar;

start : mainFunction EOF;

mainFunction : 'int' 'main' '(' ')' '{' statement* '}' ;

statement
    : varDecl ';'
    | expr ';'
    | definition ';'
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
    | ('++' | '--') ID                           # PrefixIncDec
    | ID ('++' | '--')                           # PostfixIncDec
    | ('+' | '-' | '!' | '~' ) expr                # Unary
    | '(' expr ')'                                 # Parens
    | '(' type ')' expr                            # Cast
    | '&' ID                                       # AddressOf
    | literal                                      # LiteralSupport
    | ID                                           # Identifier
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

definition : (const)? type ID ;

pdefinition : (const)? ptype ID ;

declaration
    : definition '=' expr ;

pdereclaration
    : pdefinition '=' expr ;

type
    : 'char' | 'int' | 'float';

ptype
    : ('char' | 'int' | 'float') pointer+;

const : 'const';
pointer : '*' ;

// ASSIGNMENT
assignment : ID '=' expr ;

// TOKENS / LEXER RULES
INTEGER : [0-9]+;
FLOAT   : [0-9]+ ('.' [0-9]*)?;
CHAR    : '\'' ( ~['\\] | '\\' . ) '\'';
ID      : [a-zA-Z_][a-zA-Z0-9_]*;
WS      : [ \t\r\n]+ -> skip;
