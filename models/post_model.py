from database import get_connection
from datetime import datetime
def add_post(platform, content, scheduled_time):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO scheduled_posts (platform, content, scheduled_time, status)
        VALUES (?, ?, ?, 'pending')
    """, (platform, content, scheduled_time))
    conn.commit()
    conn.close()
    return True
def get_all_posts():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM scheduled_posts ORDER BY scheduled_time DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows
def get_pending_posts(current_time):
    """
    Fetch posts whose scheduled_time <= current_time AND status = 'pending'.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM scheduled_posts
        WHERE status = 'pending' AND scheduled_time <= ?
        ORDER BY scheduled_time ASC
    """, (current_time,))

    rows = cursor.fetchall()

    conn.close()
    return rows
def update_post_status(post_id):
    conn = get_connection()
    cursor = conn.cursor()

    posted_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        UPDATE scheduled_posts
        SET status = 'posted', posted_at = ?
        WHERE id = ?
    """, (posted_at, post_id))

    conn.commit()
    conn.close()
    return True
def get_post_by_id(post_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM scheduled_posts WHERE id = ?", (post_id,))
    row = cursor.fetchone()

    conn.close()
    return row
from database import get_connection
from datetime import datetime

def add_post(platform, content, scheduled_time):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO scheduled_posts (platform, content, scheduled_time, status) VALUES (?, ?, ?, 'pending')",
        (platform, content, scheduled_time),
    )
    conn.commit()
    conn.close()

def get_all_posts():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM scheduled_posts ORDER BY scheduled_time DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_pending_posts(current_time):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM scheduled_posts WHERE status='pending' AND scheduled_time <= ? ORDER BY scheduled_time ASC",
        (current_time,),
    )
    rows = cursor.fetchall()
    conn.close()
    return rows

def update_post_status(post_id):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "UPDATE scheduled_posts SET status='posted', posted_at=? WHERE id=?",
        (now, post_id),
    )
    conn.commit()
    conn.close()
