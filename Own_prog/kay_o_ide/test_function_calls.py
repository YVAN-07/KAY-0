"""Test function calls in string interpolation"""
from parser import create_parser
from interpreter import Interpreter

def test_function_call_in_interpolation():
    """Test: show -> "a * b = {{a(b)}}"; with function calls"""
    # For now, test with variables and a function like abs()
    code = '''
let a:int = 5;
let b:int = 3;
show -> "abs(-5) = {{abs(-5)}}";
show -> "max(3, 7) = {{max(3, 7)}}";
show -> "pow(2, 3) = {{pow(2, 3)}}";
'''
    parser = create_parser()
    ast, errors = parser.parse(code)
    
    if errors:
        print('Parse errors:', errors)
        return False
    
    interp = Interpreter()
    output, errors = interp.interpret(ast)
    
    print('Test 1 - Function calls in interpolation:')
    for i, line in enumerate(output):
        print(f'  Output {i+1}: {line}')
    
    if errors:
        print('  Errors:', errors)
        return False
    
    return True

def test_simple_func_call():
    """Test: show -> "{{abs(-10)}}";"""
    code = 'show -> "{{abs(-10)}}";'
    parser = create_parser()
    ast, errors = parser.parse(code)
    
    if errors:
        print('Parse errors:', errors)
        return False
    
    interp = Interpreter()
    output, errors = interp.interpret(ast)
    
    print('\nTest 2 - Simple abs(-10):')
    if output:
        print(f'  Output: {output[0]}')
    else:
        print('  No output')
    
    if errors:
        print('  Errors:', errors)
        return False
    
    return True

def test_nested_function_call():
    """Test: nested function calls like sqrt(abs(-16))"""
    code = 'show -> "sqrt(abs(-16)) = {{sqrt(abs(-16))}}";'
    parser = create_parser()
    ast, errors = parser.parse(code)
    
    if errors:
        print('Parse errors:', errors)
        return False
    
    interp = Interpreter()
    output, errors = interp.interpret(ast)
    
    print('\nTest 3 - Nested function call sqrt(abs(-16)):')
    if output:
        print(f'  Output: {output[0]}')
    else:
        print('  No output')
    
    if errors:
        print('  Errors:', errors)
        return False
    
    return True

if __name__ == '__main__':
    print("Testing function calls in string interpolation...\n")
    test_simple_func_call()
    test_function_call_in_interpolation()
    test_nested_function_call()
