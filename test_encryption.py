
from encryption import encrypt_message, decrypt_message


# Original message
message = "Hello Mohamed! This is a secure message."

print("Original Message:")
print(message)


# Encrypt
nonce, ciphertext, tag = encrypt_message(message)

print("\nEncrypted Message:")
print(ciphertext.hex())


# Decrypt
decrypted_message = decrypt_message(
    nonce,
    ciphertext,
    tag
)

print("\nDecrypted Message:")
print(decrypted_message)


# Verify Result
if message == decrypted_message:

    print("\nSUCCESS: Encryption and Decryption worked!")

else:

    print("\nERROR: Messages do not match!")
