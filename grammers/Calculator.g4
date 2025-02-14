grammar Calculator;

start : expr (';' expr)* EOF;

// Parser Rules
expr   : expr ('*'|'/') expr  # MulDiv
       | expr ('+'|'-') expr  # AddSub
       | '(' expr ')'         # Parens
       | ('+'|'-') expr       # Unary
       | expr '**' expr       # Power
       | NUMBER               # Number
       ;

// Lexer Rules
NUMBER  : [0-9]+;
WS      : [ \t\r\n]+ -> skip ;

