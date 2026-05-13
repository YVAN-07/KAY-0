"""
KAY-O IDE - Flask Backend
Main application server for the KAY-O language IDE
"""

from flask import Flask, render_template, request, jsonify
import os
import sys
from interpreter import run_kayo_program
from parser import create_parser
from bytecode import MIPSCompiler

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

# Enable debug in development
app.config['DEBUG'] = True

@app.route('/')
def index():
    """Serve the main IDE page"""
    return render_template('index.html')

@app.route('/api/execute', methods=['POST'])
def execute():
    """Execute KAY-O code"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        
        if not code.strip():
            return jsonify({
                'success': False,
                'output': [],
                'errors': ['No code to execute']
            })
        
        output, errors = run_kayo_program(code)
        
        return jsonify({
            'success': len(errors) == 0,
            'output': output,
            'errors': errors
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'output': [],
            'errors': [f'Server error: {str(e)}']
        })

@app.route('/api/compile', methods=['POST'])
def compile_code():
    """Compile KAY-O code to MIPS machine code"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        
        if not code.strip():
            return jsonify({
                'success': False,
                'dataSection': [],
                'codeSection': [],
                'errors': ['No code to compile']
            })
        
        # Parse the code
        parser = create_parser()
        ast, parse_errors = parser.parse(code)
        
        if parse_errors:
            return jsonify({
                'success': False,
                'dataSection': [],
                'codeSection': [],
                'errors': parse_errors
            })
        
        # Compile to MIPS bytecode
        compiler = MIPSCompiler()
        instructions, data_section, compile_errors = compiler.compile(ast)
        
        if compile_errors:
            return jsonify({
                'success': False,
                'dataSection': [],
                'codeSection': [],
                'errors': compile_errors
            })
        
        # Convert data section
        data_output = []
        for line, label, directive, value in data_section:
            data_output.append({
                'line': line,
                'label': label,
                'directive': directive,
                'value': value
            })
        
        # Convert instructions to dictionaries
        code_output = [instr.to_dict() for instr in instructions]
        
        return jsonify({
            'success': True,
            'dataSection': data_output,
            'codeSection': code_output,
            'errors': []
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'dataSection': [],
            'codeSection': [],
            'errors': [f'Server error: {str(e)}']
        })

@app.route('/api/examples', methods=['GET'])
def get_examples():
    """Get example programs"""
    examples = {
        'hello_world': {
            'name': 'Hello World',
            'code': 'show -> "Hello, World!";\n'
        },
        'variables': {
            'name': 'Variables & Interpolation',
            'code': '''let x:int = 10;
let y:int = 20;
show -> "x = {{x}}, y = {{y}}";\nshow -> "Sum: {{x + y}}";\n'''
        },
        'arithmetic': {
            'name': 'Arithmetic Operations',
            'code': '''let a:real = 15.5;
let b:real = 3.2;
show -> "a + b = {{a + b}}";\nshow -> "a - b = {{a - b}}";\nshow -> "a * b = {{a * b}}";\nshow -> "a / b = {{a / b}}";\n'''
        },
        'power': {
            'name': 'Exponentiation',
            'code': '''let base:int = 2;
let exp:int = 10;
show -> "{{base}} ^ {{exp}} = {{base ^ exp}}";\n'''
        },
        'loop_simulation': {
            'name': 'Counting (Simulation)',
            'code': '''let count:int = 5;
show -> "Counting: {{count}}";\nset count = 4;\nshow -> "{{count}}";\nset count = 3;\nshow -> "{{count}}";\nset count = 2;\nshow -> "{{count}}";\nset count = 1;\nshow -> "{{count}}";\nset count = 0;\nshow -> "{{count}}";\nshow -> "Blastoff!";\n'''
        },
        'character_work': {
            'name': 'Characters & Text',
            'code': """let ch:char = 'A';
let text:text = "KAY-O";
show -> "Character: {{ch}}, Text: {{text}}";\n"""
        }
    }
    return jsonify(examples)

@app.route('/api/documentation', methods=['GET'])
def get_documentation():
    """Get language documentation"""
    docs = {
        'syntax': {
            'title': 'KAY-O Syntax',
            'sections': [
                {
                    'title': 'Variable Declaration',
                    'description': 'Declare variables using "let" keyword',
                    'examples': [
                        'let x:int;',
                        'let pi:real = 3.14;',
                        'let initial:text = "Hello";'
                    ]
                },
                {
                    'title': 'Variable Assignment',
                    'description': 'Assign values using "set" keyword',
                    'examples': [
                        'set x = 42;',
                        'set name = "Alice";',
                        'set value = x + 10;'
                    ]
                },
                {
                    'title': 'Output with Interpolation',
                    'description': 'Print output using "show ->" with string interpolation',
                    'examples': [
                        'show -> "Hello World";',
                        'show -> "Value: {{x}}";',
                        'show -> "Sum: {{a + b}}";'
                    ]
                }
            ]
        },
        'data_types': {
            'title': 'Data Types',
            'types': [
                {
                    'name': 'int',
                    'description': 'Integer - whole numbers',
                    'example': 'let count:int = 5;'
                },
                {
                    'name': 'real',
                    'description': 'Real - decimal numbers',
                    'example': 'let pi:real = 3.14159;'
                },
                {
                    'name': 'char',
                    'description': 'Character - single character using single quotes',
                    'example': "let letter:char = 'A';"
                },
                {
                    'name': 'text',
                    'description': 'String - text using double quotes',
                    'example': 'let msg:text = "Hello";'
                }
            ]
        },
        'operators': {
            'title': 'Operators',
            'operators': [
                {'symbol': '+', 'name': 'Addition', 'example': 'x + y'},
                {'symbol': '-', 'name': 'Subtraction', 'example': 'x - y'},
                {'symbol': '*', 'name': 'Multiplication', 'example': 'x * y'},
                {'symbol': '/', 'name': 'Division', 'example': 'x / y'},
                {'symbol': '%', 'name': 'Modulo', 'example': 'x % 2'},
                {'symbol': '^', 'name': 'Exponentiation (right-associative)', 'example': '2 ^ 3 ^ 2 = 2^(3^2) = 512'}
            ]
        }
    }
    return jsonify(docs)

if __name__ == '__main__':
    # For development
    app.run(debug=True, host='0.0.0.0', port=5000)
