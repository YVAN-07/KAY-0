# KAY-O IDE Project Structure

```
kay_o_ide/
│
├── 📄 Main Application Files
│   ├── app.py                          # Flask web server (Entry point for web)
│   ├── run.py                          # Development runner
│   ├── wsgi.py                         # WSGI entry point (PythonAnywhere)
│   └── config.py                       # Configuration management
│
├── 🔧 Language Implementation
│   ├── lexer.py                        # Tokenizer (PLY Lex)
│   ├── parser.py                       # Parser (PLY Yacc)
│   └── interpreter.py                  # Executor (AST walker)
│
├── 🌐 Web Interface (Frontend)
│   └── templates/
│       └── index.html                  # Main HTML page
│   └── static/
│       ├── style.css                   # Styling (dark theme)
│       └── script.js                   # Interactive features
│
├── 📋 Configuration & Dependencies
│   ├── requirements.txt                # Python packages
│   └── .gitignore                      # Git ignore rules
│
├── 📚 Documentation
│   ├── README.md                       # Complete guide
│   ├── QUICK_REFERENCE.md             # This quick reference
│   ├── DEPLOYMENT_GUIDE.md            # PythonAnywhere setup
│   ├── EXTENSION_GUIDE.md             # Developer guide
│   ├── ROADMAP.md                     # Future features
│   └── PYTHONANYWHERE_DEPLOYMENT.md   # Deployment notes
│
└── ✅ Testing
    └── tests.py                        # Unit tests

```

## File Descriptions

### Core Files (Must Have)

| File | Lines | Purpose |
|------|-------|---------|
| app.py | ~120 | Flask server + API endpoints |
| lexer.py | ~120 | Tokenizer for KAY-O code |
| parser.py | ~250 | Parser + AST nodes |
| interpreter.py | ~200 | Code executor |
| index.html | ~180 | Web interface layout |
| style.css | ~450 | User interface styling |
| script.js | ~350 | Frontend interactivity |

### Important Directories

```
templates/        - HTML templates
static/          - CSS, JavaScript files
__pycache__/     - Python cache (auto-generated)
```

## Development Workflow

```
1. Edit Code Files
        ↓
2. Test Locally (python run.py)
        ↓
3. Run Unit Tests (python -m unittest tests.py)
        ↓
4. Deploy to PythonAnywhere
        ↓
5. Test Live Application
```

## File Dependencies

```
Flask App (app.py)
    ├── Lexer (lexer.py)
    ├── Parser (parser.py)
    │   └── Interpreter (interpreter.py)
    └── Templates (templates/index.html)
        ├── CSS (static/style.css)
        └── JavaScript (static/script.js)
```

## Deployment Checklist

Before deploying to PythonAnywhere:

- [ ] All Python files present
- [ ] requirements.txt exists
- [ ] templates/index.html exists
- [ ] static/style.css exists
- [ ] static/script.js exists
- [ ] wsgi.py configured
- [ ] Tests pass locally
- [ ] No debug mode in production

## Typical File Sizes

| File | Size |
|------|------|
| app.py | ~4 KB |
| lexer.py | ~4 KB |
| parser.py | ~8 KB |
| interpreter.py | ~7 KB |
| index.html | ~5 KB |
| style.css | ~12 KB |
| script.js | ~10 KB |
| **Total** | **~50 KB** |

## Version Control

Recommended .gitignore entries:

```
__pycache__/
*.pyc
.DS_Store
.venv/
.idea/
.vscode/
*.log
parser.out
parsetab.py
```

## Environment Variables

Optional for production:

```python
FLASK_ENV=production
FLASK_DEBUG=0
SECRET_KEY=your-secret-key
DATABASE_URL=your-db-url
```

---

**Project is completely self-contained in the `kay_o_ide` directory!**
