from api import app
from data_processing import validate_data


def test_data_validator_accepts_only_an_integer_required_field():
    assert validate_data({"required_field": 12})
    assert not validate_data({})
    assert not validate_data({"required_field": "12"})
    assert not validate_data({"required_field": True})
    assert not validate_data(None)


def test_webhook_uses_the_data_validator():
    client = app.test_client()
    accepted = client.post(
        "/webhook",
        json={"event": "account.updated", "data": {"required_field": 12}},
    )
    rejected = client.post(
        "/webhook",
        json={"event": "account.updated", "data": {"required_field": "12"}},
    )
    assert accepted.status_code == 200
    assert rejected.status_code == 400
