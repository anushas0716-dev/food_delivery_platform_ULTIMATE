# 🎯 VISUAL QUICK START - 3 Steps to Run Your Food Delivery Platform

## ⚡ Super Quick Method (Copy-Paste Commands)

### Windows Users:
```cmd
# Step 1: Open Command Prompt in project folder
python -m venv venv
venv\Scripts\activate

# Step 2: Install dependencies
pip install -r requirements.txt

# Step 3: Run the app
python run.py
```

### Mac/Linux Users:
```bash
# Step 1: Open Terminal in project folder
python3 -m venv venv
source venv/bin/activate

# Step 2: Install dependencies
pip install -r requirements.txt

# Step 3: Run the app
python run.py
```

**Then open browser:** http://localhost:5000

---

## 🎮 What You Can Do

### 1️⃣ REGISTER (Create Account)
```
📍 Go to: http://localhost:5000/register

Fill the form:
┌─────────────────────────────────┐
│ Full Name: John Doe             │
│ Email: john@test.com            │
│ Phone: 9876543210               │
│ Role: [Customer ▼]              │
│ Password: ••••••                │
│ Confirm: ••••••                 │
│ ☑ I agree to terms              │
│                                 │
│     [Create Account]            │
└─────────────────────────────────┘

Click "Create Account" → You're registered!
```

### 2️⃣ LOGIN (Access Dashboard)
```
📍 Go to: http://localhost:5000/login

Enter credentials:
┌─────────────────────────────────┐
│ Email: john@test.com            │
│ Password: ••••••                │
│ ☐ Remember me                   │
│                                 │
│        [Login]                  │
└─────────────────────────────────┘

Click "Login" → See your dashboard!
```

### 3️⃣ EXPLORE DASHBOARDS

**Customer Dashboard:**
```
📊 Statistics:
┌──────────┬──────────┬──────────┐
│Total: 24 │Done: 20  │Active: 4 │
└──────────┴──────────┴──────────┘

📋 Recent Orders:
Order #1 | Pizza Paradise | ₹599 | [Track]
Order #2 | Burger House   | ₹450 | [Reorder]

🍕 Popular Restaurants:
[Pizza Paradise] ★★★★☆ [Order Now]
[Burger House]   ★★★★★ [Order Now]
```

**Restaurant Dashboard:**
```
📊 Statistics:
┌──────────┬──────────┬──────────┐
│New: 8    │Done: 45  │₹12,500   │
└──────────┴──────────┴──────────┘

📋 Pending Orders:
Order #101 | John Doe | ₹599 | [Accept] [Reject]
```

**Delivery Dashboard:**
```
📊 Statistics:
┌──────────┬──────────┬──────────┐
│Today: 12 │₹980      │Active: 2 │
└──────────┴──────────┴──────────┘

📦 Available Orders:
Order #1234 | 2.5km | ₹80 | [Accept]
```

---

## 🎭 Test Different User Roles

### Customer Account:
```
Email: customer@test.com
Password: customer123
Role: Orders food
```

### Restaurant Account:
```
Email: restaurant@test.com
Password: restaurant123
Role: Manages orders
```

### Delivery Account:
```
Email: delivery@test.com
Password: delivery123
Role: Delivers food
```

**Create these 3 accounts to test all features!**

---

## 🔧 Quick Fixes

### ❌ Error: "Module not found"
```bash
pip install -r requirements.txt
```

### ❌ Error: "Port already in use"
```bash
# Windows:
netstat -ano | findstr :5000
taskkill /PID <NUMBER> /F

# Mac/Linux:
lsof -ti:5000 | xargs kill -9
```

### ❌ Can't login
1. Check you used same email from registration
2. Try registering again with new email

### ❌ Pages look broken
1. Clear browser cache (Ctrl+Shift+Delete)
2. Refresh page (Ctrl+F5)

---

## 📁 Project Files

```
📦 online_food_delivery_platform
 ├── 📂 app                    ← Backend code
 │   ├── routes.py            ← Login/Register logic
 │   └── models.py            ← Database structure
 ├── 📂 templates              ← HTML pages
 │   ├── login.html           ← Login page
 │   ├── register.html        ← Register page
 │   └── *_dashboard.html     ← Dashboards
 ├── 📂 static                 ← CSS/JavaScript
 ├── 📄 run.py                ← START HERE ⭐
 └── 📄 requirements.txt      ← Dependencies
```

---

## 🎯 Key URLs

```
Home:          http://localhost:5000/
Login:         http://localhost:5000/login
Register:      http://localhost:5000/register
Customer:      http://localhost:5000/dashboard/customer
Restaurant:    http://localhost:5000/dashboard/restaurant
Delivery:      http://localhost:5000/dashboard/delivery
Admin:         http://localhost:5000/dashboard/admin
```

---

## ✅ Success Checklist

After running `python run.py`:

- [ ] Terminal shows "Running on http://127.0.0.1:5000"
- [ ] Browser opens http://localhost:5000
- [ ] See home page with navigation
- [ ] Can click "Register" button
- [ ] Registration form appears
- [ ] Can create account
- [ ] Can login with credentials
- [ ] See dashboard after login

**All checked? You're ready! 🎉**

---

## 🚀 What's Working

✅ **User Registration** - Create accounts  
✅ **User Login** - Secure authentication  
✅ **Password Hashing** - Security  
✅ **Sessions** - Stay logged in  
✅ **Role-Based Access** - Different dashboards  
✅ **Database** - Store users  
✅ **Responsive Design** - Works on mobile  
✅ **Bootstrap UI** - Professional look  
✅ **Flash Messages** - User feedback  

---

## 💡 Pro Tips

1. **Test with multiple accounts** - Register as Customer, Restaurant, Delivery
2. **Keep terminal open** - Don't close it while testing
3. **Use Chrome DevTools** - Press F12 to debug
4. **Check database** - Look in `instance/food_delivery.db`
5. **Logout to test** - Click logout to test different users

---

## 🎓 Learn More

Want to understand how it works?

1. **Routes** - Check `app/routes.py` for login/register logic
2. **Templates** - Look at HTML files in `templates/`
3. **Models** - See database structure in `app/models.py`
4. **Styles** - Customize in `static/css/style.css`

---

## 📞 Need Help?

**Problem solving order:**
1. ✅ Read error message carefully
2. ✅ Check "Quick Fixes" section above
3. ✅ Restart the server (Ctrl+C then `python run.py`)
4. ✅ Delete database: `rm instance/food_delivery.db`
5. ✅ Reinstall: `pip install -r requirements.txt`

---

## 🎉 You're All Set!

Your food delivery platform is ready with:
- ✅ Working login system
- ✅ User registration
- ✅ Multiple dashboards
- ✅ Database storage
- ✅ Professional UI

**Start testing now! 🍕🚀**

---

### Quick Command Reference

```bash
# Start server
python run.py

# Stop server
Ctrl + C

# Activate virtual environment
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Deactivate virtual environment
deactivate
```

---

**Ready? Run these 3 commands and you're live:**

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python run.py
```

Then open: **http://localhost:5000** 🎯
