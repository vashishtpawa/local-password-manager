import sqlite3 

def get_db():
    return sqlite3.connect("vault.db")

def setup_db():
    conn = get_db()
    cur = conn.cursor()

    # Create users table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT UNIQUE,
        password_hash TEXT,
        salt BLOB,
        failed_attempts INTEGER DEFAULT 0,
        locked_until DATETIME
    )
    """)

    # Create credentials table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS credentials (
        id INTEGER PRIMARY KEY,
        service TEXT,
        username TEXT,
        password_encrypted BLOB,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Create audit logs table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS audit_logs (
        id INTEGER PRIMARY KEY,
        event TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()