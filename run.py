#!/usr/bin/env python3
"""
Food Delivery Platform - Main Entry Point
"""

import os
from app.factory import create_app
from app.extensions import db
from app.models import User
from werkzeug.security import generate_password_hash

# Create the Flask application
app = create_app()


def create_default_admin():
    """Create default admin user if it doesn't exist"""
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
            print("✅ Default admin user created!")
            print("   Email: admin@food.com")
            print("   Password: admin123")
            print("   ⚠️  Please change the password after first login!")
        else:
            print("ℹ️  Admin user already exists")


def print_startup_info():
    """Print startup information"""
    print("\n" + "="*60)
    print("🍔 Food Delivery Platform")
    print("="*60)
    print(f"🚀 Server starting...")
    print(f"📍 URL: http://127.0.0.1:{PORT}")
    print(f"📊 Debug mode: {DEBUG}")
    print(f"💾 Database: {app.config['SQLALCHEMY_DATABASE_URI']}")
    print("="*60 + "\n")


if __name__ == "__main__":
    # Get configuration from environment
    PORT = int(os.getenv("PORT", 5000))
    DEBUG = os.getenv("FLASK_DEBUG", "True").lower() == "true"
    HOST = os.getenv("HOST", "0.0.0.0")
    
    # Create default admin user
    create_default_admin()
    
    # Print startup information
    print_startup_info()
    
    # Run the application
    try:
        app.run(
            host=HOST,
            port=PORT,
            debug=DEBUG,
            use_reloader=DEBUG
        )
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down gracefully...")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        raise
