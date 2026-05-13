"""
KAY-O Lexer using PLY (Python Lex-Yacc)
Tokenizes KAY-O source code
"""

import ply.lex as lex
import re

class KAYOLexer:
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

    def __init__(self):
        self.lexer = None
        self.build()

    def build(self):
        self.lexer = lex.lex(module=self)

    def input(self, data):
        self.lexer.input(data)

    def token(self):
        return self.lexer.token()

    # Reserved words
    reserved = {
        'let': 'LET',
        'set': 'SET',
        'show': 'SHOW',
        'int': 'INT_TYPE',
        'real': 'REAL_TYPE',
        'char': 'CHAR_TYPE',
        'text': 'TEXT_TYPE',
    }

    # Token rules
    t_ARROW = r'->'
    t_ASSIGN = r'='
    t_PLUS = r'\+'
    t_MINUS = r'-'
    t_TIMES = r'\*'
    t_DIVIDE = r'/'
    t_MODULO = r'%'
    t_POWER = r'\^'
    t_LPAREN = r'\('
    t_RPAREN = r'\)'
    t_LBRACE = r'\{'
    t_RBRACE = r'\}'
    t_COLON = r':'
    t_SEMICOLON = r';'
    t_COMMA = r','

    # Ignored characters (whitespace)
    t_ignore = ' \t\r\n'

    def t_FLOAT_NUMBER(self, t):
        r'\d+\.\d+'
        t.value = float(t.value)
        return t

    def t_INT_NUMBER(self, t):
        r'\d+'
        t.value = int(t.value)
        return t

    def t_CHARACTER(self, t):
        r"'([^'\\]|\\.){1}'"
        t.value = t.value[1:-1]  # Remove quotes
        return t

    def t_STRING(self, t):
        r'"([^"\\]|\\.)*"'
        # Store raw string but remove outer quotes
        t.value = t.value[1:-1]
        return t

    def t_IDENTIFIER(self, t):
        r'[a-zA-Z_][a-zA-Z_0-9]*'
        t.type = self.reserved.get(t.value, 'IDENTIFIER')
        return t

    def t_comment(self, t):
        r'\#.*'
        pass  # Ignore comments

    def t_error(self, t):
        error_msg = f"Illegal character '{t.value[0]}' at position {t.lexpos}"
        print(error_msg)
        t.lexer.skip(1)
        return None

    def t_eof(self, t):
        return None


def create_lexer():
    """Factory function to create a new lexer instance"""
    return KAYOLexer()
