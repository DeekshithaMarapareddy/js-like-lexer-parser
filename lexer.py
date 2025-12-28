import ply.lex as lex

# -------------------------
# List of token names
# -------------------------
tokens = (
    'FUNCTION', 'LET', 'CONST', 'VAR', 'IF', 'ELSE', 'FOR',
    'IDENTIFIER', 'NUMBER',
    'EQUALS', 'PLUS', 'MINUS', 'MULT', 'DIV', 'LT',
    'LPAREN', 'RPAREN', 'LBRACE', 'RBRACE',
    'SEMICOLON', 'LSQUARE', 'RSQUARE', 'COMMA'
)

# -------------------------
# Reserved words
# -------------------------
reserved = {
    'function': 'FUNCTION',
    'let': 'LET',
    'const': 'CONST',
    'var': 'VAR',
    'if': 'IF',
    'else': 'ELSE',
    'for': 'FOR'
}

# -------------------------
# Regular expressions
# -------------------------
t_EQUALS = r'='
t_PLUS = r'\+'
t_MINUS = r'-'
t_MULT = r'\*'
t_DIV = r'/'
t_LT = r'<'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACE = r'\{'
t_RBRACE = r'\}'
t_LSQUARE = r'\['
t_RSQUARE = r'\]'
t_SEMICOLON = r';'
t_COMMA = r','

t_ignore = ' \t\r'

# Track line numbers
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_IDENTIFIER(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    t.type = reserved.get(t.value, 'IDENTIFIER')
    return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()
