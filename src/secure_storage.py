from cryptography.fernet import Fernet
import os
from auth_db import login_user

KEY_FILE = "storage/secret.key"
STORAGE_DIR = "storage/files"

os.makedirs(STORAGE_DIR, exist_ok=True)

def generate_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)

def load_key():
    return open(KEY_FILE, "rb").read()

def encrypt_file(input_file, output_file):
    key = load_key()
    cipher = Fernet(key)

    with open(input_file, "rb") as f:
        data = f.read()

    encrypted = cipher.encrypt(data)

    with open(output_file, "wb") as f:
        f.write(encrypted)

def decrypt_file(input_file, output_file):
    key = load_key()
    cipher = Fernet(key)

    with open(input_file, "rb") as f:
        encrypted = f.read()

    decrypted = cipher.decrypt(encrypted)

    with open(output_file, "wb") as f:
        f.write(decrypted)

if __name__ == "__main__":
    generate_key()

    print("=== Secure File Storage ===")
    user = input("Username: ")
    pwd = input("Password: ")

    if login_user(user, pwd):
        encrypt_file("test123.txt", "storage/files/test123.enc")
        print("File encrypted and stored securely")

        decrypt_file("storage/files/test123.enc", "test123_decrypted.txt")
        print("File decrypted successfully")
