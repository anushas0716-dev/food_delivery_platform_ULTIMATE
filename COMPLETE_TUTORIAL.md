# 🎯 COMPLETE Step-by-Step Tutorial - Food Delivery Platform

## 📌 Quick Overview
This tutorial will guide you through running the complete Food Delivery Platform with login pages, register pages, and dashboards for all user types.

---

## 🚀 PART 1: Installation (5 Minutes)

### Step 1.1: Extract the ZIP File

1. **Locate the downloaded ZIP file:** `online_food_delivery_platform.zip`
2. **Right-click** on the file
3. **Select "Extract All"** or "Extract Here"
4. **Open the extracted folder**

You should see these files:
```
online_food_delivery_platform/
├── app/                    ← Python application code
├── templates/              ← HTML pages
├── static/                 ← CSS, JavaScript, Images
├── run.py                  ← Main file to start server
├── requirements.txt        ← Dependencies list
└── README.md              ← Documentation
```

### Step 1.2: Open Terminal/Command Prompt

**For Windows:**
- Press `Windows + R`
- Type `cmd` and press Enter
- Navigate to project folder:
  ```cmd
  cd C:\path\to\online_food_delivery_platform
  ```

**For Mac/Linux:**
- Open Terminal
- Navigate to project folder:
  ```bash
  cd /path/to/online_food_delivery_platform
  ```

### Step 1.3: Create Virtual Environment

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

✅ **Success indicator:** Your prompt should now show `(venv)` at the beginning

### Step 1.4: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask (web framework)
- Flask-SQLAlchemy (database)
- Flask-Migrate (database migrations)
- Flask-JWT-Extended (authentication)
- Werkzeug (password security)

⏱️ **Takes about 1-2 minutes**

---

## 🎮 PART 2: Running the Application (2 Minutes)

### Step 2.1: Start the Server

Simply run:
```bash
python run.py
```

**You should see:**
```
 * Serving Flask app 'app.factory'
 * Debug mode: on
WARNING: This is a development server.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

🎉 **Congratulations! Your server is running!**

### Step 2.2: Open Your Browser

Open any web browser (Chrome, Firefox, Safari) and go to:
```
http://localhost:5000
```
or
```
http://127.0.0.1:5000
```

---

## 🌐 PART 3: Using the Platform (10 Minutes)

### 🏠 Home Page (Landing Page)

**What you'll see:**
- Navigation bar with "Login" and "Register" buttons
- Hero section with food images
- "Why Choose Us?" section with features
- "How It Works" steps
- Call-to-action button

**What to do:**
- Click on **"Register"** button in the navigation bar

---

### 📝 Registration Page

**URL:** `http://localhost:5000/register`

**What you'll see:**
A registration form with these fields:

1. **Full Name** - Your full name
2. **Email Address** - Your email (can be fake for testing)
3. **Phone Number** - Your phone (e.g., 1234567890)
4. **I want to register as:** - Dropdown with options:
   - Customer (default) - To order food
   - Restaurant Owner - To sell food
   - Delivery Partner - To deliver orders
5. **Password** - Create a password (min 6 characters)
6. **Confirm Password** - Type password again
7. **Terms and Conditions** - Checkbox

**Example Registration:**
```
Full Name: John Doe
Email: john@example.com
Phone: 9876543210
Role: Customer
Password: test123
Confirm Password: test123
✓ I agree to the Terms and Conditions
```

**Click "Create Account"**

✅ **Success Message:** "Registration successful! Please login."

You'll be redirected to the **Login Page**

---

### 🔐 Login Page

**URL:** `http://localhost:5000/login`

**What you'll see:**
A login form with:
- Email Address field
- Password field
- Remember me checkbox
- "Forgot Password?" link
- Login button
- "Don't have an account? Register Now" link

**Enter your credentials:**
```
Email: john@example.com
Password: test123
```

**Click "Login"**

✅ **Success!** You'll see: "Welcome back, John Doe!"

**You'll be redirected based on your role:**

---

### 👤 Customer Dashboard

**URL:** `http://localhost:5000/dashboard/customer`

**What you'll see:**

**Top Section - Statistics:**
- Total Orders: 24
- Completed: 20
- In Progress: 4

**Recent Orders Table:**
```
Order ID  | Restaurant      | Items   | Total | Status    | Action
#ORD001   | Pizza Paradise  | 2 items | ₹599  | In Transit| [Track]
#ORD002   | Burger King     | 3 items | ₹450  | Delivered | [Reorder]
```

**Popular Restaurants:**
- Pizza Paradise (★★★★☆ 4.2)
- Burger House (★★★★★ 4.5)
- Spice Kitchen (★★★★☆ 4.0)

**Sidebar Menu:**
- My Orders
- Browse Restaurants
- Favorites
- Addresses
- Profile

**Features:**
- Order tracking
- Restaurant browsing
- View favorites
- Manage delivery addresses
- Update profile

---

### 🏪 Restaurant Dashboard

**To access:** Register with role "Restaurant Owner"

**URL:** `http://localhost:5000/dashboard/restaurant`

**What you'll see:**

**Statistics:**
- New Orders: 8
- Completed: 45
- Revenue: ₹12,500
- Rating: 4.5★

**Pending Orders:**
```
Order   | Customer  | Items   | Total | Action
#ORD101 | John Doe  | 2 items | ₹599  | [Accept] [Reject]
```

**Sidebar Menu:**
- Orders
- Menu Management
- Analytics
- Restaurant Profile

**Features:**
- Accept/reject orders
- Update order status
- Manage menu items
- View analytics
- Update restaurant info

---

### 🚚 Delivery Partner Dashboard

**To access:** Register with role "Delivery Partner"

**URL:** `http://localhost:5000/dashboard/delivery`

**What you'll see:**

**Statistics:**
- Today's Deliveries: 12
- Earnings Today: ₹980
- Active Orders: 2
- Rating: 4.8★

**Available Orders:**
```
Order #1234
Pizza Paradise → 2.5 km away
Earnings: ₹80
[Accept]
```

**Active Deliveries:**
```
Pick up Order #5678 from Burger House
[Picked Up]
```

**Sidebar Menu:**
- Available Orders
- Active Deliveries
- History
- Earnings

**Features:**
- Accept delivery orders
- Update pickup status
- Mark as delivered
- Track earnings

---

### 👨‍💼 Admin Dashboard

**Note:** Admin role requires manual database update

**URL:** `http://localhost:5000/dashboard/admin`

**What you'll see:**

**Statistics:**
- Total Users: 1,245
- Restaurants: 89
- Orders Today: 156
- Revenue: ₹45,890

**Pending Approvals:**
```
New Restaurant: Tasty Bites
[Approve]
```

**Recent Activity:**
- New user registered
- Order #1234 completed

**Sidebar Menu:**
- Overview
- Users
- Restaurants
- Orders
- Reports

**Features:**
- Approve/reject restaurants
- Manage users
- Block/unblock accounts
- View all orders
- Generate reports

---

## 🔄 PART 4: Testing Different User Roles

### Test Scenario 1: Customer Journey

1. **Register as Customer**
   ```
   Name: Customer Test
   Email: customer@test.com
   Phone: 1111111111
   Role: Customer
   Password: customer123
   ```

2. **Login**
   - Use email: customer@test.com
   - Password: customer123

3. **Explore Dashboard**
   - View orders
   - Browse restaurants
   - Check order history

### Test Scenario 2: Restaurant Owner Journey

1. **Register as Restaurant Owner**
   ```
   Name: Restaurant Owner
   Email: restaurant@test.com
   Phone: 2222222222
   Role: Restaurant Owner
   Password: restaurant123
   ```

2. **Login**
   - Use email: restaurant@test.com
   - Password: restaurant123

3. **Explore Dashboard**
   - View pending orders
   - Accept/reject orders
   - Manage menu

### Test Scenario 3: Delivery Partner Journey

1. **Register as Delivery Partner**
   ```
   Name: Delivery Person
   Email: delivery@test.com
   Phone: 3333333333
   Role: Delivery Partner
   Password: delivery123
   ```

2. **Login**
   - Use email: delivery@test.com
   - Password: delivery123

3. **Explore Dashboard**
   - View available orders
   - Accept delivery tasks
   - Update status

---

## 📱 PART 5: Key Features Explained

### 🔐 Authentication System

**Security Features:**
- Passwords are hashed (not stored as plain text)
- Session-based login
- Automatic logout on browser close
- Flash messages for feedback

**How it works:**
1. User enters email and password
2. System checks if user exists
3. Password is verified against hash
4. Session is created
5. User is redirected to appropriate dashboard

### 🎭 Role-Based Access

**System has 4 user roles:**

1. **Customer** 
   - Can: Order food, track orders, rate restaurants
   - Cannot: Manage restaurants, deliver orders

2. **Restaurant Owner**
   - Can: Manage menu, accept orders, view analytics
   - Cannot: Order food, deliver orders

3. **Delivery Partner**
   - Can: Accept deliveries, update status, view earnings
   - Cannot: Manage restaurants, order food

4. **Admin**
   - Can: Everything - manage all users, restaurants, orders
   - Full system access

### 📊 Dashboard Features

**All dashboards include:**
- Statistics cards (colorful boxes with numbers)
- Data tables (organized information)
- Action buttons (Accept, Reject, Track, etc.)
- Sidebar navigation
- User info in top navbar

---

## 🛠️ PART 6: Troubleshooting

### Problem 1: "Module not found" error

**Solution:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Problem 2: "Address already in use" (Port 5000 busy)

**Solution Option 1 - Kill the process:**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F

# Mac/Linux
lsof -ti:5000 | xargs kill -9
```

**Solution Option 2 - Use different port:**
Edit `run.py` and change:
```python
if __name__ == "__main__":
    app.run(port=8000, debug=True)  # Changed from 5000 to 8000
```
Then access at: `http://localhost:8000`

### Problem 3: Can't login after registration

**Check:**
1. Did you use the same email you registered with?
2. Is your password correct?
3. Did you see "Registration successful" message?

**Solution:**
- Try registering again with a different email
- Make sure passwords match during registration

### Problem 4: Database errors

**Solution:**
```bash
# Delete database file
rm instance/food_delivery.db  # Mac/Linux
del instance\food_delivery.db  # Windows

# Restart application
python run.py
```

### Problem 5: Pages not loading properly

**Solution:**
1. **Clear browser cache:**
   - Press Ctrl+Shift+Delete (Windows)
   - Press Cmd+Shift+Delete (Mac)
   - Check "Cached images and files"
   - Click "Clear data"

2. **Try different browser**

3. **Check if server is running:**
   - Look for "Running on http://127.0.0.1:5000" in terminal

---

## 🎯 PART 7: Common Tasks

### Task 1: Create Multiple User Accounts

You can register unlimited users with different roles:

```
Customer 1:
Email: customer1@test.com
Password: test123

Customer 2:
Email: customer2@test.com
Password: test123

Restaurant Owner:
Email: restaurant1@test.com
Password: test123

Delivery Partner:
Email: delivery1@test.com
Password: test123
```

### Task 2: Switch Between Users

1. **Logout:** Click "Logout" in top navigation
2. **Login:** Use different email/password
3. **See different dashboard** based on role

### Task 3: View Database

**Using DB Browser for SQLite (optional):**
1. Download: https://sqlitebrowser.org/
2. Open `instance/food_delivery.db`
3. See all users, orders, etc.

### Task 4: Stop the Server

**Press:** `Ctrl + C` in the terminal

---

## 📝 PART 8: Project Structure Explained

```
online_food_delivery_platform/
│
├── app/                           ← Main application code
│   ├── __init__.py               ← App initialization
│   ├── config.py                 ← Configuration settings
│   ├── extensions.py             ← Flask extensions (database, etc.)
│   ├── factory.py                ← App factory (creates Flask app)
│   ├── models.py                 ← Database models (User, Order, etc.)
│   └── routes.py                 ← URL routes and logic
│
├── templates/                     ← HTML pages
│   ├── base.html                 ← Base template (header, footer)
│   ├── index.html                ← Home page
│   ├── login.html                ← Login page
│   ├── register.html             ← Register page
│   ├── customer_dashboard.html   ← Customer dashboard
│   ├── restaurant_dashboard.html ← Restaurant dashboard
│   ├── delivery_dashboard.html   ← Delivery dashboard
│   └── admin_dashboard.html      ← Admin dashboard
│
├── static/                        ← Static files
│   ├── css/
│   │   └── style.css             ← Custom styles
│   └── js/
│       └── main.js               ← JavaScript functions
│
├── instance/                      ← Created automatically
│   └── food_delivery.db          ← SQLite database (created on first run)
│
├── run.py                         ← Main entry point (START HERE)
├── requirements.txt               ← Python dependencies
└── README.md                      ← Documentation
```

---

## 🔍 PART 9: Understanding the Code

### How Login Works (Simplified)

**File: `app/routes.py`**

```python
@web.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 1. Get email and password from form
        email = request.form.get('email')
        password = request.form.get('password')
        
        # 2. Find user in database
        user = User.query.filter_by(email=email).first()
        
        # 3. Check if user exists and password matches
        if user and check_password_hash(user.password, password):
            # 4. Create session (remember user is logged in)
            session['user_id'] = user.id
            session['user_name'] = user.name
            
            # 5. Redirect to appropriate dashboard
            return redirect(url_for('web.customer_dashboard'))
```

### How Registration Works

```python
@web.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # 1. Get form data
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # 2. Hash password (make it secure)
        hashed_password = generate_password_hash(password)
        
        # 3. Create new user
        new_user = User(
            name=name,
            email=email,
            password=hashed_password
        )
        
        # 4. Save to database
        db.session.add(new_user)
        db.session.commit()
        
        # 5. Redirect to login
        return redirect(url_for('web.login'))
```

---

## 🎓 PART 10: What You've Learned

After completing this tutorial, you now have:

✅ A working food delivery platform  
✅ User registration system  
✅ User login/authentication  
✅ Role-based dashboards  
✅ Database integration  
✅ Session management  
✅ Professional UI with Bootstrap  

---

## 🚀 Next Steps

### For Learning:
1. Modify the HTML pages in `templates/`
2. Add new routes in `app/routes.py`
3. Create new database models in `app/models.py`
4. Customize CSS in `static/css/style.css`

### For Production:
1. Use PostgreSQL instead of SQLite
2. Add email verification
3. Implement actual payment gateway
4. Add SMS/OTP verification
5. Deploy to cloud (AWS, Heroku, etc.)

---

## 📞 Support

**Having issues?**
1. Check the Troubleshooting section (Part 6)
2. Restart the server
3. Delete database and restart
4. Reinstall dependencies

---

## 🎉 Congratulations!

You've successfully set up and explored the complete Food Delivery Platform!

**Summary of what works:**
- ✅ Home page with beautiful UI
- ✅ Registration for 3 user types
- ✅ Secure login system
- ✅ 4 different dashboards
- ✅ Session management
- ✅ Database storage
- ✅ Responsive design

Enjoy your food delivery platform! 🍕🚀
