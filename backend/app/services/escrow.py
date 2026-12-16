"""Escrow state changes for Xendit payments."""
from psycopg import Connection

from .. import db


def mark_session_paid(
    session_id: str,
    payment_id: str | None,
    conn: Connection,
) -> dict | None:
    """Mark a Xendit checkout session as paid and fund the contract."""
    pay = db.fetch_one(
        "select * from payments where xendit_invoice_id=%s for update",
        (session_id,),
        conn,
    )
    if not pay or pay["status"] == "paid":
        return None

    contract = db.fetch_one(
        "select * from contracts where id=%s for update",
        (pay["contract_id"],),
        conn,
    )

    db.execute(
        "update payments set status='paid', paid_at=now() where id=%s",
        (pay["id"],),
        conn,
    )

    if contract["status"] != "pending_payment":
        return None

    db.execute(
        "update contracts set status='funded', funded_at=now() where id=%s",
        (contract["id"],),
        conn,
    )
    db.audit(
        None,
        "payment.paid",
        "contracts",
        contract["id"],
        {"session": session_id},
        conn,
    )
    return contract


def mark_xendit_invoice_paid(
    invoice_id: str,
    payment_id: str | None,
    conn: Connection,
) -> dict | None:
    """Mark a verified Xendit invoice as paid and fund its contract."""
    pay = db.fetch_one(
        "select * from payments where xendit_invoice_id=%s for update",
        (invoice_id,),
        conn,
    )
    if not pay or pay["status"] == "paid":
        return None

    contract = db.fetch_one(
        "select * from contracts where id=%s for update",
        (pay["contract_id"],),
        conn,
    )

    db.execute(
        "update payments set status='paid', paid_at=now() where id=%s",
        (pay["id"],),
        conn,
    )

    if contract["status"] != "pending_payment":
        return None

    db.execute(
        "update contracts set status='funded', funded_at=now() where id=%s",
        (contract["id"],),
        conn,
    )

    db.audit(
        None,
        "payment.paid",
        "contracts",
        contract["id"],
        {"xendit_invoice": invoice_id, "payment_id": payment_id},
        conn,
    )
    return contract