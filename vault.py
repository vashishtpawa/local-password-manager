from database import get_db
from crypto import encrypt_password, decrypt_password
from logs import log_event

def add_credential(service, username, password, key):
    encrypted = encrypt_password(key, password)
    conn = get_db()
    conn.execute(
        "INSERT INTO credentials (service, username, password_encrypted) VALUES (?, ?, ?)",
        (service, username, encrypted)
    )
    conn.commit()
    conn.close()
    log_event(f"PASSWORD_ADDED: {service}")


def get_credential(service, key):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "SELECT username, password_encrypted FROM credentials WHERE service=?",
        (service,)
    )
    row = cur.fetchone()
    conn.close()

    if row:
        log_event(f"PASSWORD_VIEWED: {service}")
        return row[0], decrypt_password(key, row[1])
    return None