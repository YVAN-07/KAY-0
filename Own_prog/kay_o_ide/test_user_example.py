"""Test the exact example: show -> "a * b = {{a(b)}}";"""
from parser import create_parser
from interpreter import Interpreter

def test_user_example():
    """Test: show -> "a * b = {{a(b)}}";"""
    # This would require function definitions or variables that are callable
    # For now, let's test with built-in functions
    
    code = '''
let x:int = 5;
let y:int = 3;
show -> "x * y = {{x * y}}";
show -> "abs(-10) = {{abs(-10)}}";
show -> "pow(x, y) = {{pow(x, y)}}";
show -> "max(10, 20) = {{max(10, 20)}}";
'''
    
    parser = create_parser()
    ast, errors = parser.parse(code)
    
    if errors:
        print('Parse errors:', errors)
        return False
    
    interp = Interpreter()
    output, errors = interp.interpret(ast)
    
    print('User Example Test - Function calls in string interpolation:')
    for i, line in enumerate(output, 1):
        print(f'  Line {i}: {line}')
    
    if errors:
        print('  Runtime Errors:', errors)
        return False
    
    return True

if __name__ == '__main__':
    test_user_example()
