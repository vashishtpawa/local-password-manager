from auth import create_user, login
from vault import add_credential, get_credential
from crypto import generate_key
from logs import log_event
from database import setup_db

setup_db()
key = generate_key()

while True:
    print("1. Create account\n2. Login\n3. Exit")
    choice = input("> ")

    if choice == "1":
        create_user(input("Username: "), input("Password: "))
        print("\nAccount created!\n")

    elif choice == "2":
        success, msg = login(input("Username: "), input("Password: "))
        print(msg)

        if success:
            log_event("VAULT_UNLOCKED")

            while True:
                    print("\n--- Vault Menu ---")
                    print("1. Add credential")
                    print("2. View credential")
                    print("3. Logout")

                    vault_choice = input("> ")

                    if vault_choice == "1":
                        service = input("Service name: ")
                        user = input("Service username: ")
                        pw = input("Service password: ")
                        add_credential(service, user, pw, key)
                        print("\nCredential added!\n")

                    elif vault_choice == "2":
                        service = input("Service name: ")
                        result = get_credential(service, key)
                        if result:
                            print(f"Username:  {result[0]}")
                            print(f"Password:  {result[1]}")
                        else:
                            print("\nNo credential found.\n")

                    elif vault_choice == "3":
                        print("\nLogged out.\n")
                        break

                    else:
                        print("\nInvalid option.\n")

        elif choice == "3":
            print("\nGoodbye!\n")
            break
    
    if not success:
        continue

