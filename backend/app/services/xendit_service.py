
"""Xendit test-mode hosted invoice integration."""
from decimal import Decimal
import hmac

import httpx
from fastapi import HTTPException

from ..config import get_settings

API = "https://api.xendit.co"


def _auth() -> tuple[str, str]:
    key = get_settings().xendit_secret_key
    if not key.startswith("xnd_development_"):
        raise HTTPException(500, "Xendit test-mode secret key is not configured")
    return key, ""


def create_invoice(contract_id: str, title: str, amount: Decimal) -> dict:
    s = get_settings()
    body = {
        "external_id": f"contract-{contract_id}",
        "amount": float(amount),
        "description": f"Escrow prepayment: {title[:100]}",
        "currency": "PHP",
        "invoice_duration": 86400,
        "success_redirect_url": (
            f"{s.frontend_url.rstrip('/')}/contracts/{contract_id}?paid=1"
        ),
        "failure_redirect_url": (
            f"{s.frontend_url.rstrip('/')}/contracts/{contract_id}?paid=0"
        ),
    }

    try:
        response = httpx.post(
            f"{API}/v2/invoices",
            json=body,
            auth=_auth(),
            timeout=20.0,
        )
    except httpx.HTTPError:
        raise HTTPException(502, "Xendit payment service unreachable")

    if response.status_code >= 300:
        raise HTTPException(502, "Xendit rejected the invoice request")

    data = response.json()
    return {
        "invoice_id": data["id"],
        "external_id": data["external_id"],
        "checkout_url": data["invoice_url"],
    }


def retrieve_invoice_paid(invoice_id: str) -> tuple[bool, str | None]:
    try:
        response = httpx.get(
            f"{API}/v2/invoices/{invoice_id}",
            auth=_auth(),
            timeout=20.0,
        )
    except httpx.HTTPError:
        raise HTTPException(502, "Xendit payment service unreachable")

    if response.status_code >= 300:
        raise HTTPException(502, "Could not verify the Xendit payment")

    data = response.json()
    paid = data.get("status") in {"PAID", "SETTLED"}
    return paid, data.get("payment_id")


def verify_webhook_token(header: str | None) -> bool:
    token = get_settings().xendit_webhook_token
    return bool(token and header and hmac.compare_digest(token, header))
