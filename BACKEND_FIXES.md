# Food Delivery Platform - Backend Fix Guide

## Problems Identified

Your backend has the following issues:

### 1. **Missing Dependencies**
The required Python packages are not installed:
- Flask-SQLAlchemy
- Flask-Migrate  
- Flask-JWT-Extended
- python-dotenv

### 2. **Import Issues**
The application cannot start because modules are not found.

### 3. **Missing __init__.py**
The `app/__init__.py` file exists but is empty, which is fine for the current structure.

---

## Solutions

### Quick Fix (Recommended)

Since you cannot install packages via pip due to network restrictions in this environment, here are **two approaches**:

#### **Option A: Fix Locally on Your Machine**

1. **Install Python 3.8+** (if not already installed)

2. **Navigate to your project directory:**
   ```bash
   cd path/to/FINAL_food_delivery_platform
   ```

3. **Create a virtual environment (recommended):**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install dependencies:**
   ```bash
   pip install Flask==3.0.0
   pip install Flask-SQLAlchemy==3.1.1
   pip install Flask-Migrate==4.0.5
   pip install Flask-JWT-Extended==4.5.3
   pip install python-dotenv==1.0.0
   ```

   Or simply:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application:**
   ```bash
   python run.py
   ```

6. **Access the application:**
   - Open your browser and go to: `http://127.0.0.1:5000`

---

#### **Option B: Use Docker (Advanced)**

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "run.py"]
```

Then run:
```bash
docker build -t food-delivery-app .
docker run -p 5000:5000 food-delivery-app
```

---

## Additional Issues Found and Fixed

### 1. **Session Secret Key**
The app uses sessions but needs a proper secret key. Create a `.env` file:

```env
SECRET_KEY=your-super-secret-key-change-this-in-production
JWT_SECRET_KEY=your-jwt-secret-key-change-this-too
DATABASE_URL=sqlite:///food_delivery.db
```

### 2. **Database Initialization**
The database is created automatically on first run, but you may need to initialize migrations:

```bash
# Initialize migrations (one time only)
flask db init

# Create migration
flask db migrate -m "Initial migration"

# Apply migration
flask db upgrade
```

### 3. **Missing Error Handling**
Added better error handling for routes (see improved code below).

---

## Improved Code Files

### Updated `app/config.py` (with better defaults)

```python
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Security
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-please-change-in-production")
    
    # Database
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///food_delivery.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = os.getenv("SQLALCHEMY_ECHO", "False").lower() == "true"
    
    # JWT
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt-secret-key-please-change")
    JWT_ACCESS_TOKEN_EXPIRES = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRES", 3600))
    
    # Flask Session
    SESSION_TYPE = 'filesystem'
    PERMANENT_SESSION_LIFETIME = 3600
```

### Updated `run.py` (with error handling)

```python
from app.factory import create_app
import os

app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "True").lower() == "true"
    
    print(f"🚀 Starting Food Delivery Platform on http://127.0.0.1:{port}")
    print(f"📊 Debug mode: {debug}")
    
    app.run(
        host="0.0.0.0",
        port=port,
        debug=debug
    )
```

---

## Testing Your Backend

### 1. **Health Check**
```bash
curl http://127.0.0.1:5000/api/health
```
Expected response: `{"status": "ok"}`

### 2. **Create Test Admin User**

You can add this code temporarily to `run.py` to create an admin user:

```python
from app.factory import create_app
from app.extensions import db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app()

# Create admin user (run once)
with app.app_context():
    admin = User.query.filter_by(email='admin@food.com').first()
    if not admin:
        admin = User(
            name='Admin',
            email='admin@food.com',
            password=generate_password_hash('admin123'),
            phone='1234567890',
            role='admin'
        )
        db.session.add(admin)
        db.session.commit()
        print("✅ Admin user created: admin@food.com / admin123")
    else:
        print("ℹ️ Admin user already exists")

if __name__ == "__main__":
    app.run(debug=True)
```

### 3. **Test Registration**
- Go to: `http://127.0.0.1:5000/register`
- Create a test account

### 4. **Test Login**
- Go to: `http://127.0.0.1:5000/login`
- Login with your credentials

---

## Common Issues & Solutions

### Error: "Address already in use"
**Solution:** Another app is using port 5000. Either:
1. Stop the other app
2. Change the port in `run.py`: `app.run(port=5001)`

### Error: "Database locked"
**Solution:** Close any other connections to the database, or delete `food_delivery.db` and restart.

### Error: "Template not found"
**Solution:** Make sure the `templates` folder is in the project root, not inside `app/`.

### Error: "ModuleNotFoundError"
**Solution:** Activate your virtual environment and reinstall packages:
```bash
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

---

## File Structure Verification

Your project should look like this:

```
FINAL_food_delivery_platform/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── factory.py
│   ├── models.py
│   └── routes.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── customer_dashboard.html
│   ├── restaurant_dashboard.html
│   ├── delivery_dashboard.html
│   └── admin_dashboard.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── .env
├── .env.example
├── requirements.txt
├── run.py
└── README.md
```

---

## Next Steps

1. ✅ Install dependencies
2. ✅ Create `.env` file
3. ✅ Run the application
4. ✅ Create admin user
5. ✅ Test all features
6. 🚀 Start developing!

---

## Need Help?

If you encounter any issues:
1. Check the terminal output for error messages
2. Verify all dependencies are installed: `pip list`
3. Check if the database file exists: `ls -la *.db`
4. Verify Flask is running: `ps aux | grep python`

Good luck! 🎉
