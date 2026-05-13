"""
KAY-O Interpreter
Executes the AST produced by the parser
"""

import re
from parser import *

class Interpreter:
    def __init__(self):
        self.variables = {}  # Symbol table
        self.output = []
        self.errors = []

    def interpret(self, ast):
        """Execute the AST"""
        self.output = []
        self.errors = []
        try:
            if ast is None:
                self.errors.append("Failed to parse the program")
                return self.output, self.errors
            self.execute(ast)
        except Exception as e:
            self.errors.append(f"Runtime error: {str(e)}")
        return self.output, self.errors

    def execute(self, node):
        """Execute a node in the AST"""
        if isinstance(node, Program):
            for statement in node.statements:
                self.execute(statement)
        
        elif isinstance(node, Declaration):
            if node.identifier in self.variables:
                self.errors.append(f"Variable '{node.identifier}' already declared")
                return
            
            init_value = None
            if node.init_value:
                init_value = self.evaluate(node.init_value)
            else:
                # Default values
                if node.datatype == 'int':
                    init_value = 0
                elif node.datatype == 'real':
                    init_value = 0.0
                elif node.datatype == 'char':
                    init_value = ''
                elif node.datatype == 'text':
                    init_value = ''
            
            self.variables[node.identifier] = {
                'type': node.datatype,
                'value': init_value
            }
        
        elif isinstance(node, Assignment):
            if node.identifier not in self.variables:
                self.errors.append(f"Variable '{node.identifier}' not declared")
                return
            
            value = self.evaluate(node.expression)
            self.variables[node.identifier]['value'] = value
        
        elif isinstance(node, Print):
            output = self.process_string(node.string_expr)
            self.output.append(output)

    def evaluate(self, node):
        """Evaluate an expression node"""
        if isinstance(node, Number):
            return node.value
        
        elif isinstance(node, Identifier):
            if node.name not in self.variables:
                raise Exception(f"Variable '{node.name}' not declared")
            return self.variables[node.name]['value']
        
        elif isinstance(node, Character):
            return node.value
        
        elif isinstance(node, String):
            return node.value
        
        elif isinstance(node, BinOp):
            left = self.evaluate(node.left)
            right = self.evaluate(node.right)
            
            if node.op == '+':
                return left + right
            elif node.op == '-':
                return left - right
            elif node.op == '*':
                return left * right
            elif node.op == '/':
                if right == 0:
                    raise Exception("Division by zero")
                # Integer division if both are int
                if isinstance(left, int) and isinstance(right, int):
                    return left // right
                return left / right
            elif node.op == '%':
                if right == 0:
                    raise Exception("Modulo by zero")
                return left % right
            elif node.op == '^':
                return left ** right
        
        elif isinstance(node, UnaryOp):
            operand = self.evaluate(node.operand)
            if node.op == '-':
                return -operand
            elif node.op == '+':
                return +operand
        
        elif isinstance(node, FunctionCall):
            # Evaluate function call
            # For now, support basic functions
            args = [self.evaluate(arg) for arg in node.arguments]
            return self.call_function(node.name, args)
        
        raise Exception(f"Unknown expression type: {type(node)}")

    def call_function(self, func_name, args):
        """Execute a built-in function"""
        # Built-in functions
        if func_name == "abs" and len(args) == 1:
            return abs(args[0])
        elif func_name == "sqrt" and len(args) == 1:
            import math
            return math.sqrt(args[0])
        elif func_name == "pow" and len(args) == 2:
            return args[0] ** args[1]
        elif func_name == "max" and len(args) >= 1:
            return max(args)
        elif func_name == "min" and len(args) >= 1:
            return min(args)
        elif func_name == "len" and len(args) == 1:
            return len(str(args[0]))
        else:
            raise Exception(f"Unknown function: {func_name}/{len(args)}")

    def process_string(self, string_value):
        """Process string with interpolation {{expr}}"""
        output = string_value
        
        # Find all {{...}} patterns
        pattern = r'\{\{(.*?)\}\}'
        matches = re.finditer(pattern, output)
        
        # Process each match in reverse to maintain positions
        matches_list = list(matches)
        for match in reversed(matches_list):
            expr_str = match.group(1)
            try:
                # Parse and evaluate the expression
                parser = create_parser()
                ast, errors = parser.parse(f"show -> \"{expr_str}\";")
                
                # For now, try to evaluate directly
                expr_node = self.parse_simple_expr(expr_str)
                result = self.evaluate(expr_node)
                
                # Replace the {{expr}} with the result
                output = output[:match.start()] + str(result) + output[match.end():]
            except Exception as e:
                self.errors.append(f"Error in interpolation: {expr_str} - {str(e)}")
                output = output[:match.start()] + f"<ERROR: {str(e)}>" + output[match.end():]
        
        return output

    def parse_simple_expr(self, expr_str):
        """Parse a simple expression string into AST nodes"""
        # This is a simplified expression parser
        expr_str = expr_str.strip()
        
        # Check for function call pattern: identifier(...)
        import re
        func_match = re.match(r'^([a-zA-Z_]\w*)\s*\((.*)\)$', expr_str)
        if func_match:
            func_name = func_match.group(1)
            args_str = func_match.group(2).strip()
            
            if not args_str:
                # No arguments
                return FunctionCall(func_name, [])
            
            # Parse arguments (comma-separated)
            args = []
            depth = 0
            current_arg = ""
            for char in args_str:
                if char == '(' or char == '{' or char == '[':
                    depth += 1
                    current_arg += char
                elif char == ')' or char == '}' or char == ']':
                    depth -= 1
                    current_arg += char
                elif char == ',' and depth == 0:
                    if current_arg.strip():
                        args.append(self.parse_simple_expr(current_arg.strip()))
                    current_arg = ""
                else:
                    current_arg += char
            
            if current_arg.strip():
                args.append(self.parse_simple_expr(current_arg.strip()))
            
            return FunctionCall(func_name, args)
        
        # Try to parse as identifier
        if expr_str.isidentifier():
            return Identifier(expr_str)
        
        # Try to parse as number
        try:
            if '.' in expr_str:
                return Number(float(expr_str))
            else:
                return Number(int(expr_str))
        except:
            pass
        
        # Handle implicit multiplication: 3x, 3.5x, x3, x3.5, etc.
        # Pattern: digit(s) followed by identifier, or identifier followed by digit(s)
        import re
        
        # Pattern for number followed by identifier (e.g., 3x, 3.5x)
        match = re.match(r'^(\d+\.?\d*)\s*([a-zA-Z_]\w*)$', expr_str)
        if match:
            num_str, id_str = match.groups()
            num = float(num_str) if '.' in num_str else int(num_str)
            return BinOp(Number(num), '*', Identifier(id_str))
        
        # Pattern for identifier followed by number (e.g., x3, x3.5)
        match = re.match(r'^([a-zA-Z_]\w*)\s*(\d+\.?\d*)$', expr_str)
        if match:
            id_str, num_str = match.groups()
            num = float(num_str) if '.' in num_str else int(num_str)
            return BinOp(Identifier(id_str), '*', Number(num))
        
        # For complex expressions, use a simple recursive descent
        return self.parse_expr(expr_str)

    def parse_expr(self, expr_str):
        """Simple recursive descent parser for expressions"""
        expr_str = expr_str.strip()
        
        # Look for + and - (lowest precedence)
        level = 0
        for i in range(len(expr_str) - 1, -1, -1):
            if expr_str[i] == ')':
                level += 1
            elif expr_str[i] == '(':
                level -= 1
            elif level == 0 and expr_str[i] in ['+', '-']:
                left = self.parse_expr(expr_str[:i])
                right = self.parse_expr(expr_str[i+1:])
                return BinOp(left, expr_str[i], right)
        
        # Look for * / % (higher precedence)
        level = 0
        for i in range(len(expr_str) - 1, -1, -1):
            if expr_str[i] == ')':
                level += 1
            elif expr_str[i] == '(':
                level -= 1
            elif level == 0 and expr_str[i] in ['*', '/', '%']:
                left = self.parse_expr(expr_str[:i])
                right = self.parse_expr(expr_str[i+1:])
                return BinOp(left, expr_str[i], right)
        
        # Look for ^ (highest precedence, right-associative)
        level = 0
        for i in range(len(expr_str)):
            if expr_str[i] == '(':
                level += 1
            elif expr_str[i] == ')':
                level -= 1
            elif level == 0 and expr_str[i] == '^':
                left = self.parse_expr(expr_str[:i])
                right = self.parse_expr(expr_str[i+1:])
                return BinOp(left, expr_str[i], right)
        
        # Remove parentheses
        if expr_str.startswith('(') and expr_str.endswith(')'):
            return self.parse_expr(expr_str[1:-1])
        
        # Check for function call: identifier(...)
        import re
        func_match = re.match(r'^([a-zA-Z_]\w*)\s*\((.*)\)$', expr_str)
        if func_match:
            func_name = func_match.group(1)
            args_str = func_match.group(2).strip()
            
            if not args_str:
                # No arguments
                return FunctionCall(func_name, [])
            
            # Parse arguments (comma-separated)
            args = []
            depth = 0
            current_arg = ""
            for char in args_str:
                if char == '(' or char == '{' or char == '[':
                    depth += 1
                    current_arg += char
                elif char == ')' or char == '}' or char == ']':
                    depth -= 1
                    current_arg += char
                elif char == ',' and depth == 0:
                    if current_arg.strip():
                        args.append(self.parse_expr(current_arg.strip()))
                    current_arg = ""
                else:
                    current_arg += char
            
            if current_arg.strip():
                args.append(self.parse_expr(current_arg.strip()))
            
            return FunctionCall(func_name, args)
        
        # Parse terminal
        if expr_str.isidentifier():
            return Identifier(expr_str)
        
        try:
            if '.' in expr_str:
                return Number(float(expr_str))
            else:
                return Number(int(expr_str))
        except:
            raise Exception(f"Cannot parse expression: {expr_str}")


def run_kayo_program(code):
    """Main function to run KAY-O code"""
    parser = create_parser()
    ast, parse_errors = parser.parse(code)
    
    if parse_errors:
        return [], parse_errors
    
    interpreter = Interpreter()
    output, runtime_errors = interpreter.interpret(ast)
    
    return output, runtime_errors
