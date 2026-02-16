@echo off
REM Food Delivery Platform - Automated Setup Script for Windows
REM This script will set up your development environment

echo ==========================================
echo 🍔 Food Delivery Platform Setup
echo ==========================================
echo.

REM Check Python version
echo 📌 Checking Python version...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH!
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)
echo ✅ Python found
echo.

REM Create virtual environment
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
    echo ✅ Virtual environment created
) else (
    echo ℹ️  Virtual environment already exists
)
echo.

REM Activate virtual environment
echo 🔌 Activating virtual environment...
call venv\Scripts\activate.bat
echo ✅ Virtual environment activated
echo.

REM Upgrade pip
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip --quiet
echo ✅ Pip upgraded
echo.

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt
echo ✅ Dependencies installed
echo.

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo 📝 Creating .env file...
    copy .env.example .env
    echo ✅ .env file created
    echo ⚠️  Please update the SECRET_KEY and JWT_SECRET_KEY in .env file!
) else (
    echo ℹ️  .env file already exists
)
echo.

REM Create instance directory for database
if not exist "instance" (
    mkdir instance
    echo ✅ Instance directory created
)

REM Initialize database and create admin user
echo 💾 Setting up database...
python -c "from app.factory import create_app; from app.extensions import db; from app.models import User; from werkzeug.security import generate_password_hash; app = create_app(); app.app_context().push(); db.create_all(); print('✅ Database tables created'); admin = User.query.filter_by(email='admin@food.com').first(); admin = admin or User(name='Admin', email='admin@food.com', password=generate_password_hash('admin123'), phone='1234567890', role='admin'); admin.id or (db.session.add(admin), db.session.commit(), print('✅ Admin user created\n   📧 Email: admin@food.com\n   🔑 Password: admin123')) or print('ℹ️  Admin user already exists')"
echo.

echo ==========================================
echo ✅ Setup Complete!
echo ==========================================
echo.
echo To start the server:
echo   1. Activate virtual environment:
echo      venv\Scripts\activate
echo   2. Run: python run.py
echo   3. Open: http://127.0.0.1:5000
echo.
echo Default admin credentials:
echo   📧 Email: admin@food.com
echo   🔑 Password: admin123
echo.
echo ⚠️  Remember to change the admin password!
echo ==========================================
echo.
pause
