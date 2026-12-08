
from encryption import encrypt_message, decrypt_message


# Original message
message = "Hello Mohamed! This is a secure message."

print("Original Message:")
print(message)

# Encrypt the message
nonce, ciphertext, tag = encrypt_message(message)

print("\nEncryption completed successfully.")

# ==============================
# TEST 1: Modify Ciphertext
# ==============================

print("\nTEST 1: Tampering with Ciphertext")

tampered_ciphertext = bytearray(ciphertext)

# Change one bit in the encrypted message
tampered_ciphertext[0] ^= 1

try:
    decrypt_message(
        nonce,
        bytes(tampered_ciphertext),
        tag
    )

    print("FAILED: Tampering was not detected!")

except ValueError:
    print("SUCCESS: Ciphertext modification detected!")
    print("Message integrity verification failed as expected.")

# ==============================
# TEST 2: Modify Authentication Tag
# ==============================

print("\nTEST 2: Tampering with Authentication Tag")

tampered_tag = bytearray(tag)

# Change one bit in the authentication tag
tampered_tag[0] ^= 1

try:
    decrypt_message(
        nonce,
        ciphertext,
        bytes(tampered_tag)
    )

    print("FAILED: Tag modification was not detected!")

except ValueError:
    print("SUCCESS: Authentication Tag modification detected!")
    print("Message authentication failed as expected.")

# ==============================
# FINAL RESULT
# ==============================

print("\n================================")
print("INTEGRITY TESTING COMPLETED")
print("================================")
