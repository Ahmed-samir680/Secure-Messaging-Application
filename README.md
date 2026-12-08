# Secure Messaging Application 🔐

A Python-based desktop application that allows multiple users to exchange messages securely through encryption and message integrity verification.

## 📌 Project Overview

Secure Messaging Application is an educational cryptography project developed using Python and Tkinter.

Users can create accounts, log in, and exchange encrypted messages. Messages are encrypted before being stored in a local SQLite database and decrypted when displayed to the authorized application user.

The application also demonstrates how cryptographic authentication can detect unauthorized message modifications.

## ✨ Features

- User registration and login.
- Password hashing using PBKDF2-HMAC-SHA256.
- Secure message encryption and decryption.
- AES-256-GCM authenticated encryption.
- Message integrity and authentication verification.
- Local SQLite database storage.
- Chat interface with message bubbles and timestamps.
- Automatic conversation refresh.
- Display of encrypted message data.
- Project information and team details.

## 🔐 Cryptographic Algorithms

### 1. AES-256-GCM
Used to encrypt and decrypt messages. GCM also provides authentication and integrity verification through an authentication tag.

### 2. PBKDF2-HMAC-SHA256
Used for password hashing with a random salt and 600,000 iterations.

## 🛠️ Technologies

- Python
- Tkinter
- SQLite
- PyCryptodome
- Git & GitHub

## 📂 Project Structure

```text
SecureMessaging/
│
├── main.py
├── database.py
├── encryption.py
├── test_encryption.py
├── test_integrity.py
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Install Python

Install Python 3.10 or later.

### 2. Install the required library

```bash
pip install pycryptodome
```

### 3. Run the application

```bash
python main.py
```

The application initializes its local SQLite database automatically and creates a local encryption key when needed.

## 🧪 Testing

Run the encryption test:

```bash
python test_encryption.py
```

Run the message integrity test:

```bash
python test_integrity.py
```

The integrity test checks whether modifications to the ciphertext or authentication tag are detected.

## ⚠️ Important Security Notes

- This project is an educational local messaging application.
- The current version uses a local SQLite database and supports accounts on the same computer.
- It does not provide internet-based messaging or network communication.
- The local AES key is stored separately in `secret.key`.
- Never upload `secret.key` or the local database to a public repository.
- This implementation is not a production-ready end-to-end encrypted messaging system.

## 👥 Team Members

1. أحمد سمير عبدالجواد محمد
2. احمد عبدالخالق عبدالرحمن
3. احمد محمد زكريا
4. مصطفى محمود مصطفى محمد

## 🎓 Supervision

- الأستاذ الدكتور:-عبدالله جمال
- البشمهندسة:-هند سعيد

---

**Secure Messaging Application — Cryptography Project**
