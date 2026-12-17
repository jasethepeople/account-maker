import pytest

from account_maker import validate_email, validate_password, validate_username


@pytest.mark.parametrize("username", ["jane", "jane_doe", "sam-42", "a.b"])
def test_validate_username_accepts_supported_names(username):
    assert validate_username(username)


@pytest.mark.parametrize("username", [None, "ab", "has space", "x" * 33, "name!"])
def test_validate_username_rejects_unsupported_names(username):
    assert not validate_username(username)


@pytest.mark.parametrize("email", ["jane@example.com", "first.last+tag@example.co.uk"])
def test_validate_email_accepts_valid_addresses(email):
    assert validate_email(email)


@pytest.mark.parametrize("email", [None, "", "jane", "jane@localhost", "jane @example.com"])
def test_validate_email_rejects_invalid_addresses(email):
    assert not validate_email(email)


def test_validate_password_requires_eight_nonblank_characters():
    assert validate_password("12345678")
    assert not validate_password("1234567")
    assert not validate_password("        ")
    assert not validate_password(None)
