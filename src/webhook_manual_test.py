
import requests
import hmac
import hashlib
import os
from dotenv import load_dotenv

load_dotenv()

SECRET = os.getenv("WEBHOOK_SECRET").encode()
URL = "http://127.0.0.1:8000/webhooks/customer-events"

payload = b'{"customer_id": 101, "event": "created"}'

signature = hmac.new(
    SECRET, payload, hashlib.sha256
).hexdigest()


response = requests.post(
    URL,
    data=payload,
    headers={"X-Signature": signature}
)
print("Valid:", response.status_code, response.json())


tampered_payload = b'{"customer_id": 102, "event": "created"}'

response = requests.post(
    URL,
    data=tampered_payload,
    headers={"X-Signature": signature}
)
print("Tampered:", response.status_code, response.json())


response = requests.post(URL, data=payload)
print("Missing:", response.status_code, response.json())
