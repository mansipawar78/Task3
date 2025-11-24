import sqlite3

DB_NAME = "scheduler.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scheduled_posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            platform TEXT,
            content TEXT,
            scheduled_time TEXT,
            status TEXT DEFAULT 'pending',
            posted_at TEXT
        )
    """)
    conn.commit()
    conn.close()

create_tables()
