grammar Grammar;

start
    : standaloneComment* includeGuardStart* includes* standaloneComment*
      globalDeclarations*
      standaloneComment *
      mainFunction?
      standaloneComment *
      globalDeclarations*
      standaloneComment?
      includeGuardEnd*
      EOF
    ;


includes
    : INCLUDE ( STDIO_PATH | STRING_LITERAL )
    ;


includeGuardStart
    : IFNDEF guardName=ID standaloneComment* DEFINE ID standaloneComment*
    ;

includeGuardEnd
    : ENDIF standaloneComment*
    ;
    
standaloneComment : SINGLE_LINE_COMMENT | BLOCK_COMMENT;


define
    : DEFINE ID (const | expr | literal | type)
    ;

// TypeDef would come here
typedefDeclaration
    : TYPEDEF (const)? type newTypeName=ID ';'
    | TYPEDEF 'struct' '{' structMemberList '}' newTypeName=ID ';'
    ;


mainFunction
    : 'int' 'main' '(' ')' '{' statement* (ret)* '}'
    ;

statement
    : definition ';' standaloneComment?
    | expr ';' standaloneComment?
    | declaration ';' standaloneComment?
    | typedefDeclaration ';' standaloneComment?
    | assignment ';' standaloneComment?
    | functionCall ';' standaloneComment?
    | customFunctionCall ';' standaloneComment?
    | conditionalStatement standaloneComment?
    | standaloneComment
    | block
    | loop
    | ret  standaloneComment?
    | enumDeclaration standaloneComment?
    | unionDeclaration standaloneComment?
    | switch standaloneComment?
    | break ';' standaloneComment?
    | continue ';' standaloneComment?
    ;

returnType
    : 'int'
    | 'void'
    | 'char'
    | 'float'
    ;

functionDeclaration
    : (const)? returnType ID '(' functionArgumentList ')' ';'
    ;

functionDefinition
    : (const)? returnType ID '(' functionArgumentList ')' block ';'?
    ;

functionArgumentList
    : ((const)? type ID ('[' expr ']')* (',' (const)? type ID ('[' expr ']')*)*)?
    ;

customFunctionCall
    : ID '(' argumentList* ')'               # CustomFunction
    ;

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

block: '{' standaloneComment* (statement standaloneComment*)* '}';


ret : RETURN expr ';' standaloneComment?;


functionCall
    : 'printf' '(' argumentList ')'               # PrintfCall
    | 'scanf' '(' argumentList ')'                # ScanfCall
    ;

argumentList
    : (expr|assignment) (',' ((expr|assignment) | ID ('[' (expr|assignment) ']')* ) )*
    ;

loop
    : WHILE '(' expr ')' block # WhileLoop
    | FOR '(' forInit? ';' condition? ';' update? ')' block # ForLoop
    | DO block WHILE '(' expr ')' ';' # DoWhileLoop
    ;

forInit : (definition | assignment) (',' assignment )* ;
condition : expr ;
update : (expr | assignment) (',' (expr | assignment) )* ;

expr
    : ('+' | '-' | '!' | '~' ) expr                # Unary
    | '(' expr ')'                                 # Parens
    | expr ('*' | '/' | '%') expr                  # MulDiv
    | expr ('+' | '-') expr                        # AddSub
    | expr ('>>' | '<<') expr                      # Shift
    | expr ('&' | '|' | '^') expr                  # Bitwise
    | expr ('>' | '<' | '>=' | '<=' | '!=' | '==') expr  # Relational
    | expr ('&&' | '||') expr                      # AndOr
    | ('++' | '--') ID                             # PrefixIncDec
    | ID ('++' | '--')                             # PostfixIncDec
    | '(' type ')' expr                            # Cast
    | '&' (ID ('[' expr ']')*)                     # AddressOf
    | STAR(STAR)* (ID | expr)                      # DereferenceOf
    | literal                                      # LiteralSupport
    | ID                                           # Identifier
    | ID ('[' expr ']')+                           # ArrayAccess
    | expr '.' ID ( '[' expr ']' )*                # StructAndUnionFieldAccess
    | expr '->' ID ( '[' expr ']' )*               # StructAndUnionPointerAccess
    | functionCall                                 #FunctionCall1
    | customFunctionCall                           #CustomFunctionCall1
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
    : 'void' STAR*
    | 'char' STAR*
    | 'int' STAR*
    | 'float' STAR*
    | 'struct' ID STAR *
    | 'enum' ID STAR *
    | ID
    | 'union' ID STAR *
    ;

const : 'const';

assignment
    : ID ( '[' expr ']' )* '=' expr           # SimpleAssignment
    | '*' ID '=' expr                         # DereferenceAssignment
    | ID ('[' expr ']')* ('+=' | '-=' | '*=' | '/=') expr  # CompoundAssignment
    | ID '.' ID ('[' expr ']')* '=' expr                      # StructAndUnionFieldAssignment
    | ID '->' ID ('[' expr ']')* '=' expr                      # StructAndUnionPointerAssignment
    ;

enumDeclaration
    : 'enum' ID '{' enumList '}' ';' ;

enumList
    : enumValue (',' enumValue)* ;

enumValue
    : ID ('=' INTEGER)? ;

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
    : definition ';' standaloneComment*
    | expr ';' standaloneComment*
    | declaration ';' standaloneComment*
    | assignment ';' standaloneComment*
    | functionCall ';' standaloneComment*
    | enumDeclaration standaloneComment*
    | unionDeclaration standaloneComment*
    | functionDeclaration standaloneComment*
    | functionDefinition standaloneComment*
    | structDeclaration standaloneComment*
    | typedefDeclaration standaloneComment*
    | define standaloneComment*
    ;

// Struct Declaration
structDeclaration
    : 'struct' ID '{' structMemberList '}' ';'
    ;

structMemberList
    : (structMember (standaloneComment)? ) +
    ;

structMember
    : (const)? structMemberType ID ('[' expr? ']')* ';'
    ;

structMemberType
    : type
    | 'struct' ID
    | 'enum' ID
    | 'union' ID
    ;

unionDeclaration
    : 'union' ID '{' unionMemberList '}' ';'
    ;

unionMemberList
    : (unionMember (standaloneComment)? )+
    ;

unionMember
    : (const)? unionMemberType ID ('[' expr? ']')* ';'
    ;

unionMemberType
    : type
    | 'struct' ID
    | 'enum' ID
    | 'union' ID
    ;

// TOKENS / LEXER RULES

TYPEDEF : 'typedef' ;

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
FLOAT   : [0-9]+ ('.' [0-9]*)? ;
CHAR    : '\'' ( ~['\\] | '\\' . ) '\'' ;
ID      : [a-zA-Z_][a-zA-Z0-9_]* ;

STRING_LITERAL
    : '"' ( ~["\\] | '\\' . )* '"'
    ;


STDIO_PATH
    : '<' ('stdio.h') '>'
    ;

SINGLE_LINE_COMMENT : '//' ~[\r\n]* ;
BLOCK_COMMENT : '/*' .*? '*/' ;

WS      : [ \t\r\n]+ -> skip;

