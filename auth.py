import os, base64
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from database import get_db
from logs import log_event
from datetime import datetime, timedelta




def hash_password(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100_000
    )
    return base64.b64encode(kdf.derive(password.encode()))

def verify_password(password, salt, stored_hash):
    return hash_password(password, salt) == stored_hash

def create_user(username, password):
    salt = os.urandom(16)
    pw_hash = hash_password(password, salt)

    conn = get_db()
    conn.execute(
        "INSERT INTO users (username, password_hash, salt) VALUES (?, ?, ?)",
        (username, pw_hash, salt)
    )
    conn.commit()
    conn.close()

    log_event("USER_CREATED")


MAX_ATTEMPTS = 2
LOCK_MINUTES = 15

def login(username, password):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE username=?", (username,))
    user = cur.fetchone()

    if not user:
        conn.close()
        return False, "User not found!"

    _, _, pw_hash, salt, attempts, locked_until = user

    if locked_until:
        if datetime.now() < datetime.fromisoformat(locked_until):
            conn.close()
            return False, "Account locked!"

    if verify_password(password, salt, pw_hash):
        conn.execute(
            "UPDATE users SET failed_attempts=0, locked_until=NULL WHERE username=?",
            (username,)
        )
        conn.commit()
        conn.close()
        log_event("LOGIN_SUCCESS")
        return True, "\nLogin successful -- Vault unlocked!\n"


    attempts += 1
    lock_time = None

    if attempts >= MAX_ATTEMPTS:
        lock_time = (datetime.now() + timedelta(minutes=LOCK_MINUTES)).isoformat()
        log_event("ACCOUNT_LOCKED")

    conn.execute(
        "UPDATE users SET failed_attempts=?, locked_until=? WHERE username=?",
        (attempts, lock_time, username)
    )
    conn.commit()
    conn.close()

    log_event("FAILED_LOGIN")
    return False, "\nInvalid password!\n"
