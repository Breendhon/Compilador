// Define o nome da gramática
grammar gramatica;

/*
 * =============================================================================
 * REGRAS SINTÁTICAS (PARSER)
 * =============================================================================
 */

// A regra inicial. Um programa é uma sequência de statements
program: statement* EOF;

// Um statement é uma de várias coisas
statement
    : variableDeclaration
    | assignment
    | compoundAssignment
    | ifStatement
    | forStatement
    | whileStatement
    | printStatement
    | returnStatement
    | functionDeclaration
    | expressionStatement  // Para chamadas de função ou 'read'
    | block                // Permite blocos aninhados
    ;

// Bloco de código
block: LBRACE statement* RBRACE;

// Declaração de variáveis
variableDeclaration
    : (VAR | LET) ID COLON type (ASSIGN expression)?
    ;

// Atribuição simples (incluindo acesso a array)
assignment
    : ID (LBRACKET expression RBRACKET)? ASSIGN expression
    ;

// Atribuição composta (+=, -=, *=, /=)
compoundAssignment
    : ID (PLUSEQ | MINUSEQ | MULTEQ | DIVEQ) expression
    ;

// Estrutura IF/ELSE IF/ELSE
ifStatement
    : IF expression block
      (ELSE IF expression block)*
      (ELSE block)?
    ;

// Estrutura de repetição FOR-IN
forStatement
    : FOR ID IN expression block
    ;

// Estrutura de repetição WHILE
whileStatement
    : WHILE expression block
    ;

// Comando de ESCRITA (PRINT)
printStatement
    : PRINT LPAREN (expression (COMMA expression)*)? RPAREN
    ;

// Permite que uma expressão (como uma chamada de função) seja um statement
expressionStatement
    : expression
    ;

// Return
returnStatement
    : RETURN expression?
    ;

// Declaração de função (simplificada)
functionDeclaration
    : FUNC ID LPAREN parameterList? RPAREN (ARROW type)? block
    ;

parameterList
    : parameter (COMMA parameter)*
    ;

parameter
    : ID COLON type
    ;

// Tipos suportados
type
    : INT                     # intType
    | STRING                  # stringType
    | BOOL                    # boolType
    | DOUBLE                  # doubleType
    | LBRACKET type RBRACKET  # arrayType
    | VOID                    # voidType
    ;

/*
 * Expressões (Expressions) - Ordem de Precedência
 */
expression
    : expression OR expression                     # logicalOrExpr
    | expression AND expression                    # logicalAndExpr
    | expression (EQ | NEQ) expression             # equalityExpr
    | expression (GT | LT | GTE | LTE) expression  # relationalExpr
    | expression DOTDOTDOT expression              # closedRangeExpr
    | expression DOTDOT expression                 # halfOpenRangeExpr
    | expression (ADD | SUB) expression            # additiveExpr
    | expression (MUL | DIV | MOD) expression      # multiplicativeExpr
    | (SUB | NOT) expression                       # unaryExpr
    | ID (INCR | DECR)                             # postfixExpr
    | primary                                      # primaryExpr
    ;

/*
 * Primary expressions (maiores precedências)
 */
primary
    : LPAREN expression RPAREN                     # parenExpr
    | literal                                      # literalExpr
    | ID LPAREN argumentList? RPAREN               # functionCallExpr
    | ID LBRACKET expression RBRACKET              # arrayAccessExpr
    | ID                                           # identifierExpr
    | arrayLiteral                                 # arrayLiteralExpr
    | READ_INT LPAREN RPAREN                       # readIntExpr     // <-- ENTRADA
    | READ_STRING LPAREN RPAREN                    # readStringExpr  // <-- ENTRADA
    ;

// Lista de argumentos para chamadas de função
argumentList
    : expression (COMMA expression)*
    ;

// Literais
literal
    : INT_LITERAL                                  # intLiteral
    | DOUBLE_LITERAL                               # doubleLiteral
    | STRING_LITERAL                               # stringLiteral
    | TRUE                                         # trueLiteral
    | FALSE                                        # falseLiteral
    | NIL                                          # nilLiteral
    ;

// Array literal
arrayLiteral
    : LBRACKET (expression (COMMA expression)*)? RBRACKET
    ;

/*
 * =============================================================================
 * REGRAS LÉXICAS (LEXER)
 * =============================================================================
 */

// --- Palavras-chave de Tipos ---
INT: 'Int';
STRING: 'String';
BOOL: 'Bool';
DOUBLE: 'Double';
VOID: 'Void';

// --- Literais Booleanos e Nil ---
TRUE: 'true';
FALSE: 'false';
NIL: 'nil';

// --- Palavras-chave de Controle ---
VAR: 'var';
LET: 'let';
IF: 'if';
ELSE: 'else';
FOR: 'for';
IN: 'in';
WHILE: 'while';
RETURN: 'return';
FUNC: 'func';

// --- Funções Built-in (Escrita e Entrada) ---
PRINT: 'print';
READ_INT: 'readInt';           // <-- NOVO TOKEN DE ENTRADA
READ_STRING: 'readString';    // <-- NOVO TOKEN DE ENTRADA

// --- Operadores de Atribuição ---
ASSIGN: '=';
PLUSEQ: '+=';
MINUSEQ: '-=';
MULTEQ: '*=';
DIVEQ: '/=';

// --- Delimitadores ---
LPAREN: '(';
RPAREN: ')';
LBRACE: '{';
RBRACE: '}';
LBRACKET: '[';
RBRACKET: ']';
COMMA: ',';
COLON: ':';
ARROW: '->';

// --- Operadores de Range ---
DOTDOTDOT: '...';
DOTDOT: '..<';

// --- Operadores Aritméticos ---
ADD: '+';
SUB: '-';
MUL: '*';
DIV: '/';
MOD: '%';

// --- Operadores de Incremento/Decremento ---
INCR: '++';
DECR: '--';

// --- Operadores Lógicos ---
AND: '&&';
OR: '||';
NOT: '!';

// --- Operadores Relacionais ---
EQ: '==';
NEQ: '!=';
GT: '>';
LT: '<';
GTE: '>=';
LTE: '<=';

// --- Identificadores e Literais ---
ID: [a-zA-Z_] [a-zA-Z_0-9]*;
INT_LITERAL: [0-9]+;
DOUBLE_LITERAL: [0-9]+ '.' [0-9]+;
STRING_LITERAL: '"' ( ~["\\] | '\\' ["\\nrt] )* '"';

// --- Comentários e Espaços (Ignorados) ---
WS: [ \t]+ -> skip;
NEWLINE: [\r\n]+ -> skip; // Ignora quebras de linha
LINE_COMMENT: '//' ~[\r\n]* -> skip;
BLOCK_COMMENT: '/*' .*? '*/' -> skip;