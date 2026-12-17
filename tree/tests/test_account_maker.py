from account_maker import create_account


def test_create_account_accepts_valid_details():
    assert create_account("jane_doe", "jane@example.com", "correct-horse-7") is True


def test_create_account_rejects_invalid_username():
    assert create_account("ab", "jane@example.com", "correct-horse-7") is False


def test_create_account_rejects_invalid_email():
    assert create_account("jane_doe", "not-an-email", "correct-horse-7") is False


def test_create_account_rejects_short_or_blank_password():
    assert create_account("jane_doe", "jane@example.com", "short") is False
    assert create_account("jane_doe", "jane@example.com", "        ") is False
