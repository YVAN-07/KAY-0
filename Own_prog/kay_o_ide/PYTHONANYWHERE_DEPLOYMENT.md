# KAY-O IDE - PythonAnywhere Configuration Guide

## Deployment on PythonAnywhere

### Step 1: Upload Files to PythonAnywhere
1. Create a new account on pythonanywhere.com (free plan available)
2. Upload all project files to your home directory

### Step 2: Set Up Web App
1. Go to "Web" section
2. Add a new web app
3. Choose Python 3.10+
4. When prompted, choose "Flask" and configure accordingly

### Step 3: Configure WSGI File
In the Web app configuration, point to the WSGI file created below.

### Step 4: Install Dependencies
In PythonAnywhere console:
```bash
pip install --user -r requirements.txt
```

### Step 5: Configure Web App Settings
- Working directory: /home/yourusername/kay_o_ide
- Python version: 3.10 or higher
- WSGI configuration: Point to wsgi.py

### Step 6: Reload Web App
After all setup, reload the web app from the Web tab.

## Notes
- Free tier has some limitations (CPU time, file size)
- For production, consider PythonAnywhere paid plans
- SSL certificate is provided automatically
