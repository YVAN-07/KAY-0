"""
KAY-O IDE - Unit Tests
Test lexer, parser, and interpreter functionality
"""

import unittest
from lexer import create_lexer
from parser import create_parser
from interpreter import run_kayo_program

class TestLexer(unittest.TestCase):
    """Test lexer tokenization"""
    
    def setUp(self):
        self.lexer = create_lexer()
    
    def test_keywords(self):
        """Test keyword tokenization"""
        self.lexer.input("let set show int real char text")
        tokens = [tok for tok in iter(self.lexer.token, None)]
        types = [tok.type for tok in tokens]
        
        self.assertIn('LET', types)
        self.assertIn('SET', types)
        self.assertIn('SHOW', types)
    
    def test_operators(self):
        """Test operator tokenization"""
        self.lexer.input("+ - * / % ^ ->")
        tokens = [tok for tok in iter(self.lexer.token, None)]
        types = [tok.type for tok in tokens]
        
        self.assertIn('PLUS', types)
        self.assertIn('MINUS', types)
        self.assertIn('TIMES', types)
        self.assertIn('POWER', types)
        self.assertIn('ARROW', types)
    
    def test_numbers(self):
        """Test number tokenization"""
        self.lexer.input("42 3.14")
        tokens = [tok for tok in iter(self.lexer.token, None)]
        
        self.assertEqual(len(tokens), 2)
        self.assertEqual(tokens[0].value, 42)
        self.assertEqual(tokens[1].value, 3.14)
    
    def test_strings(self):
        """Test string tokenization"""
        self.lexer.input('"hello world"')
        tokens = [tok for tok in iter(self.lexer.token, None)]
        
        self.assertEqual(len(tokens), 1)
        self.assertEqual(tokens[0].value, 'hello world')

class TestParser(unittest.TestCase):
    """Test parser and AST generation"""
    
    def setUp(self):
        self.parser = create_parser()
    
    def test_simple_declaration(self):
        """Test parsing variable declaration"""
        code = "let x:int;"
        ast, errors = self.parser.parse(code)
        
        self.assertIsNone(errors if not errors else None)
        self.assertIsNotNone(ast)
    
    def test_declaration_with_init(self):
        """Test parsing declaration with initialization"""
        code = "let x:int = 42;"
        ast, errors = self.parser.parse(code)
        
        self.assertIsNotNone(ast)
    
    def test_assignment(self):
        """Test parsing assignment"""
        code = "set x = 10;"
        ast, errors = self.parser.parse(code)
        
        self.assertIsNotNone(ast)
    
    def test_print_statement(self):
        """Test parsing print statement"""
        code = 'show -> "hello";'
        ast, errors = self.parser.parse(code)
        
        self.assertIsNotNone(ast)

class TestInterpreter(unittest.TestCase):
    """Test interpreter execution"""
    
    def test_variable_declaration(self):
        """Test variable declaration"""
        code = "let x:int = 5;"
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
    
    def test_simple_output(self):
        """Test simple output"""
        code = 'show -> "Hello World";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertEqual(output[0], 'Hello World')
    
    def test_interpolation(self):
        """Test string interpolation"""
        code = 'let x:int = 42;\nshow -> "Value: {{x}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('42', output[0])
    
    def test_arithmetic(self):
        """Test arithmetic operations"""
        code = 'show -> "{{2 + 3}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('5', output[0])
    
    def test_multiplication(self):
        """Test multiplication"""
        code = 'show -> "{{3 * 4}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('12', output[0])
    
    def test_division(self):
        """Test division"""
        code = 'show -> "{{20 / 4}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('5', output[0])
    
    def test_modulo(self):
        """Test modulo operation"""
        code = 'show -> "{{10 % 3}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('1', output[0])
    
    def test_exponentiation(self):
        """Test exponentiation"""
        code = 'show -> "{{2 ^ 3}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('8', output[0])
    
    def test_complex_expression(self):
        """Test complex expression"""
        code = 'let a:int = 2;\nlet b:int = 3;\nshow -> "{{a + b * 2}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('8', output[0])  # 2 + 3*2 = 8
    
    def test_unary_minus(self):
        """Test unary minus"""
        code = 'let x:int = 5;\nshow -> "{{-x}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('-5', output[0])
    
    def test_real_numbers(self):
        """Test real number operations"""
        code = 'show -> "{{3.14 + 2.86}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
    
    def test_character_type(self):
        """Test character type"""
        code = "let ch:char = 'A';\nshow -> \"{{ch}}\";"
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('A', output[0])
    
    def test_text_type(self):
        """Test text type"""
        code = 'let msg:text = "KAY-O";\nshow -> "{{msg}}";'
        output, errors = run_kayo_program(code)
        
        self.assertEqual(len(errors), 0)
        self.assertIn('KAY-O', output[0])

class TestErrorHandling(unittest.TestCase):
    """Test error handling"""
    
    def test_undefined_variable(self):
        """Test error on undefined variable"""
        code = 'show -> "{{undefined_var}}";'
        output, errors = run_kayo_program(code)
        
        self.assertGreater(len(errors), 0)
    
    def test_syntax_error(self):
        """Test syntax error handling"""
        code = 'let x int;'  # Missing colon
        output, errors = run_kayo_program(code)
        
        self.assertGreater(len(errors), 0)

if __name__ == '__main__':
    unittest.main()
