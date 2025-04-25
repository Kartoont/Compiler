grammar Grammar;

start
    : inlineComment* includeGuard* includes* inlineComment* define* inlineComment? enumDeclaration? mainFunction? inlineComment? EOF
    ;

includes
    : INCLUDE '<' 'stdio.h' '>'
    | INCLUDE SOME_FILE_PATH
    ;

includeGuard
    : IFNDEF ID inlineComment* DEFINE ID inlineComment* (includes | define)* inlineComment* ENDIF
    ;

define
    : DEFINE ID (const | expr)
    ;

mainFunction
    : 'int' 'main' '(' ')' '{' statement* (ret)* '}'
    ;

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
    | enumDeclaration inlineComment?
    | switch inlineComment?
    | break ';' inlineComment?
    | continue ';' inlineComment?
    ;

returnType
    : 'int'
    | 'void'
    | 'char'
    | 'float'
    ;

functionDeclaration
    : returnType ID '(' functionArgumentList? ')' ';'
    ;

functionDefinition
    : returnType ID '(' functionArgumentList? ')' block
    ;

functionArgumentList
    : (type ID ('[' expr ']')* (',' type ID ('[' expr ']')*)*)?
    ;

// Conditional statements ////////////////////////////////////
conditionalStatement
    : ifStatement
    ;

ifStatement
    : IF '(' condition ')' thenBranch=block
      elseIfStatement*
      elseStatement?                                    # IfStmt
    ;

elseIfStatement
    : ELSEIF '(' condition ')' thenBranch=block  # ElseIfStmt
    ;

elseStatement
    : ELSE elseBranch=block           # ElseStmt
    ;

block
    : '{' statement* (break ';' | continue ';' )? '}'
    ;

ret : RETURN expr ';' inlineComment?;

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
    : WHILE '(' expr ')' block # WhileLoop
    | FOR '(' forInit? ';' condition? ';' update? ')' block # ForLoop // expr is needs to be a condition
    | DO block WHILE '(' expr ')' ';' # DoWhileLoop
    ;

forInit : (definition | assignment) (',' assignment )* ;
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
    | STAR(STAR)* (ID | expr)                      # DereferenceOf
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
    : ('char' | 'int' | 'float' | 'enum' ID) STAR*;

const : 'const';

// ASSIGNMENT
assignment
    : ID ('[' expr ']')* '=' expr                       # SimpleAssignment
    | '*' ID '=' expr                                   # DereferenceAssignment
    | ID ('[' expr ']')* ('+=' | '-=' | '*=' | '/=') expr  # CompoundAssignment
    ;

// ENUM SUPPORT
enumDeclaration
    : 'enum' ID '{' enumList '}' ';' ;

enumList
    : enumValue (',' enumValue)* ;

enumValue
    : ID ('=' INTEGER)? ;


// Switch case support
switch
    : SWITCH '(' expr ')' '{' switchCase* '}' ;

switchCase
    : CASE constExpr ':' statement* (break ';') ? #CaseLabel
    | DEFAULT ':' statement* (break ';') ? #DefaultLabel
    ;

constExpr
    : literal
    | ID
    | constExpr ('*' | '/' | '%') constExpr
    | constExpr ('+' | '-') constExpr
    | constExpr ('>>' | '<<') constExpr
    | constExpr ('&' | '|' | '^') constExpr
    | ('~') constExpr
    | '(' constExpr ')'
    ;
break : BREAK;
continue : CONTINUE;

// Global Declarations
globalDeclarations
    : definition ';' inlineComment?
    | expr ';' inlineComment?
    | declaration ';' inlineComment?
    | assignment ';' inlineComment?
    | functionCall ';' inlineComment?
    | enumDeclaration inlineComment?
    ;

// TOKENS / LEXER RULES
// Keywords
IF      : 'if' ;
ELSE    : 'else' ;
ELSEIF  : 'else if' ;
WHILE   : 'while' ;
FOR     : 'for' ;
DO      : 'do' ;
BREAK   : 'break' ;
CONTINUE: 'continue' ;
SWITCH  : 'switch' ;
CASE    : 'case' ;
DEFAULT : 'default' ;
RETURN  : 'return' ;
DEFINE  : '#define' ;
INCLUDE : '#include' ;
IFNDEF  : '#ifndef' ;
ENDIF   : '#endif' ;

STAR    : '*' ;
INTEGER : [0-9]+;
FLOAT   : [0-9]+ ('.' [0-9]*)?;
CHAR    : '\'' ( ~['\\] | '\\' . ) '\'';
ID      : [a-zA-Z_][a-zA-Z0-9_]*;

STRING_LITERAL
    : '"' ( ~["\\] | '\\' . )* '"'
    ;


SOME_FILE_PATH
    : WS '"' (~["\\] | '\\' .)* '"'
    ;

// Comment support
SINGLE_LINE_COMMENT : '//' ~[\r\n]* ;
BLOCK_COMMENT : '/*' .*? '*/' ;

WS      : [ \t\r\n]+ -> skip;
