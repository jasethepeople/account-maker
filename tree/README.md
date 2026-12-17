# Account Maker

A small Python package that validates account details, serves a webhook API, and provides Fernet encryption helpers. Account validation does not create or persist user records; no persistence format or account-system integration was supplied.

## Install

Use Python 3.8 or newer:

```bash
python -m pip install -r requirements.txt
python -m pip install .
```

## Run the service

Start the HTTP service on port 5000:

```bash
PORT=5000 python -m account_maker.main
```

The service listens on `0.0.0.0` by default. `HOST` and `PORT` can be set through environment variables. `GET /health` reports service status. `POST /webhook` accepts an event name and a data object whose `required_field` value is an integer:

```json
{
  "event": "account.created",
  "data": {"required_field": 42}
}
```

Invalid JSON, missing event names, and invalid data receive an HTTP 400 response. The Dockerfile starts the same service on port 80.

## Account detail validation

`account_maker.create_account(username, email, password)` returns `True` when its input passes validation and `False` otherwise. It does not store account records. Passwords are not written to application logs.

## Encryption helpers

`security.generate_key()` creates a Fernet key. Use `security.encrypt_message(text, key)` and `security.decrypt_message(token, key)` to encrypt and decrypt UTF-8 text. Store generated keys securely; anyone with the key can decrypt the ciphertext.

## Tests

Install dependencies, then run:

```bash
pytest
```
