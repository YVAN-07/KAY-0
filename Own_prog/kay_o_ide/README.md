# KAY-O IDE - Programming Language Web Application

A complete web-based IDE for the **KAY-O** programming language with integrated lexer, parser, and interpreter.

## 🎯 Features

- **Full Language Implementation**: Lexer, Parser, and Interpreter using Python PLY
- **Web-Based IDE**: Modern, responsive HTML5/CSS3 interface
- **Real-time Code Execution**: Run KAY-O programs directly in the browser
- **Error Reporting**: Detailed error messages with syntax highlighting
- **Code Examples**: Pre-built example programs
- **Interactive Documentation**: Complete language documentation
- **Dark Theme UI**: Professional dark-mode interface

## 🏗️ Project Structure

```
kay_o_ide/
├── app.py                    # Flask backend application
├── lexer.py                  # Tokenizer using PLY Lex
├── parser.py                 # Parser using PLY Yacc
├── interpreter.py            # AST-based interpreter
├── wsgi.py                   # WSGI entry point for deployment
├── requirements.txt          # Python dependencies
├── templates/
│   └── index.html           # Main HTML template
├── static/
│   ├── style.css            # CSS styling
│   └── script.js            # JavaScript frontend logic
└── PYTHONANYWHERE_DEPLOYMENT.md  # Deployment guide
```

## 🚀 Quick Start

### Local Development

#### 0. Navigate to Project Directory
```bash
cd kay_o_ide
```

#### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 2. Run the Application
```bash
python app.py
```

The IDE will be available at `http://localhost:5000`

#### 3. Write and Execute KAY-O Code
- Open the Code Editor tab
- Write your KAY-O code
- Click "Run Code" or press Ctrl+Enter
- See output and errors in real-time

## 📝 KAY-O Language Syntax

### Variables Declaration
```kayo
let x:int;
let name:text = "Alice";
let pi:real = 3.14;
let ch:char = 'A';
```

### Variable Assignment
```kayo
set x = 10;
set name = "Bob";
set result = x + 5;
```

### Output with Interpolation
```kayo
show -> "The value of x is {{x}}";
show -> "Result: {{2 + 2}}";
show -> "Sum: {{a + b}}, Product: {{a * b}}";
```

### Arithmetic Operations
- Addition: `+`
- Subtraction: `-`
- Multiplication: `*`
- Division: `/`
- Modulo: `%`
- Exponentiation: `^` (right-associative)

### Example Program
```kayo
let num:int = 5;
let squared:int = num ^ 2;
show -> "{{num}} squared is {{squared}}";
show -> "2^3^2 = {{2 ^ 3 ^ 2}}";
```

## 🔧 Backend Architecture

### Lexer (lexer.py)
- Uses Python PLY (Lex)
- Tokenizes KAY-O source code
- Supports all language tokens: keywords, operators, identifiers, numbers, strings

### Parser (parser.py)
- Uses Python PLY (Yacc)
- Builds Abstract Syntax Tree (AST) from tokens
- Implements complete KAY-O grammar
- Handles operator precedence and associativity

### Interpreter (interpreter.py)
- Walks the AST to execute programs
- Maintains symbol table for variables
- Processes string interpolation
- Provides runtime error reporting

### Flask Application (app.py)
- REST API endpoints
- Static file serving
- JSON response handling
- Error handling and logging

## 🎨 Frontend Features

### Code Editor
- Syntax highlighting
- Auto-indentation
- Line numbers (via browser)
- Keyboard shortcuts (Ctrl+Enter to run)

### Output Panel
- Real-time execution results
- Error display with line numbers
- Clear output button

### Tabs
1. **Editor**: Main code editing and execution
2. **Examples**: Pre-built example programs
3. **Documentation**: Language reference

## 💾 API Endpoints

### Execute Code
```
POST /api/execute
Content-Type: application/json

{
  "code": "let x:int = 10;\nshow -> \"{{x}}\";"
}

Response:
{
  "success": true,
  "output": ["10"],
  "errors": []
}
```

### Get Examples
```
GET /api/examples

Response:
{
  "hello_world": { "name": "Hello World", "code": "..." },
  ...
}
```

### Get Documentation
```
GET /api/documentation

Response:
{
  "syntax": { ... },
  "data_types": { ... },
  "operators": { ... }
}
```

## 🌐 Deployment to PythonAnywhere

### Prerequisites
- PythonAnywhere account (free tier available)
- Git (optional)

### Step-by-Step Deployment

1. **Create Account**
   - Go to www.pythonanywhere.com
   - Sign up for a free account

2. **Upload Project**
   - Use Web interface to upload files, or
   - Use Git to clone your repository

3. **Create Web App**
   - Go to Web tab
   - Click "Add a new web app"
   - Choose "Flask" and Python version
   - When asked for WSGI file path, use: `/home/username/kay_o_ide/wsgi.py`

4. **Install Dependencies**
   - Open a Bash console
   - Navigate to project directory: `cd ~/kay_o_ide`
   - Install dependencies: `pip install --user -r requirements.txt`

5. **Configure Settings**
   - Working directory: `/home/username/kay_o_ide`
   - Python version: 3.10+
   - WSGI configuration file path: `/home/username/kay_o_ide/wsgi.py`

6. **Reload Web App**
   - In Web tab, click "Reload" button
   - Your app is now live at: `https://username.pythonanywhere.com`

### Tips for Free Tier
- Limited CPU time per day (~100 seconds)
- Best for educational/demo purposes
- Consider paid plans for production

## 📦 Dependencies

- **Flask 2.3.3**: Web framework
- **Werkzeug 2.3.7**: WSGI utility library
- **PLY 3.11**: Python Lex-Yacc (lexer/parser)

## 🐛 Error Handling

The IDE provides detailed error messages for:
- **Syntax Errors**: Invalid KAY-O code
- **Parse Errors**: Grammar violations
- **Runtime Errors**: Variable not found, division by zero, type mismatches
- **Interpolation Errors**: Invalid expressions in `{{ }}`

## 🎓 Learning Resources

- **Documentation Tab**: Complete language reference
- **Examples Tab**: Pre-built programs demonstrating features
- **Comments**: Use `#` for single-line comments

## 🚀 Advanced Features to Add

1. **Control Flow**: If-else statements, loops
2. **Functions**: User-defined functions
3. **Arrays**: Array/List support
4. **File I/O**: Read/write files
5. **Advanced Types**: Structs/Records
6. **Debugging**: Step-through debugging
7. **Code Sharing**: Share code via URL
8. **Version History**: Save/load previous code versions
9. **Multi-file Projects**: Support multiple files
10. **Performance Metrics**: Execution time, memory usage

## 📄 License

This project is open-source and available for educational purposes.

## 👨‍💻 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📞 Support

For issues or questions:
1. Check the Documentation tab
2. Review example programs
3. Check error messages carefully
4. Test with simpler programs first

---

**KAY-O IDE v1.0** | Built with Python, Flask, and PLY | Ready for PythonAnywhere deployment
