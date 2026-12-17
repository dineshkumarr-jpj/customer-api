
import hmac
import hashlib

from src.routes.webhooks import WEBHOOK_SECRET


def create_signature(payload):
    return hmac.new(
        WEBHOOK_SECRET.encode(),
        payload,
        hashlib.sha256
    ).hexdigest()


def test_valid_webhook(client):
    payload = b'{"customer_id": 101, "event": "created"}'

    signature = create_signature(payload)

    response = client.post(
        "/webhooks/customer-events",
        content=payload,
        headers={"X-Signature": signature}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "accepted"


def test_tampered_webhook(client):
    original_payload = b'{"customer_id": 101, "event": "created"}'
    tampered_payload = b'{"customer_id": 102, "event": "created"}'

    signature = create_signature(original_payload)

    response = client.post(
        "/webhooks/customer-events",
        content=tampered_payload,
        headers={"X-Signature": signature}
    )

    assert response.status_code == 401


def test_missing_webhook_signature(client):
    payload = b'{"customer_id": 101, "event": "created"}'

    response = client.post(
        "/webhooks/customer-events",
        content=payload
    )

    assert response.status_code == 401
