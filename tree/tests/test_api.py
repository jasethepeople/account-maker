from api import app


def test_health_endpoint_reports_service_status():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_webhook_accepts_valid_event_data():
    payload = {"event": "account.created", "data": {"required_field": 7}}
    response = app.test_client().post("/webhook", json=payload)
    assert response.status_code == 200
    assert response.get_json() == {
        "status": "success",
        "message": "Webhook processed successfully",
        "event": "account.created",
        "received_data": payload,
    }


def test_webhook_rejects_invalid_payloads():
    client = app.test_client()
    invalid_payloads = [
        None,
        {"event": "", "data": {"required_field": 1}},
        {"event": "account.created", "data": {"required_field": True}},
        {"event": "account.created", "data": {"required_field": "1"}},
    ]
    for payload in invalid_payloads:
        response = client.post("/webhook", json=payload)
        assert response.status_code == 400
        assert response.get_json()["status"] == "error"


def test_webhook_rejects_malformed_json():
    response = app.test_client().post("/webhook", data="{", content_type="application/json")
    assert response.status_code == 400
