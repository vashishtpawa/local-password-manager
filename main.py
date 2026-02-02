from auth import create_user, login
from vault import add_credential, get_credential
from crypto import generate_key
from logs import log_event
from database import setup_db

setup_db()
key = generate_key()

print("1. Create account\n2. Login")
choice = input("> ")

if choice == "1":
    create_user(input("Username: "), input("Password: "))

elif choice == "2":
    success, msg = login(input("Username: "), input("Password: "))
    print(msg)

    if success:
        log_event("VAULT_UNLOCKED")
        add_credential("Gmail", "user@gmail.com", "password123", key)
