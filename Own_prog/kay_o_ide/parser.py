"""
KAY-O Parser using PLY (Python Lex-Yacc)
Parses KAY-O source code and builds an AST
"""

import ply.yacc as yacc
from lexer import create_lexer

class ASTNode:
    """Base class for AST nodes"""
    pass

class Program(ASTNode):
    def __init__(self, statements):
        self.statements = statements

class Declaration(ASTNode):
    def __init__(self, identifier, datatype, init_value=None):
        self.identifier = identifier
        self.datatype = datatype
        self.init_value = init_value

class Assignment(ASTNode):
    def __init__(self, identifier, expression):
        self.identifier = identifier
        self.expression = expression

class Print(ASTNode):
    def __init__(self, string_expr):
        self.string_expr = string_expr

class BinOp(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class UnaryOp(ASTNode):
    def __init__(self, op, operand):
        self.op = op
        self.operand = operand

class Number(ASTNode):
    def __init__(self, value):
        self.value = value

class Identifier(ASTNode):
    def __init__(self, name):
        self.name = name

class Character(ASTNode):
    def __init__(self, value):
        self.value = value

class String(ASTNode):
    def __init__(self, value):
        self.value = value

class StringInterpolation(ASTNode):
    def __init__(self, parts):
        self.parts = parts  # List of strings and expressions

class FunctionCall(ASTNode):
    def __init__(self, name, arguments):
        self.name = name
        self.arguments = arguments  # List of argument expressions

class KAYOParser:
    tokens = (
        'IDENTIFIER',
        'INT_NUMBER',
        'FLOAT_NUMBER',
        'CHARACTER',
        'STRING',
        'LET',
        'SET',
        'SHOW',
        'ARROW',
        'INT_TYPE',
        'REAL_TYPE',
        'CHAR_TYPE',
        'TEXT_TYPE',
        'PLUS',
        'MINUS',
        'TIMES',
        'DIVIDE',
        'MODULO',
        'POWER',
        'ASSIGN',
        'LPAREN',
        'RPAREN',
        'LBRACE',
        'RBRACE',
        'COLON',
        'SEMICOLON',
        'COMMA',
    )

    precedence = (
        ('left', 'PLUS', 'MINUS'),
        ('left', 'TIMES', 'DIVIDE', 'MODULO'),
        ('right', 'POWER'),
        ('right', 'UMINUS', 'UPLUS'),
    )

    def __init__(self):
        self.lexer = create_lexer()
        self.parser = yacc.yacc(module=self, start='program', write_tables=False)
        self.errors = []

    def parse(self, text):
        try:
            self.errors = []
            result = self.parser.parse(text, lexer=self.lexer.lexer, debug=False)
            return result, self.errors
        except Exception as e:
            self.errors.append(str(e))
            return None, self.errors

    def p_program(self, p):
        """program : statement_list"""
        p[0] = Program(p[1])

    def p_statement_list_single(self, p):
        """statement_list : statement"""
        p[0] = [p[1]]

    def p_statement_list_multiple(self, p):
        """statement_list : statement_list statement"""
        p[1].append(p[2])
        p[0] = p[1]

    def p_statement_declaration(self, p):
        """statement : LET IDENTIFIER COLON datatype SEMICOLON
                     | LET IDENTIFIER COLON datatype ASSIGN expression SEMICOLON"""
        if len(p) == 6:
            p[0] = Declaration(p[2], p[4], None)
        else:
            p[0] = Declaration(p[2], p[4], p[6])

    def p_statement_assignment(self, p):
        """statement : SET IDENTIFIER ASSIGN expression SEMICOLON"""
        p[0] = Assignment(p[2], p[4])

    def p_statement_print(self, p):
        """statement : SHOW ARROW STRING SEMICOLON"""
        p[0] = Print(p[3])

    def p_datatype(self, p):
        """datatype : INT_TYPE
                    | REAL_TYPE
                    | CHAR_TYPE
                    | TEXT_TYPE"""
        p[0] = p[1]

    def p_expression_binop_add(self, p):
        """expression : expression PLUS term"""
        p[0] = BinOp(p[1], '+', p[3])

    def p_expression_binop_sub(self, p):
        """expression : expression MINUS term"""
        p[0] = BinOp(p[1], '-', p[3])

    def p_expression_term(self, p):
        """expression : term"""
        p[0] = p[1]

    def p_term_mult(self, p):
        """term : term TIMES factor"""
        p[0] = BinOp(p[1], '*', p[3])

    def p_term_div(self, p):
        """term : term DIVIDE factor"""
        p[0] = BinOp(p[1], '/', p[3])

    def p_term_mod(self, p):
        """term : term MODULO factor"""
        p[0] = BinOp(p[1], '%', p[3])

    def p_term_factor(self, p):
        """term : factor"""
        p[0] = p[1]

    def p_factor_power(self, p):
        """factor : unary POWER factor"""
        p[0] = BinOp(p[1], '^', p[3])

    def p_factor_unary(self, p):
        """factor : unary"""
        p[0] = p[1]

    def p_unary_minus(self, p):
        """unary : MINUS unary %prec UMINUS"""
        p[0] = UnaryOp('-', p[2])

    def p_unary_plus(self, p):
        """unary : PLUS unary %prec UPLUS"""
        p[0] = UnaryOp('+', p[2])

    def p_unary_base(self, p):
        """unary : base"""
        p[0] = p[1]

    def p_base_number_int(self, p):
        """base : INT_NUMBER"""
        p[0] = Number(p[1])

    def p_base_number_float(self, p):
        """base : FLOAT_NUMBER"""
        p[0] = Number(p[1])

    def p_base_identifier(self, p):
        """base : IDENTIFIER"""
        p[0] = Identifier(p[1])

    def p_base_character(self, p):
        """base : CHARACTER"""
        p[0] = Character(p[1])

    def p_base_string(self, p):
        """base : STRING"""
        p[0] = String(p[1])

    def p_base_expr(self, p):
        """base : LPAREN expression RPAREN"""
        p[0] = p[2]

    def p_error(self, p):
        if p:
            error_msg = f"Syntax error at '{p.value}' (line {p.lineno}, column {p.lexpos})"
            self.errors.append(error_msg)
        else:
            self.errors.append("Syntax error at EOF")

def create_parser():
    """Factory function to create a new parser instance"""
    return KAYOParser()
