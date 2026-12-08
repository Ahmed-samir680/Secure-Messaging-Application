
import os
from Crypto.Cipher import AES


# ==============================
# Encryption Settings
# ==============================

KEY_FILE = "secret.key"
KEY_SIZE = 32  # 32 bytes = 256 bits


# ==============================
# Generate or Load AES Key
# ==============================

def load_or_create_key():

    if os.path.exists(KEY_FILE):

        with open(KEY_FILE, "rb") as file:
            key = file.read()

        if len(key) != KEY_SIZE:
            raise ValueError("Invalid AES key file.")

        return key

    key = AES.get_random_bytes(KEY_SIZE)

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    return key


# ==============================
# Encrypt Message
# ==============================

def encrypt_message(message):

    key = load_or_create_key()

    cipher = AES.new(
        key,
        AES.MODE_GCM
    )

    ciphertext, tag = cipher.encrypt_and_digest(
        message.encode("utf-8")
    )

    return (
        cipher.nonce,
        ciphertext,
        tag
    )


# ==============================
# Decrypt Message
# ==============================

def decrypt_message(nonce, ciphertext, tag):

    key = load_or_create_key()

    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=nonce
    )

    plaintext = cipher.decrypt_and_verify(
        ciphertext,
        tag
    )

    return plaintext.decode("utf-8")
