from cryptography.fernet import Fernet

def generate_key():
    return Fernet.generate_key()

def encrypt_password(key, password):
    return Fernet(key).encrypt(password.encode())

def decrypt_password(key, encrypted_pw):
    return Fernet(key).decrypt(encrypted_pw).decode()