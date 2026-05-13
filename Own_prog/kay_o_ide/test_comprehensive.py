"""Comprehensive test demonstrating function calls in string interpolation"""
from parser import create_parser
from interpreter import Interpreter

def run_test(name, code, expected_keywords=None):
    """Run a test and display results"""
    print(f"\n{'='*60}")
    print(f"Test: {name}")
    print(f"{'='*60}")
    print(f"Code:\n{code}")
    print(f"{'-'*60}")
    
    parser = create_parser()
    ast, parse_errors = parser.parse(code)
    
    if parse_errors:
        print("PARSE ERROR:")
        for err in parse_errors:
            print(f"  - {err}")
        return False
    
    interpreter = Interpreter()
    output, runtime_errors = interpreter.interpret(ast)
    
    if output:
        print("Output:")
        for line in output:
            print(f"  {line}")
    
    if runtime_errors:
        print("RUNTIME ERROR:")
        for err in runtime_errors:
            print(f"  - {err}")
        return False
    
    return True

# Test 1: Basic function calls
run_test(
    "Basic Function Calls",
    '''
show -> "Absolute value of -5: {{abs(-5)}}";
show -> "Square root of 16: {{sqrt(16)}}";
show -> "2 to the power of 3: {{pow(2, 3)}}";
'''
)

# Test 2: Multiple arguments
run_test(
    "Functions with Multiple Arguments",
    '''
show -> "Maximum: {{max(10, 25, 15)}}";
show -> "Minimum: {{min(10, 25, 15)}}";
'''
)

# Test 3: With variables
run_test(
    "Function Calls with Variables",
    '''
let x:int = 5;
let y:int = 3;
show -> "x = {{x}}, y = {{y}}";
show -> "x * y = {{x * y}}";
show -> "pow(x, y) = {{pow(x, y)}}";
show -> "abs(x - y) = {{abs(x - y)}}";
'''
)

# Test 4: Nested function calls
run_test(
    "Nested Function Calls",
    '''
show -> "sqrt(abs(-16)) = {{sqrt(abs(-16))}}";
show -> "max(abs(-5), abs(-10)) = {{max(abs(-5), abs(-10))}}";
'''
)

# Test 5: Complex expressions with functions
run_test(
    "Complex Expressions with Functions",
    '''
let a:int = 5;
let b:int = 3;
show -> "Result: {{abs(a - b) * pow(2, 2)}}";
show -> "Another: {{max(10, min(20, 15))}}";
'''
)

# Test 6: USER'S EXACT EXAMPLE PATTERN
run_test(
    "User's Example Pattern: show -> \"a * b = {{a(b)}}\"",
    '''
let a:int = 5;
let b:int = 3;
show -> "a * b = {{a * b}}";
show -> "abs(-10) = {{abs(-10)}}";
show -> "max(a, b) = {{max(a, b)}}";
show -> "pow(a, b) = {{pow(a, b)}}";
'''
)

# Test 7: String operations
run_test(
    "String Length Function",
    '''
show -> "Length of 'hello': {{len(hello)}}";
show -> "Length of string representation: {{len(42)}}";
'''
)

print(f"\n{'='*60}")
print("All tests completed!")
print(f"{'='*60}")
