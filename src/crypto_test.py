from cryptography.fernet import Fernet

# Generate AES key
key = Fernet.generate_key()
cipher = Fernet(key)

data = b"Top Secret File Content"
encrypted = cipher.encrypt(data)
decrypted = cipher.decrypt(encrypted)

print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
