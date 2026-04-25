from utils.db import get_connection

def create_table():
    conn = get_connection()
    conn.execute('''
    CREATE TABLE IF NOT EXISTS interns(
        id INTEGER PRIMARY KEY,
        name TEXT,
        task TEXT,
        status TEXT
    )
    ''')
    conn.close()

