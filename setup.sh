#!/bin/bash

# Food Delivery Platform - Automated Setup Script
# This script will set up your development environment

set -e  # Exit on error

echo "=========================================="
echo "🍔 Food Delivery Platform Setup"
echo "=========================================="
echo ""

# Check Python version
echo "📌 Checking Python version..."
python3 --version || { echo "❌ Python 3 is not installed!"; exit 1; }
echo "✅ Python found"
echo ""

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "ℹ️  Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "🔌 Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    # Windows
    source venv/Scripts/activate
else
    # Mac/Linux
    source venv/bin/activate
fi
echo "✅ Virtual environment activated"
echo ""

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip --quiet
echo "✅ Pip upgraded"
echo ""

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt
echo "✅ Dependencies installed"
echo ""

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "✅ .env file created"
    echo "⚠️  Please update the SECRET_KEY and JWT_SECRET_KEY in .env file!"
else
    echo "ℹ️  .env file already exists"
fi
echo ""

# Create instance directory for database
if [ ! -d "instance" ]; then
    mkdir -p instance
    echo "✅ Instance directory created"
fi

# Initialize database
echo "💾 Setting up database..."
python3 << END
from app.factory import create_app
from app.extensions import db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    # Create all tables
    db.create_all()
    print("✅ Database tables created")
    
    # Create admin user if doesn't exist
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
        print("✅ Admin user created")
        print("   📧 Email: admin@food.com")
        print("   🔑 Password: admin123")
    else:
        print("ℹ️  Admin user already exists")
END
echo ""

echo "=========================================="
echo "✅ Setup Complete!"
echo "=========================================="
echo ""
echo "To start the server:"
echo "  1. Activate virtual environment:"
echo "     - Mac/Linux: source venv/bin/activate"
echo "     - Windows: venv\\Scripts\\activate"
echo "  2. Run: python run.py"
echo "  3. Open: http://127.0.0.1:5000"
echo ""
echo "Default admin credentials:"
echo "  📧 Email: admin@food.com"
echo "  🔑 Password: admin123"
echo ""
echo "⚠️  Remember to change the admin password!"
echo "=========================================="
