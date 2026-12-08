
import sqlite3
import hashlib
import secrets

DATABASE_NAME = "secure_messaging.db"
ITERATIONS = 600_000


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE COLLATE NOCASE,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT NOT NULL,
            receiver TEXT NOT NULL,
            nonce TEXT NOT NULL,
            ciphertext TEXT NOT NULL,
            tag TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (sender) REFERENCES users(username),
            FOREIGN KEY (receiver) REFERENCES users(username)
        )
    """)

    connection.commit()
    connection.close()


def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

    return salt.hex(), password_hash.hex()


def register_user(username, password):
    connection = get_connection()

    try:
        salt, password_hash = hash_password(password)

        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO users (username, salt, password_hash)
            VALUES (?, ?, ?)
        """, (username, salt, password_hash))

        connection.commit()
        return True, "Account created successfully."

    except sqlite3.IntegrityError:
        return False, "Username already exists."

    except sqlite3.Error:
        return False, "Database error occurred."

    finally:
        connection.close()


def verify_login(username, password):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT salt, password_hash
        FROM users
        WHERE username = ?
    """, (username,))

    result = cursor.fetchone()
    connection.close()

    if result is None:
        return False

    stored_salt, stored_hash = result
    salt = bytes.fromhex(stored_salt)

    _, entered_hash = hash_password(password, salt)

    return secrets.compare_digest(entered_hash, stored_hash)


def get_other_users(current_user):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT username
        FROM users
        WHERE username != ?
        ORDER BY username
    """, (current_user,))

    users = cursor.fetchall()
    connection.close()

    return [user[0] for user in users]


def save_message(sender, receiver, nonce, ciphertext, tag):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO messages
            (sender, receiver, nonce, ciphertext, tag)
            VALUES (?, ?, ?, ?, ?)
        """, (
            sender,
            receiver,
            nonce.hex(),
            ciphertext.hex(),
            tag.hex()
        ))

        connection.commit()
        return True

    except sqlite3.Error:
        return False

    finally:
        connection.close()


def get_messages(user1, user2):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT sender, receiver, nonce, ciphertext, tag, timestamp
        FROM messages
        WHERE
            (sender = ? AND receiver = ?)
            OR
            (sender = ? AND receiver = ?)
        ORDER BY id ASC
    """, (user1, user2, user2, user1))

    messages = cursor.fetchall()
    connection.close()

    return messages
