import logging
import re


logger = logging.getLogger(__name__)
_USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{3,32}$")
_EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9]"
    r"(?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$"
)


def validate_username(username):
    return isinstance(username, str) and bool(_USERNAME_PATTERN.fullmatch(username))


def validate_email(email):
    return isinstance(email, str) and bool(_EMAIL_PATTERN.fullmatch(email))


def validate_password(password):
    return isinstance(password, str) and len(password) >= 8 and bool(password.strip())


def create_account(username, email, password):
    if not validate_username(username):
        logger.error("Invalid username")
        return False
    if not validate_email(email):
        logger.error("Invalid email address")
        return False
    if not validate_password(password):
        logger.error("Invalid password")
        return False

    logger.info("Account details validated for username: %s", username)
    return True
