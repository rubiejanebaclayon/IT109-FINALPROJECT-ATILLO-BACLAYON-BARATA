
"""Xendit webhook receiver. Payment status changes only after
verification through Xendit.
"""

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request

from .. import db
from ..ratelimit import rate_limit
from ..services import escrow, xendit_service
from .contracts import notify_funded

router = APIRouter(prefix="/webhooks", tags=["Webhooks"])


@router.post("/xendit", dependencies=[Depends(rate_limit("webhook", 120, 60))])
async def xendit_webhook(request: Request, tasks: BackgroundTasks):
    """Receive and verify Xendit invoice payment notifications."""
    if not xendit_service.verify_webhook_token(
        request.headers.get("x-callback-token")
    ):
        raise HTTPException(401, "Invalid Xendit callback token")

    try:
        event = await request.json()
        invoice_id = event["id"]
        status = event["status"]
        payment_id = event.get("payment_id")
    except (ValueError, KeyError, TypeError):
        raise HTTPException(400, "Malformed Xendit event")

    changed = None

    with db.transaction() as conn:
        event_id = f"xendit:{invoice_id}:{status}"
        event_type = f"xendit.invoice.{status.lower()}"

        fresh = db.fetch_one(
            """
            insert into webhook_events (event_id, event_type)
            values (%s, %s)
            on conflict do nothing
            returning event_id
            """,
            (event_id, event_type),
            conn,
        )

        if fresh and status in ("PAID", "SETTLED"):
            changed = escrow.mark_xendit_invoice_paid(
                invoice_id,
                payment_id,
                conn,
            )

    if changed:
        notify_funded(changed, tasks)

    return {"received": True}
