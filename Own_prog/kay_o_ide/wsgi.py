"""
WSGI Configuration for PythonAnywhere
This file is used by PythonAnywhere to run the Flask application
"""

import sys
import os

# Add the project directory to the Python path
project_home = os.path.expanduser('~/kay_o_ide')
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Import and run the Flask app
from app import app

# This is the WSGI application entry point
application = app
