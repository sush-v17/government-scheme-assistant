import sqlite3

def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS schemes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        eligibility TEXT,
        benefits TEXT,
        documents TEXT,
        category TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()