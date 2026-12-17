import pytest
from cryptography.fernet import InvalidToken

from security import decrypt_message, encrypt_message, generate_key


def test_encryption_round_trip_preserves_unicode_text():
    key = generate_key()
    ciphertext = encrypt_message("account details 🔐", key)
    assert ciphertext != "account details 🔐".encode("utf-8")
    assert decrypt_message(ciphertext, key) == "account details 🔐"


def test_ciphertext_cannot_be_decrypted_with_a_different_key():
    ciphertext = encrypt_message("sensitive data", generate_key())
    with pytest.raises(InvalidToken):
        decrypt_message(ciphertext, generate_key())


def test_tampered_ciphertext_is_rejected():
    key = generate_key()
    ciphertext = encrypt_message("sensitive data", key)
    tampered = bytes([ciphertext[0] ^ 1]) + ciphertext[1:]
    with pytest.raises(InvalidToken):
        decrypt_message(tampered, key)


def test_encryption_rejects_non_text_messages():
    with pytest.raises(TypeError):
        encrypt_message(b"bytes", generate_key())
