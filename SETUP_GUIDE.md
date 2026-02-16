# 🚀 Complete Setup Guide - Food Delivery Platform

## 📋 Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation Steps](#installation-steps)
3. [Running the Application](#running-the-application)
4. [Accessing the Platform](#accessing-the-platform)
5. [User Accounts](#user-accounts)
6. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before you begin, make sure you have:
- ✅ Python 3.8 or higher installed
- ✅ pip (Python package manager)
- ✅ A text editor or IDE (VS Code, PyCharm, etc.)

---

## Installation Steps

### Step 1: Extract the Project

```bash
# Extract the ZIP file to your desired location
unzip online_food_delivery_platform.zip
cd online_food_delivery_platform
```

### Step 2: Create Virtual Environment

**For Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**For Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (Web framework)
- Flask-SQLAlchemy (Database ORM)
- Flask-Migrate (Database migrations)
- Flask-JWT-Extended (Authentication)
- Werkzeug (Password hashing)

### Step 4: Initialize Database

The database will be automatically created when you run the application for the first time.

---

## Running the Application

### Start the Server

```bash
python run.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

**The application is now running! 🎉**

---

## Accessing the Platform

Open your web browser and navigate to:

```
http://localhost:5000
```

or

```
http://127.0.0.1:5000
```

### Available Pages:

1. **Home Page** - `http://localhost:5000/`
2. **Login Page** - `http://localhost:5000/login`
3. **Register Page** - `http://localhost:5000/register`

---

## User Accounts

### Creating Your First Account

1. **Go to Register Page:**
   - Click "Register" in the navigation bar
   - Or visit: `http://localhost:5000/register`

2. **Fill in the Registration Form:**
   ```
   Full Name: Your Name
   Email: your.email@example.com
   Phone: 1234567890
   Role: Customer (or Restaurant/Delivery Partner)
   Password: yourpassword123
   Confirm Password: yourpassword123
   ```

3. **Choose Your Role:**
   - **Customer** - Order food from restaurants
   - **Restaurant Owner** - Manage restaurant and menu
   - **Delivery Partner** - Deliver orders
   - **Admin** - System administration (requires manual database update)

4. **Click "Create Account"**

### Logging In

1. **Go to Login Page:**
   - Click "Login" in the navigation bar
   - Or visit: `http://localhost:5000/login`

2. **Enter Your Credentials:**
   ```
   Email: your.email@example.com
   Password: yourpassword123
   ```

3. **Click "Login"**

You'll be redirected to your dashboard based on your role:
- **Customer** → Customer Dashboard
- **Restaurant** → Restaurant Dashboard
- **Delivery Partner** → Delivery Dashboard
- **Admin** → Admin Dashboard

---

## Dashboard Features

### Customer Dashboard
- View and track orders
- Browse restaurants
- Manage delivery addresses
- View order history
- Update profile

### Restaurant Dashboard
- Accept/reject orders
- Manage menu items
- View analytics
- Update restaurant profile
- Track revenue

### Delivery Partner Dashboard
- View available orders
- Accept delivery tasks
- Update delivery status
- Track earnings
- View delivery history

### Admin Dashboard
- Manage users
- Approve/reject restaurants
- Monitor all orders
- Generate reports
- System analytics

---

## API Endpoints

The platform also provides REST API endpoints:

### Health Check
```bash
curl http://localhost:5000/api/health
```

### Get All Users (API)
```bash
curl http://localhost:5000/api/users
```

---

## Troubleshooting

### Issue: "Module not found" error

**Solution:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: Port 5000 already in use

**Solution:**
```bash
# Kill the process using port 5000
# For Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# For Mac/Linux:
lsof -ti:5000 | xargs kill -9

# Or run on different port:
# Edit run.py and change port number
```

### Issue: Database errors

**Solution:**
```bash
# Delete existing database
rm instance/food_delivery.db  # Mac/Linux
del instance\food_delivery.db  # Windows

# Restart the application
python run.py
```

### Issue: Can't access from other devices

**Solution:**
Edit `run.py` to allow external connections:
```python
if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=True)
```

Now access from: `http://YOUR_IP:5000`

---

## Project Structure

```
online_food_delivery_platform/
├── app/
│   ├── __init__.py          # App initialization
│   ├── config.py            # Configuration
│   ├── extensions.py        # Flask extensions
│   ├── factory.py           # App factory
│   ├── models.py            # Database models
│   └── routes.py            # URL routes
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── index.html          # Home page
│   ├── login.html          # Login page
│   ├── register.html       # Register page
│   ├── customer_dashboard.html
│   ├── restaurant_dashboard.html
│   ├── delivery_dashboard.html
│   └── admin_dashboard.html
├── static/                  # Static files
│   ├── css/
│   │   └── style.css       # Custom styles
│   └── js/
│       └── main.js         # JavaScript
├── instance/                # Instance folder (created automatically)
│   └── food_delivery.db    # SQLite database
├── requirements.txt         # Python dependencies
├── run.py                  # Application entry point
└── README.md               # Documentation
```

---

## Database Schema

The platform uses these database tables:

1. **users** - User accounts (customers, restaurants, delivery partners, admins)
2. **restaurants** - Restaurant information
3. **menu_items** - Food items
4. **orders** - Order records

---

## Features Checklist

✅ User registration and login  
✅ Role-based dashboards (Customer, Restaurant, Delivery, Admin)  
✅ Session management  
✅ Password hashing (secure)  
✅ Flash messages for user feedback  
✅ Responsive design (works on mobile)  
✅ Bootstrap 5 UI components  
✅ Font Awesome icons  
✅ Form validation  
✅ Error handling  

---

## Next Steps

After running the application:

1. ✅ **Create user accounts** for different roles
2. ✅ **Test login/logout** functionality
3. ✅ **Explore dashboards** for each role
4. ✅ **Customize the platform** as needed

---

## Development Tips

### Adding New Features

1. **Add new route** in `app/routes.py`
2. **Create HTML template** in `templates/`
3. **Add database model** in `app/models.py`
4. **Update styles** in `static/css/style.css`

### Database Changes

```bash
# After modifying models in app/models.py
flask db migrate -m "Description of changes"
flask db upgrade
```

---

## Support

For issues or questions:
- Check the troubleshooting section
- Review code comments in files
- Check Flask documentation: https://flask.palletsprojects.com/

---

## Quick Commands Reference

```bash
# Activate virtual environment
source venv/bin/activate     # Mac/Linux
venv\Scripts\activate        # Windows

# Install dependencies
pip install -r requirements.txt

# Run application
python run.py

# Deactivate virtual environment
deactivate
```

---

## 🎉 Success!

Your food delivery platform is now running!

**Login URL:** http://localhost:5000/login  
**Register URL:** http://localhost:5000/register  
**Home URL:** http://localhost:5000  

Enjoy building your food delivery empire! 🍕🚀
