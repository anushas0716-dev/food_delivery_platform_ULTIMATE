# Troubleshooting Guide - Food Delivery Platform Backend

This guide will help you fix common issues with the backend.

---

## 🔴 Issue 1: ModuleNotFoundError

### Error Message:
```
ModuleNotFoundError: No module named 'flask_sqlalchemy'
```

### Cause:
Dependencies are not installed.

### Solution:

**Option 1: Use virtual environment (Recommended)**
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# Mac/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**Option 2: Install globally**
```bash
pip install Flask Flask-SQLAlchemy Flask-Migrate Flask-JWT-Extended python-dotenv
```

**Option 3: Use automated setup**
```bash
# Mac/Linux:
chmod +x setup.sh
./setup.sh

# Windows:
setup.bat
```

---

## 🔴 Issue 2: Port Already in Use

### Error Message:
```
OSError: [Errno 48] Address already in use
```

### Cause:
Another application is using port 5000.

### Solution:

**Option 1: Find and kill the process**
```bash
# Mac/Linux:
lsof -ti:5000 | xargs kill -9

# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Option 2: Use a different port**

Edit `run.py`:
```python
if __name__ == "__main__":
    app.run(debug=True, port=5001)  # Changed from 5000
```

Or set environment variable:
```bash
export PORT=5001  # Mac/Linux
set PORT=5001     # Windows
```

---

## 🔴 Issue 3: Database Locked

### Error Message:
```
sqlite3.OperationalError: database is locked
```

### Cause:
Multiple processes are trying to access the database, or a previous process didn't close properly.

### Solution:

**Option 1: Delete and recreate database**
```bash
# Stop the server first
rm food_delivery.db
python run.py  # Database will be recreated
```

**Option 2: Check for running processes**
```bash
# Mac/Linux:
ps aux | grep python
kill <PID>

# Windows:
tasklist | findstr python
taskkill /PID <PID> /F
```

---

## 🔴 Issue 4: Template Not Found

### Error Message:
```
jinja2.exceptions.TemplateNotFound: index.html
```

### Cause:
Templates folder is in the wrong location or templates are missing.

### Solution:

**Verify folder structure:**
```
project/
├── app/
│   ├── __init__.py
│   ├── factory.py
│   └── ...
├── templates/       ← Must be at project root
│   ├── index.html
│   └── ...
├── static/
└── run.py
```

**If templates are in app/ folder, move them:**
```bash
# Mac/Linux:
mv app/templates ./templates

# Windows:
move app\templates .\templates
```

---

## 🔴 Issue 5: ImportError in app/__init__.py

### Error Message:
```
ImportError: cannot import name 'create_app' from 'app'
```

### Cause:
The `app/__init__.py` file is empty or has incorrect imports.

### Solution:

**Option 1: Keep __init__.py empty (current structure)**
This is fine. Import from factory directly:
```python
from app.factory import create_app
```

**Option 2: Add imports to __init__.py**
Edit `app/__init__.py`:
```python
from .factory import create_app

__all__ = ['create_app']
```

---

## 🔴 Issue 6: Secret Key Warning

### Error Message:
```
WARNING: Do not use the development server in production
```

### Cause:
Using default secret keys or running in debug mode.

### Solution:

**Create a .env file:**
```env
SECRET_KEY=generate-a-random-32-character-string
JWT_SECRET_KEY=another-random-32-character-string
FLASK_DEBUG=False
```

**Generate secure keys in Python:**
```python
import secrets
print(secrets.token_hex(32))  # Run this twice for two keys
```

---

## 🔴 Issue 7: Permission Denied on Linux/Mac

### Error Message:
```
PermissionError: [Errno 13] Permission denied: 'food_delivery.db'
```

### Cause:
Database file or folder has wrong permissions.

### Solution:

```bash
# Give write permissions
chmod 644 food_delivery.db

# Or recreate with correct permissions
rm food_delivery.db
python run.py
```

---

## 🔴 Issue 8: Cannot Login - Invalid Credentials

### Cause:
Admin user doesn't exist or wrong password.

### Solution:

**Create admin user manually:**

Run Python shell:
```python
from app.factory import create_app
from app.extensions import db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app()
with app.app_context():
    # Delete old admin if exists
    User.query.filter_by(email='admin@food.com').delete()
    
    # Create new admin
    admin = User(
        name='Admin',
        email='admin@food.com',
        password=generate_password_hash('admin123'),
        phone='1234567890',
        role='admin'
    )
    db.session.add(admin)
    db.session.commit()
    print("Admin created: admin@food.com / admin123")
```

---

## 🔴 Issue 9: CORS Error (Frontend Can't Connect)

### Error Message:
```
Access to fetch at 'http://localhost:5000/api/...' has been blocked by CORS policy
```

### Cause:
Flask backend doesn't allow requests from frontend domain.

### Solution:

**Install Flask-CORS:**
```bash
pip install flask-cors
```

**Update app/factory.py:**
```python
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    # ... other config ...
    
    # Enable CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": ["http://localhost:3000", "http://127.0.0.1:3000"],
            "methods": ["GET", "POST", "PUT", "DELETE"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    return app
```

---

## 🔴 Issue 10: Database Migration Errors

### Error Message:
```
alembic.util.exc.CommandError: Target database is not up to date
```

### Cause:
Database schema doesn't match models.

### Solution:

**Reinitialize migrations:**
```bash
# Delete migrations folder
rm -rf migrations

# Recreate
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

---

## 🔴 Issue 11: Python Version Incompatibility

### Error Message:
```
SyntaxError: invalid syntax
```

### Cause:
Python version is too old.

### Solution:

**Check Python version:**
```bash
python3 --version
```

**Requirements:**
- Python 3.8 or higher

**Install correct version:**
- Download from [python.org](https://www.python.org/downloads/)
- Or use pyenv:
  ```bash
  pyenv install 3.11.0
  pyenv local 3.11.0
  ```

---

## 🔴 Issue 12: Virtual Environment Not Activating

### Symptoms:
Commands like `python` or `pip` use system Python instead of venv.

### Solution:

**Mac/Linux:**
```bash
source venv/bin/activate
# Your prompt should change to show (venv)
```

**Windows CMD:**
```cmd
venv\Scripts\activate.bat
```

**Windows PowerShell:**
```powershell
venv\Scripts\Activate.ps1
# If error, run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Verify it's activated:**
```bash
which python  # Should show path to venv/bin/python
```

---

## 🛠️ General Debugging Tips

### 1. Check Server Logs
Always look at the terminal where Flask is running for error messages.

### 2. Test API Endpoints
Use curl or Postman:
```bash
# Health check
curl http://127.0.0.1:5000/api/health

# Get users
curl http://127.0.0.1:5000/api/users
```

### 3. Enable Debug Mode
In `.env`:
```env
FLASK_DEBUG=True
SQLALCHEMY_ECHO=True  # See all SQL queries
```

### 4. Check File Permissions
```bash
# Mac/Linux
ls -la food_delivery.db
chmod 644 food_delivery.db

# Windows
icacls food_delivery.db
```

### 5. Clean Restart
```bash
# Stop server (Ctrl+C)
# Delete database
rm food_delivery.db
# Delete Python cache
rm -rf __pycache__ app/__pycache__
# Restart
python run.py
```

---

## 📞 Still Having Issues?

If none of these solutions work:

1. **Check the full error message** - often the last line isn't enough
2. **Verify your project structure** - compare with the expected layout
3. **Try in a fresh virtual environment**
4. **Check Python and package versions**: `pip list`
5. **Look for typos** in file names and code

---

## ✅ Quick Health Check

Run these commands to verify everything is working:

```bash
# 1. Check Python
python3 --version

# 2. Check packages
pip list | grep -i flask

# 3. Check files
ls -la *.py app/*.py

# 4. Test import
python3 -c "from app.factory import create_app; print('✅ Import successful')"

# 5. Test database
python3 -c "from app.factory import create_app; app = create_app(); app.app_context().push(); from app.extensions import db; db.create_all(); print('✅ Database OK')"
```

All should pass without errors! ✅
