# 🚀 Quick Start Guide - Food Delivery Platform

## Problem Summary

Your backend wasn't working because:

1. ❌ **Missing Dependencies** - Python packages not installed
2. ❌ **No Environment File** - Missing `.env` configuration
3. ❌ **No Admin User** - Can't login without initial user

## ✅ Solution (3 Steps)

### Step 1: Install Dependencies

**Choose your method:**

#### Method A: Automated Setup (Easiest) ⭐

**Mac/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

**Windows:**
```cmd
setup.bat
```

This script will:
- Create virtual environment
- Install all packages
- Create `.env` file
- Set up database
- Create admin user

---

#### Method B: Manual Setup

**1. Create virtual environment:**
```bash
# Mac/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

**2. Install packages:**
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

---

### Step 2: Configure Environment

**Create `.env` file in project root:**

```env
SECRET_KEY=your-secret-key-change-this
JWT_SECRET_KEY=your-jwt-secret-change-this
FLASK_DEBUG=True
DATABASE_URL=sqlite:///food_delivery.db
```

**Generate secure keys (optional but recommended):**
```python
import secrets
print(secrets.token_hex(32))
```

---

### Step 3: Run the Server

**Using improved version:**
```bash
python run_improved.py
```

**Or using original:**
```bash
python run.py
```

**Expected output:**
```
=============================================================
🍔 Food Delivery Platform
=============================================================
🚀 Server starting...
📍 URL: http://127.0.0.1:5000
📊 Debug mode: True
💾 Database: sqlite:///food_delivery.db
=============================================================

✅ Default admin user created!
   Email: admin@food.com
   Password: admin123
   ⚠️  Please change the password after first login!
```

---

## 🎯 Access Your Application

### 1. Open Your Browser
Navigate to: **http://127.0.0.1:5000**

### 2. Login with Default Admin
- **Email:** `admin@food.com`
- **Password:** `admin123`

### 3. Test Different Roles
Register new users with different roles:
- Customer
- Restaurant Owner
- Delivery Partner
- Admin

---

## 📁 File Structure

Your project should look like this:

```
FINAL_food_delivery_platform/
│
├── app/
│   ├── __init__.py              # Package initialization (can be empty)
│   ├── config.py                # Configuration settings
│   ├── extensions.py            # Flask extensions (db, jwt, migrate)
│   ├── factory.py               # App factory pattern
│   ├── models.py                # Database models
│   └── routes.py                # API & web routes
│
├── templates/                   # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── customer_dashboard.html
│   ├── restaurant_dashboard.html
│   ├── delivery_dashboard.html
│   └── admin_dashboard.html
│
├── static/                      # Static files (CSS, JS, images)
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
│
├── venv/                        # Virtual environment (created by you)
│
├── .env                         # Environment variables (create this!)
├── .env.example                 # Example environment file
├── requirements.txt             # Python dependencies
├── run.py                       # Main entry point
├── run_improved.py              # Enhanced entry point (use this)
├── setup.sh                     # Automated setup for Mac/Linux
├── setup.bat                    # Automated setup for Windows
├── BACKEND_FIXES.md            # Detailed fix documentation
├── TROUBLESHOOTING.md          # Problem-solving guide
└── README.md                   # Project documentation
```

---

## 🔧 Common Commands

### Start Server
```bash
python run_improved.py
```

### Stop Server
Press `Ctrl+C` in the terminal

### Reset Database
```bash
rm food_delivery.db
python run_improved.py
```

### Create New Admin User
```python
python3
>>> from app.factory import create_app
>>> from app.extensions import db
>>> from app.models import User
>>> from werkzeug.security import generate_password_hash
>>> 
>>> app = create_app()
>>> with app.app_context():
...     admin = User(
...         name='NewAdmin',
...         email='newadmin@food.com',
...         password=generate_password_hash('password123'),
...         phone='9876543210',
...         role='admin'
...     )
...     db.session.add(admin)
...     db.session.commit()
...     print("Admin created!")
```

### View All Users
```python
python3
>>> from app.factory import create_app
>>> from app.models import User
>>> app = create_app()
>>> with app.app_context():
...     users = User.query.all()
...     for u in users:
...         print(f"{u.name} - {u.email} - {u.role}")
```

---

## 🧪 Testing

### Test API Health
```bash
curl http://127.0.0.1:5000/api/health
```

Expected response:
```json
{"status": "ok"}
```

### Test User Endpoints
```bash
curl http://127.0.0.1:5000/api/users
```

---

## 🎨 Available Features

### Web Interface
- ✅ User Registration
- ✅ User Login/Logout
- ✅ Role-based Dashboards
  - Customer Dashboard
  - Restaurant Dashboard
  - Delivery Partner Dashboard
  - Admin Dashboard

### API Endpoints
- ✅ `/api/health` - Health check
- ✅ `/api/users` - Get all users

### Future Features (Placeholders in models)
- Restaurants Management
- Menu Items
- Order Processing
- Delivery Tracking

---

## ⚠️ Important Notes

### Security
1. **Change default passwords** - Don't use `admin123` in production
2. **Use strong secret keys** - Generate random values for `.env`
3. **Don't commit `.env`** - Add it to `.gitignore`

### Production Deployment
For production, you should:
1. Use PostgreSQL or MySQL instead of SQLite
2. Set `FLASK_DEBUG=False`
3. Use a production WSGI server (Gunicorn, uWSGI)
4. Set up HTTPS
5. Use environment variables for secrets

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"
**Solution:** Activate virtual environment and install packages
```bash
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

### Issue: "Port 5000 already in use"
**Solution:** Kill the process or use different port
```bash
# Mac/Linux
lsof -ti:5000 | xargs kill -9

# Or use different port
python run.py  # Then edit to use port 5001
```

### Issue: "Can't login"
**Solution:** Reset admin user
```bash
rm food_delivery.db
python run_improved.py
```

**For more issues, see TROUBLESHOOTING.md**

---

## 📚 Next Steps

1. ✅ Get the backend running (you're here!)
2. 📝 Understand the code structure
3. 🎨 Customize the templates
4. 🔧 Add new features
5. 🚀 Deploy to production

---

## 💡 Pro Tips

### Activate Virtual Environment Automatically
Add this to your `.bashrc` or `.zshrc`:
```bash
alias food="cd /path/to/project && source venv/bin/activate"
```

### Use Better Run Command
Instead of `python run.py`, use:
```bash
flask run --debug --host=0.0.0.0 --port=5000
```

### Monitor Logs
Use the improved run script which shows:
- Server status
- Database location
- Admin credentials
- Startup information

---

## ✅ Checklist

Before you start developing:

- [ ] Virtual environment created and activated
- [ ] All dependencies installed
- [ ] `.env` file created with proper values
- [ ] Server starts without errors
- [ ] Can access http://127.0.0.1:5000
- [ ] Can login with admin credentials
- [ ] Database file created
- [ ] All templates loading correctly

---

## 🎉 You're All Set!

Your backend is now working! Here's what you can do:

1. **Explore the code** - Understand how it works
2. **Add features** - Extend the models and routes
3. **Customize UI** - Edit templates and CSS
4. **Build API** - Add more endpoints
5. **Deploy** - Put it online!

Happy coding! 🚀

---

**Need help?** Check:
- `BACKEND_FIXES.md` - Detailed fixes
- `TROUBLESHOOTING.md` - Common problems
- `COMPLETE_TUTORIAL.md` - Full tutorial
