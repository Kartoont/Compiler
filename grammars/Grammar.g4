grammar Grammar;

start : inlineComment? includes?  inlineComment? enumDeclaration? mainFunction inlineComment? EOF ;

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
    | block
    | loop
    | enumDeclaration ';' inlineComment?
    ;

conditionalStatement
    : ifStatement
    ;

ifStatement
    : 'if' '(' condition ')' thenBranch=block
      elseIfStatement*
      elseStatement?                                    # IfStmt
    ;

elseIfStatement
    : 'else' 'if' '(' condition ')' thenBranch=block  # ElseIfStmt
    ;

elseStatement
    : 'else' elseBranch=block           # ElseStmt
    ;

block
    : '{' statement* '}'
    ;

ret : 'return' expr ';' inlineComment?;

standaloneComment : SINGLE_LINE_COMMENT | BLOCK_COMMENT;

inlineComment : SINGLE_LINE_COMMENT;

functionCall
    : 'printf' '(' argumentList ')'               # PrintfCall
    | 'scanf' '(' argumentList ')'                # ScanfCall
    ;
argumentList
    : (expr|assignment) (',' ((expr|assignment) | ID ('[' (expr|assignment) ']')* ) )*
    ;

// Loops
loop
    : 'while' '(' expr ')' block # WhileLoop
    | 'for' '(' forInit? ';' condition? ';' update? ')' block # ForLoop // expr is needs to be a condition
    | 'do' block 'while' '(' expr ')' ';' # DoWhileLoop
    ;

forInit : definition (',' assignment )* ;
condition : expr ;
update : (expr | assignment) (',' (expr | assignment) )* ;

// EXPRESSION
expr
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
    | STAR(STAR)* (ID | expr)                      # DerefenceOf
    | literal                                      # LiteralSupport
    | ID                                           # Identifier
    | ID ('[' expr ']')+                           # ArrayAccess
    | assignment                                   # AssignmentExpr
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

// ENUM SUPPORT
enumDeclaration
    : 'enum' ID '{' enumList '}' ';' ;

enumList
    : enumValue (',' enumValue)* ;

enumValue
    : ID ('=' INTEGER)? ;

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
