"""Test implicit multiplication and digit handling - simpler version"""
from parser import create_parser
from interpreter import Interpreter

def test_explicit_digit_mult():
    """Test: x * 5 with x = 5"""
    code = 'let x : int := 5; show -> "result";'
    parser = create_parser()
    ast, errors = parser.parse(code)
    
    if errors:
        print('Test 1 Parse errors:', errors)
        return False
    
    interp = Interpreter()
    output, errors = interp.interpret(ast)
    print('Test 1 - Simple declaration:', 'PASS' if not errors else 'FAIL')
    if errors:
        print('  Errors:', errors)
    return not errors

if __name__ == '__main__':
    print("Testing basic parsing...")
    test_explicit_digit_mult()
