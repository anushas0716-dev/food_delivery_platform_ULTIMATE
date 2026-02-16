from flask import Blueprint, jsonify, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db
from app.models import User, Restaurant, MenuItem, Order, OrderItem, Address, Favorite
from functools import wraps
from datetime import datetime
import random
import string

api = Blueprint("api", __name__)
web = Blueprint("web", __name__)

# Decorator for login required
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page.', 'warning')
            return redirect(url_for('web.login'))
        return f(*args, **kwargs)
    return decorated_function

# Helper function to generate order number
def generate_order_number():
    return 'ORD' + ''.join(random.choices(string.digits, k=6))

# ==================== WEB ROUTES ====================

@web.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@web.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['user_name'] = user.name
            session['user_role'] = user.role
            flash(f'Welcome back, {user.name}!', 'success')
            
            # Redirect based on role
            if user.role == 'admin':
                return redirect(url_for('web.admin_dashboard'))
            elif user.role == 'restaurant':
                return redirect(url_for('web.restaurant_dashboard'))
            elif user.role == 'delivery':
                return redirect(url_for('web.delivery_dashboard'))
            else:
                return redirect(url_for('web.customer_dashboard'))
        else:
            flash('Invalid email or password!', 'danger')
    
    return render_template('login.html')

@web.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page"""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        role = request.form.get('role', 'customer')
        phone = request.form.get('phone')
        
        # Validation
        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return render_template('register.html')
        
        # Check if user exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('Email already registered!', 'danger')
            return render_template('register.html')
        
        # Create new user
        hashed_password = generate_password_hash(password)
        new_user = User(
            name=name,
            email=email,
            password=hashed_password,
            phone=phone,
            role=role
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('web.login'))
    
    return render_template('register.html')

@web.route('/logout')
def logout():
    """Logout"""
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('web.index'))

# ==================== DASHBOARD ROUTES ====================

@web.route('/dashboard/customer')
@login_required
def customer_dashboard():
    """Customer dashboard"""
    user_id = session.get('user_id')
    
    # Get user's orders
    orders = Order.query.filter_by(customer_id=user_id).order_by(Order.created_at.desc()).limit(10).all()
    
    # Get statistics
    total_orders = Order.query.filter_by(customer_id=user_id).count()
    completed_orders = Order.query.filter_by(customer_id=user_id, status='delivered').count()
    in_progress_orders = Order.query.filter_by(customer_id=user_id).filter(
        Order.status.in_(['confirmed', 'preparing', 'ready', 'out_for_delivery'])
    ).count()
    
    # Get popular restaurants
    restaurants = Restaurant.query.filter_by(approved=True, is_open=True).limit(6).all()
    
    # Get user's favorites
    favorites = Favorite.query.filter_by(user_id=user_id).all()
    favorite_restaurant_ids = [f.restaurant_id for f in favorites]
    
    return render_template('customer_dashboard.html',
                         orders=orders,
                         total_orders=total_orders,
                         completed_orders=completed_orders,
                         in_progress_orders=in_progress_orders,
                         restaurants=restaurants,
                         favorite_restaurant_ids=favorite_restaurant_ids)

@web.route('/dashboard/restaurant')
@login_required
def restaurant_dashboard():
    """Restaurant dashboard"""
    return render_template('restaurant_dashboard.html')

@web.route('/dashboard/delivery')
@login_required
def delivery_dashboard():
    """Delivery partner dashboard"""
    return render_template('delivery_dashboard.html')

@web.route('/dashboard/admin')
@login_required
def admin_dashboard():
    """Admin dashboard"""
    if session.get('user_role') != 'admin':
        flash('Access denied!', 'danger')
        return redirect(url_for('web.customer_dashboard'))
    return render_template('admin_dashboard.html')

# ==================== RESTAURANT ROUTES ====================

@web.route('/restaurants')
@login_required
def browse_restaurants():
    """Browse all restaurants"""
    search = request.args.get('search', '')
    cuisine = request.args.get('cuisine', '')
    
    query = Restaurant.query.filter_by(approved=True, is_open=True)
    
    if search:
        query = query.filter(Restaurant.name.ilike(f'%{search}%'))
    if cuisine:
        query = query.filter_by(cuisine_type=cuisine)
    
    restaurants = query.all()
    
    # Get unique cuisines for filter
    cuisines = db.session.query(Restaurant.cuisine_type).distinct().all()
    cuisines = [c[0] for c in cuisines if c[0]]
    
    return render_template('restaurants.html', 
                         restaurants=restaurants, 
                         cuisines=cuisines,
                         selected_cuisine=cuisine)

@web.route('/restaurant/<int:id>')
@login_required
def restaurant_detail(id):
    """Restaurant detail and menu"""
    restaurant = Restaurant.query.get_or_404(id)
    menu_items = MenuItem.query.filter_by(restaurant_id=id, is_available=True).all()
    
    # Check if favorited
    user_id = session.get('user_id')
    is_favorite = Favorite.query.filter_by(user_id=user_id, restaurant_id=id).first() is not None
    
    return render_template('restaurant_detail.html', 
                         restaurant=restaurant, 
                         menu_items=menu_items,
                         is_favorite=is_favorite)

# ==================== ORDER ROUTES ====================

@web.route('/order/track/<int:order_id>')
@login_required
def track_order(order_id):
    """Track order status"""
    order = Order.query.get_or_404(order_id)
    
    # Verify user owns this order
    if order.customer_id != session.get('user_id'):
        flash('Access denied!', 'danger')
        return redirect(url_for('web.customer_dashboard'))
    
    return render_template('track_order.html', order=order)

@web.route('/orders')
@login_required
def my_orders():
    """View all orders"""
    user_id = session.get('user_id')
    status_filter = request.args.get('status', '')
    
    query = Order.query.filter_by(customer_id=user_id)
    
    if status_filter:
        query = query.filter_by(status=status_filter)
    
    orders = query.order_by(Order.created_at.desc()).all()
    
    return render_template('my_orders.html', orders=orders, status_filter=status_filter)

# ==================== ADDRESS ROUTES ====================

@web.route('/addresses')
@login_required
def my_addresses():
    """View all addresses"""
    user_id = session.get('user_id')
    addresses = Address.query.filter_by(user_id=user_id).all()
    return render_template('addresses.html', addresses=addresses)

@web.route('/address/add', methods=['GET', 'POST'])
@login_required
def add_address():
    """Add new address"""
    if request.method == 'POST':
        user_id = session.get('user_id')
        
        # If this is set as default, unset others
        is_default = request.form.get('is_default') == 'on'
        if is_default:
            Address.query.filter_by(user_id=user_id, is_default=True).update({'is_default': False})
        
        address = Address(
            user_id=user_id,
            label=request.form.get('label'),
            address_line1=request.form.get('address_line1'),
            address_line2=request.form.get('address_line2'),
            city=request.form.get('city'),
            state=request.form.get('state'),
            pincode=request.form.get('pincode'),
            landmark=request.form.get('landmark'),
            phone=request.form.get('phone'),
            is_default=is_default
        )
        
        db.session.add(address)
        db.session.commit()
        
        flash('Address added successfully!', 'success')
        return redirect(url_for('web.my_addresses'))
    
    return render_template('add_address.html')

@web.route('/address/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_address(id):
    """Edit address"""
    address = Address.query.get_or_404(id)
    
    # Verify ownership
    if address.user_id != session.get('user_id'):
        flash('Access denied!', 'danger')
        return redirect(url_for('web.my_addresses'))
    
    if request.method == 'POST':
        is_default = request.form.get('is_default') == 'on'
        if is_default and not address.is_default:
            Address.query.filter_by(user_id=address.user_id, is_default=True).update({'is_default': False})
        
        address.label = request.form.get('label')
        address.address_line1 = request.form.get('address_line1')
        address.address_line2 = request.form.get('address_line2')
        address.city = request.form.get('city')
        address.state = request.form.get('state')
        address.pincode = request.form.get('pincode')
        address.landmark = request.form.get('landmark')
        address.phone = request.form.get('phone')
        address.is_default = is_default
        
        db.session.commit()
        
        flash('Address updated successfully!', 'success')
        return redirect(url_for('web.my_addresses'))
    
    return render_template('edit_address.html', address=address)

@web.route('/address/delete/<int:id>', methods=['POST'])
@login_required
def delete_address(id):
    """Delete address"""
    address = Address.query.get_or_404(id)
    
    # Verify ownership
    if address.user_id != session.get('user_id'):
        flash('Access denied!', 'danger')
        return redirect(url_for('web.my_addresses'))
    
    db.session.delete(address)
    db.session.commit()
    
    flash('Address deleted successfully!', 'success')
    return redirect(url_for('web.my_addresses'))

# ==================== PROFILE ROUTES ====================

@web.route('/profile')
@login_required
def my_profile():
    """View profile"""
    user_id = session.get('user_id')
    user = User.query.get_or_404(user_id)
    return render_template('profile.html', user=user)

@web.route('/profile/edit', methods=['GET', 'POST'])
@login_required
def edit_profile():
    """Edit profile"""
    user_id = session.get('user_id')
    user = User.query.get_or_404(user_id)
    
    if request.method == 'POST':
        user.name = request.form.get('name')
        user.phone = request.form.get('phone')
        
        # Update password if provided
        new_password = request.form.get('new_password')
        if new_password:
            confirm_password = request.form.get('confirm_password')
            if new_password != confirm_password:
                flash('Passwords do not match!', 'danger')
                return render_template('edit_profile.html', user=user)
            user.password = generate_password_hash(new_password)
        
        db.session.commit()
        session['user_name'] = user.name
        
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('web.my_profile'))
    
    return render_template('edit_profile.html', user=user)

# ==================== FAVORITE ROUTES ====================

@web.route('/favorite/toggle/<int:restaurant_id>', methods=['POST'])
@login_required
def toggle_favorite(restaurant_id):
    """Add or remove from favorites"""
    user_id = session.get('user_id')
    
    favorite = Favorite.query.filter_by(user_id=user_id, restaurant_id=restaurant_id).first()
    
    if favorite:
        db.session.delete(favorite)
        db.session.commit()
        return jsonify({'status': 'removed', 'message': 'Removed from favorites'})
    else:
        favorite = Favorite(user_id=user_id, restaurant_id=restaurant_id)
        db.session.add(favorite)
        db.session.commit()
        return jsonify({'status': 'added', 'message': 'Added to favorites'})

@web.route('/favorites')
@login_required
def my_favorites():
    """View favorite restaurants"""
    user_id = session.get('user_id')
    favorites = Favorite.query.filter_by(user_id=user_id).all()
    return render_template('favorites.html', favorites=favorites)

# ==================== API ROUTES ====================

@api.route("/health")
def health():
    return jsonify({"status": "ok"})

@api.route("/users")
def users():
    """Get all users (API)"""
    users = User.query.all()
    return jsonify([{
        'id': u.id,
        'name': u.name,
        'email': u.email,
        'role': u.role
    } for u in users])

@api.route("/restaurants")
def restaurants_api():
    """Get all restaurants (API)"""
    restaurants = Restaurant.query.filter_by(approved=True).all()
    return jsonify([{
        'id': r.id,
        'name': r.name,
        'cuisine_type': r.cuisine_type,
        'rating': r.rating,
        'is_open': r.is_open
    } for r in restaurants])

@api.route("/orders/<int:user_id>")
def user_orders_api(user_id):
    """Get user orders (API)"""
    orders = Order.query.filter_by(customer_id=user_id).all()
    return jsonify([{
        'id': o.id,
        'order_number': o.order_number,
        'total_amount': o.final_amount,
        'status': o.status,
        'created_at': o.created_at.isoformat()
    } for o in orders])
