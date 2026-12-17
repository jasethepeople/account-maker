from flask import Flask, jsonify, request

from data_processing import validate_data

app = Flask(__name__)


@app.get("/health")
def health_check():
    return jsonify({"status": "ok"}), 200


@app.post("/webhook")
def process_webhook():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"status": "error", "message": "Request body must be a JSON object"}), 400

    event = payload.get("event")
    data = payload.get("data")
    if not isinstance(event, str) or not event.strip():
        return jsonify({"status": "error", "message": "A non-empty event name is required"}), 400
    if not validate_data(data):
        return jsonify({"status": "error", "message": "Webhook data is invalid"}), 400

    return jsonify({
        "status": "success",
        "message": "Webhook processed successfully",
        "event": event.strip(),
        "received_data": payload,
    }), 200
