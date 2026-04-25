from utils.db import get_connection

def add_intern(name, task):
    conn = get_connection()
    conn.execute("INSERT INTO interns (name, task, status) VALUES (?, ?, ?)",
                 (name, task, "pending"))
    conn.commit()
    conn.close()

def get_interns():
    conn = get_connection()
    data = conn.execute("SELECT * FROM interns").fetchall()
    conn.close()
    return data

