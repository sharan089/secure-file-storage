# File Storage and Access Security System

"A Python-based secure file storage system using AES for encrypting files."

for access via password authentication.

It provides security for data at rest, user authentication, and other security features,

and access control by cryptographic best practices.
---
## Features
Features
- Registration and login system with salted password hashing (SHA-256) support
- File encryption and decryption using AES algorithms

- Storing encrypted files securely

- Access control via authentication
• Lightweight SQL database for management of users
---
## Tech Stack
- Python

- Cryptography (AES)

- SQLite
- SHA-256
- Git & GitHub
---
### Structure of the Project
secure-file
└── src
│ ├── auth_db.py
│ └── secure_storage
└── storage
│ └── files/

└── database

│ └── users.db

├── README.md
├── requirements.txt
├── .gitignore
yaml

Copy Code

---

## How It Works
1. Users log in with their username and password.
2. Password hashing for security before storage.

3. Files are encrypted by AES prior to storage on disk.
4. Only authorized users can decrypt and view the saved files.
_pushButton_Q
# Usage
.

Install dependencies:

`bash

pip install -r requirements.txt Run the secure storage system: bash Code Snippet python src/secure Notes The encryption keys are stored safely and not placed within version control. The current project will be centered on core security issues and not design. Designed for educational and demonstration purposes. Author Sarvesh Shiva Sh"# secure-file-storage" 
