from database import get_db

def log_event(event):
    conn = get_db()
    conn.execute(
        "INSERT INTO audit_logs (event) VALUES (?)",
        (event,)
    )
    conn.commit()
    conn.close()