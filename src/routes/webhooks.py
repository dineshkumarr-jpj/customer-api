
import hmac
import hashlib
import os
import logging

from fastapi import APIRouter, Request, BackgroundTasks, HTTPException
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()
logger = logging.getLogger(__name__)

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "")


def process_event(payload: bytes):
    logger.info("Webhook event received: %s", payload.decode("utf-8"))


@router.post("/webhooks/customer-events")
async def receive_webhook(
    request: Request,
    background_tasks: BackgroundTasks
):
    body = await request.body()
    signature = request.headers.get("X-Signature")

    if not signature or not WEBHOOK_SECRET:
        raise HTTPException(status_code=401, detail="Invalid signature")

    expected_signature = hmac.new(
        WEBHOOK_SECRET.encode(),
        body,
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(expected_signature, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

    background_tasks.add_task(process_event, body)

    return {"status": "accepted"}

