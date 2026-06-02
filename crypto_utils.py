import os

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

SALT_SIZE = 16
NONCE_SIZE = 12


def derive_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    return kdf.derive(password.encode())


def encrypt_file(file_path, password):

    with open(file_path, "rb") as f:
        data = f.read()

    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)

    key = derive_key(password, salt)

    cipher = AESGCM(key)

    encrypted_data = cipher.encrypt(
        nonce,
        data,
        None
    )

    output_file = file_path + ".imgenc"

    with open(output_file, "wb") as f:
        f.write(salt)
        f.write(nonce)
        f.write(encrypted_data)

    return output_file


def decrypt_file(file_path, password):

    with open(file_path, "rb") as f:
        data = f.read()

    salt = data[:SALT_SIZE]
    nonce = data[SALT_SIZE:SALT_SIZE + NONCE_SIZE]
    encrypted = data[SALT_SIZE + NONCE_SIZE:]

    key = derive_key(password, salt)

    cipher = AESGCM(key)

    decrypted = cipher.decrypt(
        nonce,
        encrypted,
        None
    )

    return decrypted