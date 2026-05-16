import sqlite3
import os
from datetime import datetime

DB_FILE = 'feedback.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rating INTEGER NOT NULL,
            comment TEXT,
            timestamp TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_rating(rating, comment=""):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('INSERT INTO feedback (rating, comment, timestamp) VALUES (?, ?, ?)', 
              (rating, comment, datetime.now().isoformat()))
    conn.commit()
    conn.close()

def get_all_reviews():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT rating, comment, timestamp FROM feedback ORDER BY timestamp DESC')
    rows = c.fetchall()
    conn.close()
    
    reviews = []
    for row in rows:
        reviews.append({
            'rating': row[0],
            'comment': row[1],
            'date': row[2].split('T')[0]
        })
    return reviews
