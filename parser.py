import ply.yacc as yacc
from lexer import tokens

# Define operator precedence
precedence = (
    ('left', 'PLUS', 'MINUS'),
    ('left', 'MULT', 'DIV'),
    ('left', 'LT')
)

# -------------------------
# Grammar Rules
# -------------------------

def p_program(p):
    '''program : statement_list'''
    pass

def p_statement_list(p):
    '''statement_list : statement_list statement
                      | statement
                      | empty'''
    pass

def p_statement(p):
    '''statement : var_decl
                 | array_decl
                 | if_stmt
                 | for_loop
                 | func_decl
                 | expr SEMICOLON'''
    pass

# -------------------------
# Function Declaration
# -------------------------
def p_func_decl(p):
    '''func_decl : FUNCTION IDENTIFIER LPAREN RPAREN block'''
    print("Valid: Function declaration")

# -------------------------
# Variable Declaration
# -------------------------
def p_var_decl(p):
    '''var_decl : LET IDENTIFIER EQUALS expr SEMICOLON
                | CONST IDENTIFIER EQUALS expr SEMICOLON
                | VAR IDENTIFIER EQUALS expr SEMICOLON'''
    print("Valid: Variable declaration")

# -------------------------
# Array Declaration
# -------------------------
def p_array_decl(p):
    '''array_decl : IDENTIFIER EQUALS LSQUARE array_elements RSQUARE SEMICOLON'''
    print("Valid: Array declaration")

def p_array_elements(p):
    '''array_elements : expr
                      | array_elements COMMA expr
                      | empty'''
    pass

# -------------------------
# If / If-Else Statement
# -------------------------
def p_if_stmt(p):
    '''if_stmt : IF LPAREN expr RPAREN block
               | IF LPAREN expr RPAREN block ELSE block'''
    print("Valid: If or If-Else statement")

# -------------------------
# For Loop
# -------------------------
def p_for_loop(p):
    '''for_loop : FOR LPAREN for_init expr SEMICOLON for_update RPAREN block'''
    print("Valid: For loop")

def p_for_init(p):
    '''for_init : LET IDENTIFIER EQUALS expr SEMICOLON
                | VAR IDENTIFIER EQUALS expr SEMICOLON
                | CONST IDENTIFIER EQUALS expr SEMICOLON'''
    pass

def p_for_update(p):
    '''for_update : IDENTIFIER EQUALS expr'''
    pass

# -------------------------
# Blocks and Expressions
# -------------------------
def p_block(p):
    '''block : LBRACE statement_list RBRACE'''
    pass

def p_expr(p):
    '''expr : NUMBER
            | IDENTIFIER
            | IDENTIFIER EQUALS expr
            | expr PLUS expr
            | expr MINUS expr
            | expr MULT expr
            | expr DIV expr
            | expr LT expr
            | LPAREN expr RPAREN'''
    pass


def p_empty(p):
    'empty :'
    pass

# -------------------------
# Error Handling
# -------------------------
def p_error(p):
    if p:
        print(f"Syntax error near '{p.value}'")
    else:
        print("Syntax error at EOF")

parser = yacc.yacc()
