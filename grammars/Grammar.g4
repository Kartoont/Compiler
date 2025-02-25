grammar Grammar;

start : mainFunction EOF;

// Parser Rules
mainFunction : 'int' 'main' '(' ')' '{' (varDecl | expr ';')* '}';

expr   : expr ('*'|'/') expr                     # MulDiv
       | expr ('+'|'-') expr                     # AddSub
       | '(' expr ')'                            # Parens
       | ('+'|'-') expr                          # Unary
       | expr '**' expr                          # Power
       | expr ('>'|'<'|'>='|'<='|'!='|'==') expr # Relational
       | expr ('&&'|'||') expr                   # AndOr
       | '!' expr                                # Not
       | expr '%' expr                           # Mod
       | expr ('>>'|'<<') expr                   # Shift
       | expr ('&'|'|'|'^') expr                 # Bitwise
       | '~' expr                                # BitwiseNot
       | NUMBER                                  # Number
       | ID                                      # Variable
       ;

declaration : (const)? type ID ('=' expr)? ';' ;

const : 'const';

type : 'char' | 'int' | 'float' ;

varDecl : declaration+ ;

// Lexer Rules
NUMBER  : [0-9]+;
ID      : [a-zA-Z_][a-zA-Z0-9_]*;
WS      : [ \t\r\n]+ -> skip ;
