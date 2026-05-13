from parser import create_parser
from interpreter import Interpreter

# Test the exact feature requested
code = 'show -> "a * b = {{abs(-5)}}";'
p = create_parser()
ast, _ = p.parse(code)
i = Interpreter()
out, errs = i.interpret(ast)
print("Test result:", out[0] if out else "No output")
print("Errors:", errs if errs else "None")
