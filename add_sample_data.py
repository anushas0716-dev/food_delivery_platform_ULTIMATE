#!/usr/bin/env python3
"""
Add Sample Data - Food Delivery Platform
This script adds sample restaurants and menu items to your database
"""

from app.factory import create_app
from app.extensions import db
from app.models import Restaurant, MenuItem

app = create_app()

with app.app_context():
    print("=" * 60)
    print("Adding Sample Restaurants and Menu Items")
    print("=" * 60)
    print()
    
    # Check if restaurants already exist
    existing_count = Restaurant.query.count()
    if existing_count > 0:
        print(f"⚠️  Found {existing_count} existing restaurants.")
        response = input("Do you want to add more? (y/n): ")
        if response.lower() != 'y':
            print("Cancelled. Exiting...")
            exit(0)
    
    # Restaurant 1: Pizza Paradise
    print("Adding Pizza Paradise...")
    pizza_paradise = Restaurant(
        name='Pizza Paradise',
        description='Authentic Italian pizzas made with fresh ingredients',
        cuisine_type='Italian',
        address='123 Main Street, Downtown',
        phone='1234567890',
        image_url='https://images.unsplash.com/photo-1513104890138-7c749659a591?w=400&h=200&fit=crop',
        rating=4.5,
        is_open=True,
        approved=True
    )
    db.session.add(pizza_paradise)
    db.session.flush()
    
    # Add menu items for Pizza Paradise
    menu_items_pizza = [
        MenuItem(name='Margherita Pizza', description='Classic pizza with tomato sauce, mozzarella, and basil', 
                price=299, category='Main Course', is_vegetarian=True, is_available=True, restaurant_id=pizza_paradise.id),
        MenuItem(name='Pepperoni Pizza', description='Loaded with pepperoni and extra cheese', 
                price=399, category='Main Course', is_available=True, restaurant_id=pizza_paradise.id),
        MenuItem(name='Veggie Supreme', description='Bell peppers, onions, mushrooms, olives, and tomatoes', 
                price=349, category='Main Course', is_vegetarian=True, is_available=True, restaurant_id=pizza_paradise.id),
        MenuItem(name='Garlic Bread', description='Freshly baked bread with garlic butter', 
                price=99, category='Starter', is_vegetarian=True, is_available=True, restaurant_id=pizza_paradise.id),
        MenuItem(name='Tiramisu', description='Classic Italian dessert', 
                price=149, category='Dessert', is_vegetarian=True, is_available=True, restaurant_id=pizza_paradise.id),
    ]
    for item in menu_items_pizza:
        db.session.add(item)
    
    # Restaurant 2: Burger House
    print("Adding Burger House...")
    burger_house = Restaurant(
        name='Burger House',
        description='Juicy burgers and crispy fries',
        cuisine_type='American',
        address='456 Oak Avenue, City Center',
        phone='2345678901',
        image_url='https://images.unsplash.com/photo-1571091718767-18b5b1457add?w=400&h=200&fit=crop',
        rating=4.3,
        is_open=True,
        approved=True
    )
    db.session.add(burger_house)
    db.session.flush()
    
    # Add menu items for Burger House
    menu_items_burger = [
        MenuItem(name='Classic Burger', description='Beef patty with lettuce, tomato, and our special sauce', 
                price=249, category='Main Course', is_available=True, restaurant_id=burger_house.id),
        MenuItem(name='Cheese Burger', description='Double cheese with beef patty', 
                price=299, category='Main Course', is_available=True, restaurant_id=burger_house.id),
        MenuItem(name='Veggie Burger', description='Plant-based patty with fresh veggies', 
                price=229, category='Main Course', is_vegetarian=True, is_available=True, restaurant_id=burger_house.id),
        MenuItem(name='French Fries', description='Crispy golden fries', 
                price=99, category='Starter', is_vegetarian=True, is_available=True, restaurant_id=burger_house.id),
        MenuItem(name='Chocolate Shake', description='Thick and creamy chocolate milkshake', 
                price=129, category='Beverage', is_vegetarian=True, is_available=True, restaurant_id=burger_house.id),
    ]
    for item in menu_items_burger:
        db.session.add(item)
    
    # Restaurant 3: Spice Kitchen
    print("Adding Spice Kitchen...")
    spice_kitchen = Restaurant(
        name='Spice Kitchen',
        description='Authentic Indian cuisine with traditional flavors',
        cuisine_type='Indian',
        address='789 Spice Lane, Garden District',
        phone='3456789012',
        image_url='https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=400&h=200&fit=crop',
        rating=4.6,
        is_open=True,
        approved=True
    )
    db.session.add(spice_kitchen)
    db.session.flush()
    
    # Add menu items for Spice Kitchen
    menu_items_indian = [
        MenuItem(name='Butter Chicken', description='Tender chicken in rich tomato gravy', 
                price=349, category='Main Course', is_available=True, restaurant_id=spice_kitchen.id),
        MenuItem(name='Paneer Tikka Masala', description='Cottage cheese in spiced gravy', 
                price=299, category='Main Course', is_vegetarian=True, is_available=True, restaurant_id=spice_kitchen.id),
        MenuItem(name='Biryani', description='Aromatic basmati rice with spices', 
                price=279, category='Main Course', is_available=True, restaurant_id=spice_kitchen.id),
        MenuItem(name='Samosa', description='Crispy pastry filled with spiced potatoes', 
                price=49, category='Starter', is_vegetarian=True, is_available=True, restaurant_id=spice_kitchen.id),
        MenuItem(name='Gulab Jamun', description='Sweet milk dumplings in sugar syrup', 
                price=89, category='Dessert', is_vegetarian=True, is_available=True, restaurant_id=spice_kitchen.id),
    ]
    for item in menu_items_indian:
        db.session.add(item)
    
    # Restaurant 4: Sushi Express
    print("Adding Sushi Express...")
    sushi_express = Restaurant(
        name='Sushi Express',
        description='Fresh sushi and Japanese delicacies',
        cuisine_type='Japanese',
        address='321 Ocean Drive, Bay Area',
        phone='4567890123',
        image_url='https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=400&h=200&fit=crop',
        rating=4.7,
        is_open=True,
        approved=True
    )
    db.session.add(sushi_express)
    db.session.flush()
    
    # Add menu items for Sushi Express
    menu_items_sushi = [
        MenuItem(name='California Roll', description='Crab, avocado, and cucumber', 
                price=399, category='Main Course', is_available=True, restaurant_id=sushi_express.id),
        MenuItem(name='Salmon Nigiri', description='Fresh salmon on rice', 
                price=449, category='Main Course', is_available=True, restaurant_id=sushi_express.id),
        MenuItem(name='Vegetable Tempura', description='Crispy fried vegetables', 
                price=249, category='Starter', is_vegetarian=True, is_available=True, restaurant_id=sushi_express.id),
        MenuItem(name='Miso Soup', description='Traditional Japanese soup', 
                price=99, category='Starter', is_vegetarian=True, is_available=True, restaurant_id=sushi_express.id),
        MenuItem(name='Green Tea Ice Cream', description='Authentic matcha flavored dessert', 
                price=129, category='Dessert', is_vegetarian=True, is_available=True, restaurant_id=sushi_express.id),
    ]
    for item in menu_items_sushi:
        db.session.add(item)
    
    # Restaurant 5: Taco Fiesta
    print("Adding Taco Fiesta...")
    taco_fiesta = Restaurant(
        name='Taco Fiesta',
        description='Authentic Mexican street food',
        cuisine_type='Mexican',
        address='567 Salsa Street, West End',
        phone='5678901234',
        image_url='https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=400&h=200&fit=crop',
        rating=4.4,
        is_open=True,
        approved=True
    )
    db.session.add(taco_fiesta)
    db.session.flush()
    
    # Add menu items for Taco Fiesta
    menu_items_mexican = [
        MenuItem(name='Beef Tacos', description='Seasoned beef in soft tortillas', 
                price=199, category='Main Course', is_available=True, restaurant_id=taco_fiesta.id),
        MenuItem(name='Chicken Burrito', description='Wrapped tortilla with chicken and beans', 
                price=249, category='Main Course', is_available=True, restaurant_id=taco_fiesta.id),
        MenuItem(name='Veggie Quesadilla', description='Cheese and vegetables in grilled tortilla', 
                price=229, category='Main Course', is_vegetarian=True, is_available=True, restaurant_id=taco_fiesta.id),
        MenuItem(name='Nachos', description='Crispy chips with cheese and salsa', 
                price=149, category='Starter', is_vegetarian=True, is_available=True, restaurant_id=taco_fiesta.id),
        MenuItem(name='Churros', description='Fried dough with cinnamon sugar', 
                price=99, category='Dessert', is_vegetarian=True, is_available=True, restaurant_id=taco_fiesta.id),
    ]
    for item in menu_items_mexican:
        db.session.add(item)
    
    # Restaurant 6: Thai Orchid
    print("Adding Thai Orchid...")
    thai_orchid = Restaurant(
        name='Thai Orchid',
        description='Exotic Thai flavors and curries',
        cuisine_type='Thai',
        address='890 Lotus Lane, East Side',
        phone='6789012345',
        image_url='https://images.unsplash.com/photo-1559314809-0d155014e29e?w=400&h=200&fit=crop',
        rating=4.5,
        is_open=True,
        approved=True
    )
    db.session.add(thai_orchid)
    db.session.flush()
    
    # Add menu items for Thai Orchid
    menu_items_thai = [
        MenuItem(name='Pad Thai', description='Stir-fried rice noodles with peanuts', 
                price=279, category='Main Course', is_available=True, restaurant_id=thai_orchid.id),
        MenuItem(name='Green Curry', description='Spicy coconut curry with vegetables', 
                price=299, category='Main Course', is_vegetarian=True, is_available=True, restaurant_id=thai_orchid.id),
        MenuItem(name='Tom Yum Soup', description='Hot and sour Thai soup', 
                price=179, category='Starter', is_available=True, restaurant_id=thai_orchid.id),
        MenuItem(name='Spring Rolls', description='Fresh vegetables in rice paper', 
                price=129, category='Starter', is_vegetarian=True, is_available=True, restaurant_id=thai_orchid.id),
        MenuItem(name='Mango Sticky Rice', description='Sweet dessert with fresh mango', 
                price=149, category='Dessert', is_vegetarian=True, is_available=True, restaurant_id=thai_orchid.id),
    ]
    for item in menu_items_thai:
        db.session.add(item)
    
    # Commit all changes
    db.session.commit()
    
    print()
    print("=" * 60)
    print("✅ Sample Data Added Successfully!")
    print("=" * 60)
    print()
    print("📊 Summary:")
    print(f"   • Restaurants added: 6")
    print(f"   • Menu items added: 30")
    print()
    print("🎉 You can now:")
    print("   1. Browse restaurants at: http://127.0.0.1:5000/restaurants")
    print("   2. Search for specific cuisines")
    print("   3. View restaurant menus")
    print("   4. Add restaurants to favorites")
    print()
    print("=" * 60)
