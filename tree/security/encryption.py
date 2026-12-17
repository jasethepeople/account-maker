from cryptography.fernet import Fernet


def generate_key():
    return Fernet.generate_key()


def encrypt_message(message, key):
    if not isinstance(message, str):
        raise TypeError("message must be a string")
    return Fernet(key).encrypt(message.encode("utf-8"))


def decrypt_message(token, key):
    if not isinstance(token, bytes):
        raise TypeError("token must be bytes")
    return Fernet(key).decrypt(token).decode("utf-8")
