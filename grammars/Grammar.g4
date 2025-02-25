grammar Grammar;

start : expr (';')+ (expr (';')+)* EOF;

// Parser Rules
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
       ;

// Lexer Rules
NUMBER  : [0-9]+;
WS      : [ \t\r\n]+ -> skip ;