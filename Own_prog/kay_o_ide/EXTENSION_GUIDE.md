# KAY-O IDE - Developer Extension Guide

## Adding New Features to KAY-O

This guide explains how to extend the KAY-O language with new features.

## Architecture Overview

```
Source Code
    ↓
Lexer (lexer.py) - Tokenization
    ↓
Parser (parser.py) - AST Generation
    ↓
Interpreter (interpreter.py) - Execution
    ↓
Output
```

## Adding a New Statement: If-Else Example

### Step 1: Update the Lexer (lexer.py)

Add new keywords/tokens:

```python
# In KAYOLexer class, update reserved words:
reserved = {
    'let': 'LET',
    'set': 'SET',
    'show': 'SHOW',
    'if': 'IF',          # Add this
    'else': 'ELSE',      # Add this
    'int': 'INT_TYPE',
    # ... rest of reserved words
}

# Add to tokens tuple:
tokens = (
    # ... existing tokens
    'IF',
    'ELSE',
    # ... rest
)
```

### Step 2: Update the Parser (parser.py)

Add AST node class:

```python
class IfStatement(ASTNode):
    def __init__(self, condition, then_block, else_block=None):
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block
```

Add grammar rules:

```python
class KAYOParser:
    # Add IF and ELSE to tokens
    
    # Add parsing rules:
    def p_statement_if(self, p):
        """statement : IF expression LBRACE statement_list RBRACE
                     | IF expression LBRACE statement_list RBRACE ELSE LBRACE statement_list RBRACE"""
        if len(p) == 6:
            p[0] = IfStatement(p[2], p[4])
        else:
            p[0] = IfStatement(p[2], p[4], p[8])
    
    def p_statement(self, p):  # Update existing rule
        """statement : LET IDENTIFIER COLON datatype SEMICOLON
                     | LET IDENTIFIER COLON datatype ASSIGN expression SEMICOLON
                     | SET IDENTIFIER ASSIGN expression SEMICOLON
                     | SHOW ARROW STRING SEMICOLON
                     | IF expression LBRACE statement_list RBRACE
                     | IF expression LBRACE statement_list RBRACE ELSE LBRACE statement_list RBRACE"""
        # ... existing code ...
```

### Step 3: Update the Interpreter (interpreter.py)

Handle the new node type:

```python
def execute(self, node):
    # ... existing code ...
    
    elif isinstance(node, IfStatement):
        condition_value = self.evaluate(node.condition)
        if condition_value:
            for statement in node.then_block:
                self.execute(statement)
        elif node.else_block:
            for statement in node.else_block:
                self.execute(statement)
```

### Step 4: Add Comparison Operators

In lexer.py, add:

```python
t_LT = r'<'      # Less than
t_GT = r'>'      # Greater than
t_LE = r'<='     # Less than or equal
t_GE = r'>='     # Greater than or equal
t_EQ = r'=='     # Equal
t_NE = r'!='     # Not equal

tokens = (
    # ... existing ...
    'LT',
    'GT',
    'LE',
    'GE',
    'EQ',
    'NE',
    # ... rest
)
```

Update parser.py to handle comparisons:

```python
def p_expression_compare(self, p):
    """expression : expression LT expression
                  | expression GT expression
                  | expression LE expression
                  | expression GE expression
                  | expression EQ expression
                  | expression NE expression"""
    p[0] = BinOp(p[1], p[2], p[3])
```

In interpreter.py, handle comparisons:

```python
def evaluate(self, node):
    # ... existing code ...
    elif isinstance(node, BinOp):
        left = self.evaluate(node.left)
        right = self.evaluate(node.right)
        
        if node.op == '+':
            return left + right
        # ... existing operators ...
        elif node.op == '<':
            return left < right
        elif node.op == '>':
            return left > right
        elif node.op == '<=':
            return left <= right
        elif node.op == '>=':
            return left >= right
        elif node.op == '==':
            return left == right
        elif node.op == '!=':
            return left != right
```

### Step 5: Update Frontend Documentation

In app.py, add examples:

```python
@app.route('/api/examples', methods=['GET'])
def get_examples():
    examples = {
        # ... existing ...
        'if_statement': {
            'name': 'If-Else Statement',
            'code': '''let x:int = 10;
if (x > 5) {
    show -> "x is greater than 5";
} else {
    show -> "x is 5 or less";
}
'''
        },
    }
    return jsonify(examples)
```

### Step 6: Test Your Changes

Create test cases in tests.py:

```python
def test_if_statement(self):
    """Test if statement"""
    code = '''let x:int = 10;
if (x > 5) {
    show -> "greater";
}'''
    output, errors = run_kayo_program(code)
    self.assertEqual(len(errors), 0)
    self.assertIn('greater', output[0])

def test_if_else_statement(self):
    """Test if-else statement"""
    code = '''let x:int = 3;
if (x > 5) {
    show -> "greater";
} else {
    show -> "not greater";
}'''
    output, errors = run_kayo_program(code)
    self.assertEqual(len(errors), 0)
    self.assertIn('not greater', output[0])
```

Run tests:

```bash
python -m unittest tests.py
```

## Adding a New Operator

Example: Adding logical operators (&&, ||, !)

### Lexer Changes:

```python
t_AND = r'&&'
t_OR = r'\|\|'
t_NOT = r'!'

tokens = (
    # ... existing ...
    'AND',
    'OR',
    'NOT',
)
```

### Parser Changes:

```python
def p_expression_logical_or(self, p):
    """expression : expression OR expression"""
    p[0] = BinOp(p[1], '||', p[3])

def p_expression_logical_and(self, p):
    """expression : expression AND expression"""
    p[0] = BinOp(p[1], '&&', p[3])

def p_unary_not(self, p):
    """unary : NOT unary"""
    p[0] = UnaryOp('!', p[2])
```

### Interpreter Changes:

```python
elif node.op == '&&':
    return left and right
elif node.op == '||':
    return left or right

# In UnaryOp handling:
if node.op == '!':
    return not operand
```

## Adding a New Data Type

Example: Adding a `boolean` type

### Lexer Changes:

```python
reserved = {
    # ... existing ...
    'bool': 'BOOL_TYPE',
}

tokens = (
    # ... existing ...
    'BOOL_TYPE',
)
```

### Parser Changes:

```python
def p_datatype(self, p):
    """datatype : INT_TYPE
                | REAL_TYPE
                | CHAR_TYPE
                | TEXT_TYPE
                | BOOL_TYPE"""  # Add this
    p[0] = p[1]
```

### Interpreter Changes:

```python
def execute(self, node):
    elif isinstance(node, Declaration):
        # ... existing code ...
        if node.datatype == 'bool':
            init_value = False
```

## Adding a Built-in Function

Example: Adding `len()` function

### Lexer Changes:

```python
# In reserved words (or as regular identifier)
reserved = {
    # ... existing ...
    'len': 'LEN',
}

tokens = (
    # ... existing ...
    'LEN',
)
```

### Parser Changes:

```python
class FunctionCall(ASTNode):
    def __init__(self, name, args):
        self.name = name
        self.args = args

def p_base_function_call(self, p):
    """base : IDENTIFIER LPAREN expression RPAREN
            | LEN LPAREN expression RPAREN"""
    if p[1] == 'len':
        p[0] = FunctionCall('len', [p[3]])
    else:
        p[0] = FunctionCall(p[1], [p[3]])
```

### Interpreter Changes:

```python
def evaluate(self, node):
    elif isinstance(node, FunctionCall):
        if node.name == 'len':
            arg_value = self.evaluate(node.args[0])
            return len(arg_value)
```

## Common Patterns

### Adding Error Checking

```python
def execute(self, node):
    try:
        # ... execution code ...
    except KeyError:
        self.errors.append(f"Variable not found")
    except ZeroDivisionError:
        self.errors.append(f"Division by zero")
    except Exception as e:
        self.errors.append(f"Runtime error: {str(e)}")
```

### Adding Type Checking

```python
def execute(self, node):
    if isinstance(node, Assignment):
        declared_type = self.variables[node.identifier]['type']
        value = self.evaluate(node.expression)
        
        # Check type compatibility
        if declared_type == 'int' and not isinstance(value, int):
            self.errors.append(f"Type mismatch: expected int, got {type(value).__name__}")
```

## Testing Your Extension

1. **Unit Tests**: Write tests in tests.py
2. **Manual Testing**: Use the IDE to test new features
3. **Error Cases**: Test error handling
4. **Edge Cases**: Test boundary conditions

## Performance Considerations

1. **Parsing**: Keep grammar simple and unambiguous
2. **Interpretation**: Cache variable lookups
3. **Memory**: Avoid storing unnecessary AST nodes
4. **Efficiency**: Use Python built-ins where possible

## Documentation Updates

1. Update README.md with new syntax
2. Add examples to app.py
3. Update ROADMAP.md
4. Add to documentation endpoint

## Deployment

After adding features:

1. Test locally: `python tests.py`
2. Run development server: `python run.py`
3. Test in IDE
4. Deploy to PythonAnywhere
5. Reload web app

## Common Issues & Solutions

### Issue: Parser conflicts
**Solution**: Adjust grammar rules and precedence

### Issue: Lexer not recognizing new tokens
**Solution**: Check token definition order (keywords before identifiers)

### Issue: AST nodes not being executed
**Solution**: Add handler in interpreter.execute()

---

Happy extending! 🚀
