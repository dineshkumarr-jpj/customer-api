
import os
import hmac
import hashlib

from dotenv import load_dotenv
from fastapi import APIRouter, Request, HTTPException, BackgroundTasks

load_dotenv()

router = APIRouter()

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")


def log_event(payload):
    print("Webhook event received:", payload)


@router.post("/webhooks/customer-events")
async def receive_webhook(
    request: Request,
    background_tasks: BackgroundTasks
):
    body = await request.body()

    signature = request.headers.get("X-Signature")

    if not signature or not WEBHOOK_SECRET:
        raise HTTPException(
            status_code=401,
            detail="Invalid signature"
        )

    expected_signature = hmac.new(
        WEBHOOK_SECRET.encode(),
        body,
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(signature, expected_signature):
        raise HTTPException(
            status_code=401,
            detail="Invalid signature"
        )

    payload = await request.json()

    background_tasks.add_task(log_event, payload)

    return {"status": "accepted"}
