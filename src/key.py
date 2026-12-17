
import os
import secrets

from dotenv import load_dotenv
from fastapi import Header, HTTPException

load_dotenv()

API_KEY = os.getenv("API_KEY")


def verify_api_key(
    x_api_key: str | None = Header(default=None, alias="X-API-Key")
):
    if (
        not x_api_key
        or not API_KEY
        or not secrets.compare_digest(x_api_key, API_KEY)
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

    return True
