# KAY-O IDE - Complete PythonAnywhere Deployment Guide

## Step-by-Step Deployment Instructions

### Prerequisites
- Python 3.9 or higher
- PythonAnywhere account (free or paid)
- Internet connection

### Method 1: Upload via Web Interface (Easiest)

#### 1. Create PythonAnywhere Account
- Go to https://www.pythonanywhere.com
- Sign up (free account available)
- Verify email

#### 2. Prepare Files Locally
```bash
# In your local kay_o_ide directory
# Ensure all files are present:
- app.py
- lexer.py
- parser.py
- interpreter.py
- wsgi.py
- requirements.txt
- config.py
- templates/index.html
- static/style.css
- static/script.js
```

#### 3. Upload to PythonAnywhere
1. Log into PythonAnywhere dashboard
2. Go to "Files" section
3. Navigate to home directory
4. Create new folder called `kay_o_ide`
5. Upload all project files

#### 4. Create Web App
1. Go to "Web" section
2. Click "Add a new web app"
3. Choose domain name (yourname.pythonanywhere.com)
4. Select "Flask" framework
5. Choose Python version (3.10+)

#### 5. Configure WSGI File
After web app creation:
1. Go to Web configuration page
2. Scroll to "Code" section
3. Find WSGI configuration file path
4. Click to edit it
5. Replace content with:

```python
import sys
import os

# Add project to path
project_home = os.path.expanduser('~/kay_o_ide')
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Import Flask app
from app import app
application = app
```

6. Save the file

#### 6. Install Dependencies
1. Go to "Consoles" section
2. Start a new "Bash console"
3. Run these commands:

```bash
cd ~/kay_o_ide
pip install --user -r requirements.txt
```

Wait for installation to complete.

#### 7. Reload Web App
1. Go back to "Web" section
2. Click the "Reload" button for your web app
3. Wait for it to finish reloading

#### 8. Access Your App
Your KAY-O IDE is now live at:
```
https://yourusername.pythonanywhere.com
```

### Method 2: Deploy via Git (Advanced)

#### 1. Initialize Git Repository Locally
```bash
cd kay_o_ide
git init
git add .
git commit -m "Initial KAY-O IDE setup"
```

#### 2. Create Git Repository on PythonAnywhere
```bash
cd ~
git clone <your-git-repo-url> kay_o_ide
cd kay_o_ide
pip install --user -r requirements.txt
```

#### 3. Configure Web App (same as Method 1, steps 4-7)

### Configuration Issues & Solutions

#### Issue: "ModuleNotFoundError: No module named 'ply'"

**Solution:**
```bash
pip install --user ply==3.11
```

#### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
pip install --user flask==2.3.3
```

#### Issue: Web app shows 404 error

**Check:**
1. WSGI file path is correct
2. `application = app` is set in WSGI file
3. Flask app is reloaded

**Fix:**
1. Check Web configuration
2. Verify WSGI path: `/home/username/kay_o_ide/wsgi.py`
3. Click Reload

#### Issue: "Permission denied" when creating files

**Solution:**
Ensure all files have correct permissions:
```bash
chmod 644 ~/kay_o_ide/*.py
chmod 755 ~/kay_o_ide
```

### Environment Variables (Optional)

For production security, set environment variables:

1. Go to "Web" configuration
2. Add to WSGI file before importing app:

```python
import os
os.environ['FLASK_ENV'] = 'production'
os.environ['SECRET_KEY'] = 'your-secret-key-here'
```

Or in PythonAnywhere:
1. Go to "Web" section
2. Under "Logging", add environment variables

### SSL/HTTPS

PythonAnywhere provides free SSL certificates:
1. Go to "Web" section
2. Look for "Security" section
3. Enable "Force HTTPS" (if available on your plan)

### Monitoring & Maintenance

#### Check Logs
1. Go to "Web" section
2. View "Server log" and "Error log"
3. Check for any errors

#### Restart Web App
If needed:
1. Go to "Web" section
2. Click "Reload" button

#### Update Code
To update your code:
```bash
cd ~/kay_o_ide
# Edit files or pull from git
git pull origin main
pip install --user -r requirements.txt
```
Then reload the web app.

### Performance Considerations

#### Free Tier Limitations
- CPU time: ~100 seconds/day
- Memory: 512 MB
- Storage: 512 MB
- Bandwidth: Limited

#### Paid Tier Benefits
- More CPU time (unlocked)
- More memory (up to 4 GB)
- More storage
- Custom domain
- Always-on status

### SSL Certificate Renewal

SSL certificates are automatically renewed by PythonAnywhere.

### Backup Your Code

Regularly backup your code:
```bash
# Via console
tar czf kay_o_ide_backup.tar.gz ~/kay_o_ide

# Download from Files section
```

### Scale Your Application

As your app grows, consider:
1. **Database**: Add PostgreSQL for persistence
2. **Caching**: Use Redis for performance
3. **CDN**: Use CloudFlare for static files
4. **Advanced Plan**: Migrate to higher-tier PythonAnywhere

### Custom Domain (Paid Plans)

1. Go to "Web" section
2. Add custom domain
3. Configure DNS settings with your domain registrar
4. Wait for DNS propagation

### Troubleshooting Checklist

- [ ] All files uploaded correctly
- [ ] WSGI file path is correct
- [ ] Dependencies installed (`pip list | grep -i ply`)
- [ ] Web app reloaded
- [ ] Logs checked for errors
- [ ] Python version is 3.9+
- [ ] File permissions are correct

### Support Resources

- **PythonAnywhere Help**: https://help.pythonanywhere.com
- **PythonAnywhere Forums**: https://www.pythonanywhere.com/forums/
- **Flask Documentation**: https://flask.palletsprojects.com
- **PLY Documentation**: https://www.dabeaz.com/ply/

### Next Steps After Deployment

1. **Share your app**: Send the URL to users
2. **Monitor performance**: Check logs regularly
3. **Gather feedback**: Improve based on user feedback
4. **Add features**: Implement roadmap features
5. **Optimize code**: Improve performance

---

**Success!** Your KAY-O IDE is now live on the internet! 🎉
