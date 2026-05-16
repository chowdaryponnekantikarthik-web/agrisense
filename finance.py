import sqlite3
import os

DB_PATH = 'finance.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cur.execute('''
        CREATE TABLE IF NOT EXISTS income (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def add_transaction(t_type, description, amount, category):
    conn = get_db_connection()
    cur = conn.cursor()
    if t_type == 'expense':
        cur.execute('INSERT INTO expenses (description, amount, category) VALUES (?, ?, ?)', (description, amount, category))
    else:
        cur.execute('INSERT INTO income (description, amount, category) VALUES (?, ?, ?)', (description, amount, category))
    conn.commit()
    conn.close()

def get_all_transactions():
    conn = get_db_connection()
    # Union both datasets, sort chronologically
    query = '''
        SELECT 'expense' as t_type, id, description, amount, category, date FROM expenses
        UNION ALL
        SELECT 'income' as t_type, id, description, amount, category, date FROM income
        ORDER BY date DESC
    '''
    transactions = conn.execute(query).fetchall()
    conn.close()
    return transactions

def get_financial_summary():
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute('SELECT SUM(amount) FROM expenses')
    exp_sum = cur.fetchone()[0] or 0.0
    
    cur.execute('SELECT SUM(amount) FROM income')
    inc_sum = cur.fetchone()[0] or 0.0
    
    conn.close()
    
    profit = inc_sum - exp_sum
    return {
        'total_income': inc_sum,
        'total_expense': exp_sum,
        'net_profit': profit
    }

def get_chart_data():
    conn = get_db_connection()
    query = '''
    SELECT 
        DATE(date) as day,
        SUM(CASE WHEN t_type='income' THEN amount ELSE 0 END) as total_income,
        SUM(CASE WHEN t_type='expense' THEN amount ELSE 0 END) as total_expense
    FROM (
        SELECT 'expense' as t_type, amount, date FROM expenses
        UNION ALL
        SELECT 'income' as t_type, amount, date FROM income
    )
    GROUP BY day
    ORDER BY day ASC
    '''
    rows = conn.execute(query).fetchall()
    conn.close()
    
    labels = [row['day'] for row in rows]
    income_data = [row['total_income'] for row in rows]
    expense_data = [row['total_expense'] for row in rows]
    
    return {
        'labels': labels,
        'income': income_data,
        'expense': expense_data
    }
