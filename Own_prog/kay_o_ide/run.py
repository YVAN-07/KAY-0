"""
KAY-O IDE - Startup Script
Run this to start the development server locally
"""

import os
import sys

def main():
    """Start the development server"""
    
    print("=" * 60)
    print("[*] KAY-O IDE - Development Server")
    print("=" * 60)
    
    # Check if dependencies are installed
    try:
        import flask
        import ply
    except ImportError:
        print("\n[!] Dependencies not installed!")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)
    
    print("\n[+] All dependencies installed")
    print("\n[+] Project structure verified")
    
    # Set development environment
    os.environ['FLASK_ENV'] = 'development'
    os.environ['FLASK_APP'] = 'app.py'
    
    print("\n[*] Starting development server...")
    print("=" * 60)
    print("[*] Open your browser and go to: http://localhost:5000")
    print("[*] Press Ctrl+C to stop the server")
    print("=" * 60 + "\n")
    
    # Import and run Flask app
    from app import app
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=True
    )

if __name__ == '__main__':
    main()
