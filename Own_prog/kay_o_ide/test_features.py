"""Test implicit multiplication and digit handling"""
from parser import create_parser
from interpreter import Interpreter

def test_explicit_digit_mult():
    """Test: x * 5 with x = 5"""
    code = 'let x : int := 5; set x = x * 3; show -> "x * 3 = {{x}}";'
    parser = create_parser()
    ast, errors = parser.parse(code)
    
    if errors:
        print('Test 1 Parse errors:', errors)
        return False
    
    interp = Interpreter()
    output, errors = interp.interpret(ast)
    print('Test 1 (x * 3):', output[0] if output else 'No output')
    if errors:
        print('  Errors:', errors)
        return False
    return True

def test_implicit_mult():
    """Test: 3x with x = 5 should equal 15"""
    code = 'let x : int := 5; show -> "3x = {{3x}}";'
    parser = create_parser()
    ast, errors = parser.parse(code)
    
    if errors:
        print('Test 2 Parse errors:', errors)
        return False
    
    interp = Interpreter()
    output, errors = interp.interpret(ast)
    print('Test 2 (3x):', output[0] if output else 'No output')
    if errors:
        print('  Errors:', errors)
        return False
    return True

def test_implicit_mult_reverse():
    """Test: x3 with x = 5 should equal 15"""
    code = 'let x : int := 5; show -> "x3 = {{x3}}";'
    parser = create_parser()
    ast, errors = parser.parse(code)
    
    if errors:
        print('Test 3 Parse errors:', errors)
        return False
    
    interp = Interpreter()
    output, errors = interp.interpret(ast)
    print('Test 3 (x3):', output[0] if output else 'No output')
    if errors:
        print('  Errors:', errors)
        return False
    return True

if __name__ == '__main__':
    print("Testing digit handling and implicit multiplication...")
    print()
    test_explicit_digit_mult()
    print()
    test_implicit_mult()
    print()
    test_implicit_mult_reverse()
