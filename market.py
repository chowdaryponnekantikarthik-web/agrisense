import sqlite3
import os

DB_PATH = 'market.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    
    # Create the market_prices table
    cur.execute('''
        CREATE TABLE IF NOT EXISTS market_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            crop_name TEXT NOT NULL,
            price_per_kg REAL NOT NULL,
            market_location TEXT NOT NULL,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Check if table is empty or less than expected
    cur.execute('SELECT COUNT(*) FROM market_prices')
    count = cur.fetchone()[0]
    
    # Force seed if empty or we are scaling up to 150
    if count < 100:
        cur.execute('DELETE FROM market_prices')
        
        initial_data = [
            ('Wheat', 30.50, 'Central Market'), ('Rice', 45.20, 'North Market'), 
            ('Tomato', 20.00, 'Central Market'), ('Potato', 15.00, 'East Yard'), 
            ('Onion', 25.50, 'West Yard'), ('Cotton', 150.00, 'South Market'),
            ('Sugarcane', 5.00, 'South Market'), ('Maize', 22.00, 'North Market'),
            ('Barley', 28.30, 'East Yard'), ('Soybean', 48.00, 'Central Market'),
            ('Sorghum', 21.00, 'West Yard'), ('Millet', 35.50, 'North Market'),
            ('Oats', 40.00, 'South Market'), ('Rye', 38.00, 'East Yard'),
            ('Mustard Seed', 55.00, 'West Yard'), ('Groundnut', 62.00, 'Central Market'),
            ('Sunflower Seed', 70.00, 'North Market'), ('Sesame', 120.00, 'South Market'),
            ('Flaxseed', 85.00, 'East Yard'), ('Castor Seed', 45.00, 'West Yard'),
            ('Safflower', 60.00, 'Central Market'), ('Niger Seed', 50.00, 'North Market'),
            ('Linseed', 90.00, 'South Market'), ('Green Gram', 80.00, 'East Yard'),
            ('Black Gram', 95.00, 'West Yard'), ('Chickpea', 65.00, 'Central Market'),
            ('Pigeon Pea', 75.00, 'North Market'), ('Lentil', 70.00, 'South Market'),
            ('Kidney Bean', 110.00, 'East Yard'), ('Cowpea', 55.00, 'West Yard'),
            ('Moth Bean', 60.00, 'Central Market'), ('Horse Gram', 40.00, 'North Market'),
            ('Pea', 45.00, 'South Market'), ('Tea', 250.00, 'East Yard'),
            ('Coffee', 350.00, 'West Yard'), ('Rubber', 180.00, 'Central Market'),
            ('Jute', 40.00, 'North Market'), ('Tobacco', 120.00, 'South Market'),
            ('Cocoa', 400.00, 'East Yard'), ('Coconut', 30.00, 'West Yard'),
            ('Arecanut', 280.00, 'Central Market'), ('Cashew Nut', 650.00, 'North Market'),
            ('Cardamom', 1200.00, 'South Market'), ('Black Pepper', 450.00, 'East Yard'),
            ('Clove', 800.00, 'West Yard'), ('Cinnamon', 350.00, 'Central Market'),
            ('Nutmeg', 600.00, 'North Market'), ('Mace', 850.00, 'South Market'),
            ('Ginger', 80.00, 'East Yard'), ('Turmeric', 90.00, 'West Yard'),
            ('Garlic', 110.00, 'Central Market'), ('Coriander', 70.00, 'North Market'),
            ('Cumin', 210.00, 'South Market'), ('Fennel', 150.00, 'East Yard'),
            ('Fenugreek', 65.00, 'West Yard'), ('Ajwain', 180.00, 'Central Market'),
            ('Apple', 120.00, 'North Market'), ('Banana', 40.00, 'South Market'),
            ('Mango', 80.00, 'East Yard'), ('Orange', 60.00, 'West Yard'),
            ('Grapes', 90.00, 'Central Market'), ('Pineapple', 50.00, 'North Market'),
            ('Papaya', 35.00, 'South Market'), ('Pomegranate', 140.00, 'East Yard'),
            ('Guava', 45.00, 'West Yard'), ('Watermelon', 20.00, 'Central Market'),
            ('Muskmelon', 30.00, 'North Market'), ('Lemon', 55.00, 'South Market'),
            ('Litchi', 180.00, 'East Yard'), ('Peach', 150.00, 'West Yard'),
            ('Plum', 130.00, 'Central Market'), ('Pear', 110.00, 'North Market'),
            ('Strawberry', 250.00, 'South Market'), ('Kiwi', 300.00, 'East Yard'),
            ('Cherry', 400.00, 'West Yard'), ('Apricot', 200.00, 'Central Market'),
            ('Fig', 280.00, 'North Market'), ('Dates', 150.00, 'South Market'),
            ('Almond', 700.00, 'East Yard'), ('Walnut', 850.00, 'West Yard'),
            ('Pistachio', 950.00, 'Central Market'), ('Cabbage', 25.00, 'North Market'),
            ('Cauliflower', 30.00, 'South Market'), ('Broccoli', 120.00, 'East Yard'),
            ('Spinach', 40.00, 'West Yard'), ('Fenugreek Leaves', 45.00, 'Central Market'),
            ('Coriander Leaves', 60.00, 'North Market'), ('Mint', 50.00, 'South Market'),
            ('Lettuce', 80.00, 'East Yard'), ('Celery', 90.00, 'West Yard'),
            ('Carrot', 35.00, 'Central Market'), ('Radish', 20.00, 'North Market'),
            ('Turnip', 25.00, 'South Market'), ('Beetroot', 40.00, 'East Yard'),
            ('Sweet Potato', 30.00, 'West Yard'), ('Yam', 45.00, 'Central Market'),
            ('Taro', 50.00, 'North Market'), ('Tapioca', 35.00, 'South Market'),
            ('Brinjal', 40.00, 'East Yard'), ('Capsicum', 60.00, 'West Yard'),
            ('Green Chilli', 50.00, 'Central Market'), ('Lady Finger', 45.00, 'North Market'),
            ('Bottle Gourd', 20.00, 'South Market'), ('Bitter Gourd', 35.00, 'East Yard'),
            ('Ridge Gourd', 30.00, 'West Yard'), ('Sponge Gourd', 25.00, 'Central Market'),
            ('Snake Gourd', 35.00, 'North Market'), ('Ash Gourd', 20.00, 'South Market'),
            ('Pumpkin', 15.00, 'East Yard'), ('Cucumber', 30.00, 'West Yard'),
            ('French Beans', 55.00, 'Central Market'), ('Cluster Beans', 45.00, 'North Market'),
            ('Broad Beans', 50.00, 'South Market'), ('Drumstick', 60.00, 'East Yard'),
            ('Mushroom', 150.00, 'West Yard'), ('Bamboo Shoot', 80.00, 'Central Market'),
            ('Lotus Stem', 90.00, 'North Market'), ('Curry Leaves', 40.00, 'South Market'),
            ('Aloe Vera', 30.00, 'East Yard'), ('Sandalwood', 5000.00, 'West Yard'),
            ('Teak', 2500.00, 'Central Market'), ('Bamboo', 150.00, 'North Market'),
            ('Eucalyptus', 200.00, 'South Market'), ('Vanilla', 3000.00, 'East Yard'),
            ('Saffron', 250000.00, 'West Yard'), ('Silk', 1200.00, 'Central Market'),
            ('Wool', 800.00, 'North Market'), ('Honey', 350.00, 'South Market'),
            ('Beeswax', 450.00, 'East Yard'), ('Lac', 500.00, 'West Yard'),
            ('Betel Leaf', 80.00, 'Central Market'), ('Tamarind', 60.00, 'North Market'),
            ('Amla', 40.00, 'South Market'), ('Neem Seed', 35.00, 'East Yard'),
            ('Mahua', 50.00, 'West Yard'), ('Shatavari', 250.00, 'Central Market'),
            ('Ashwagandha', 350.00, 'North Market'), ('Tulsi', 100.00, 'South Market'),
            ('Lemongrass', 80.00, 'East Yard'), ('Palmarosa', 120.00, 'West Yard'),
            ('Citronella', 150.00, 'Central Market'), ('Vetiver', 400.00, 'North Market'),
            ('Patchouli', 500.00, 'South Market'), ('Geranium', 800.00, 'East Yard'),
            ('Rose', 250.00, 'West Yard'), ('Jasmine', 300.00, 'Central Market'),
            ('Marigold', 50.00, 'North Market'), ('Lotus', 150.00, 'South Market'),
            ('Orchid', 500.00, 'East Yard'), ('Anthurium', 400.00, 'West Yard'),
            ('Carnation', 200.00, 'Central Market'), ('Gladiolus', 180.00, 'North Market'),
            ('Chrysanthemum', 120.00, 'South Market'), ('Tuberose', 220.00, 'East Yard')
        ]
        cur.executemany('INSERT INTO market_prices (crop_name, price_per_kg, market_location) VALUES (?, ?, ?)', initial_data)
    
    conn.commit()
    conn.close()

def get_all_prices():
    conn = get_db_connection()
    prices = conn.execute('SELECT * FROM market_prices ORDER BY crop_name').fetchall()
    conn.close()
    return prices

import random
def get_live_prices():
    conn = get_db_connection()
    prices = conn.execute('SELECT * FROM market_prices ORDER BY crop_name').fetchall()
    conn.close()
    
    live_prices = []
    for p in prices:
        fluctuation = round(random.uniform(-1.5, 1.5), 2)
        new_price = round(p['price_per_kg'] + fluctuation, 2)
        trend = "up" if fluctuation >= 0 else "down"
        
        live_prices.append({
            'id': p['id'],
            'crop_name': p['crop_name'],
            'price_per_kg': new_price,
            'market_location': p['market_location'],
            'trend': trend
        })
    return live_prices
