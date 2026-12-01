# transfer_worker.py
# CEDARS - P2P Light & Flexible - To Encourage Members
# Only needs: Sender + Receiver are registered & active (email verified)
# NO KYC required for P2P | NO 2FA required | NO cooldown | NO daily hard block | Instant
# FEE: 5% | RATE: £1 = $1.509

import time
import hashlib
import secrets
from datetime import datetime, timezone

try:
    from registration_worker import USERS as REG_USERS
except Exception:
    REG_USERS = {}

# CONFIG - LIGHT
P2P_FEE_PERCENT = 5.0
GBP_TO_USD = 1.509
MIN_P2P = 1.0
MAX_SINGLE_P2P = 100000.0
REVIEW_ABOVE_P2P = 90000.0  # almost never triggers - only huge
RATE_LIMIT_P2P = 50  # very light: 50/hour

TRANSFERS = {}
USER_TRANSFERS = {}
AUDIT_LOG = []
BALANCES = {}
_RATE = {}

def calculate_p2p(amount: float):
    amount = round(float(amount), 2)
    fee = round(amount * (P2P_FEE_PERCENT / 100.0), 2)
    receiver_gets = round(amount - fee, 2)
    return {
        "sent_gbp": amount, "sent_usd": round(amount * GBP_TO_USD, 2),
        "fee_percent": P2P_FEE_PERCENT, "fee_gbp": fee, "fee_usd": round(fee * GBP_TO_USD, 2),
        "receiver_gets_gbp": receiver_gets, "receiver_gets_usd": round(receiver_gets * GBP_TO_USD, 2),
        "rate": f"£1 = ${GBP_TO_USD}",
        "breakdown": f"£{amount:,.2f} sent - £{fee:,.2f} fee (5%) = £{receiver_gets:,.2f} receiver gets",
        "sent": amount, "fee": fee, "receiver_gets": receiver_gets, "total_deducted_from_sender": amount,
    }

def preview_p2p(amount: float):
    try:
        return {"ok": True, **calculate_p2p(amount)}
    except Exception as e:
        return {"ok": False, "reason": str(e)}

def set_balance(user_id: str, amount: float):
    BALANCES[user_id] = float(amount)

def get_balance(user_id: str):
    return float(BALANCES.get(user_id, 0.0))

def _audit(event, user_id="", detail=""):
    AUDIT_LOG.append({"time": datetime.now(timezone.utc).isoformat(), "event": event, "user_id": user_id, "detail": detail})

def _check_member_light(user_id, email=None):
    """Light check: just needs to exist + be active. No KYC, No 2FA required for P2P."""
    key = (email or user_id or "").lower()
    user = REG_USERS.get(key) or REG_USERS.get(user_id)
    if not user:
        return {"ok": False, "reason": f"User {user_id} not found"}
    if not user.get("is_active"):
        return {"ok": False, "reason": f"User {user_id} account not active yet - please verify email"}
    return {"ok": True, "user": user}

def _make_tx_id(sender, receiver, amount):
    raw = f"{sender}:{receiver}:{amount}:{time.time()}:{secrets.token_hex(8)}"
    return "P2P-" + hashlib.sha256(raw.encode()).hexdigest()[:16].upper()

def process_p2p_transfer(sender_id: str, receiver_id: str, amount: float, sender_email: str = "", receiver_email: str = "", tx_id: str = "", note: str = ""):
    # 1. Basic - cannot send to self
    if not sender_id or not receiver_id:
        return {"ok": False, "reason": "Sender and receiver required"}
    if sender_id == receiver_id:
        return {"ok": False, "reason": "Cannot transfer to yourself"}

    # 2. Light member check - both active only
    s = _check_member_light(sender_id, email=sender_email)
    if not s["ok"]:
        return {"ok": False, "reason": f"Sender: {s['reason']}"}
    r = _check_member_light(receiver_id, email=receiver_email)
    if not r["ok"]:
        return {"ok": False, "reason": f"Receiver: {r['reason']}"}

    # 3. Very light rate limit - 50/hour, NO cooldown, NO daily limit
    now = time.time()
    e = _RATE.get(sender_id)
    if not e or now - e["first"] > 3600:
        _RATE[sender_id] = {"count": 1, "first": now}
    else:
        if e["count"] >= RATE_LIMIT_P2P:
            return {"ok": False, "reason": "Too many P2P transfers this hour. Try later."}
        e["count"] += 1

    # 4. Amount - flexible £1 to £100k
    if amount is None or not isinstance(amount, (int, float)):
        return {"ok": False, "reason": "Invalid amount"}
    amount = round(float(amount), 2)
    if amount < MIN_P2P:
        return {"ok": False, "reason": f"Minimum P2P is £{MIN_P2P:,.0f}"}
    if amount > MAX_SINGLE_P2P:
        return {"ok": False, "reason": f"Maximum single P2P is £{MAX_SINGLE_P2P:,.0f}"}

    # 5. Duplicate - still keep this one safety
    if tx_id and tx_id in TRANSFERS:
        return {"ok": False, "reason": "Duplicate transfer - already processed", "existing_tx": TRANSFERS[tx_id]}

    # 6. Calculator
    calc = calculate_p2p(amount)

    # 7. Sender balance
    sender_balance = get_balance(sender_id)
    if amount > sender_balance:
        return {"ok": False, "reason": f"Insufficient balance. Balance £{sender_balance:,.2f}", "calculator": calc}

    # 8. Huge only -> review (almost never)
    if amount > REVIEW_ABOVE_P2P:
        tx = _make_tx_id(sender_id, receiver_id, amount)
        return {"ok": False, "reason": "Very large transfer - needs review", "needs_review": True, "tx_id": tx, "calculator": calc}

    # 9. Instant - Sender -amount, Receiver + (amount - fee)
    tx = tx_id or _make_tx_id(sender_id, receiver_id, amount)
    receiver_before = get_balance(receiver_id)
    sender_new = round(sender_balance - amount, 2)
    receiver_new = round(receiver_before + calc["receiver_gets_gbp"], 2)
    BALANCES[sender_id] = sender_new
    BALANCES[receiver_id] = receiver_new

    record = {
        "tx_id": tx, "sender_id": sender_id, "receiver_id": receiver_id,
        "sent_gbp": calc["sent_gbp"], "sent_usd": calc["sent_usd"],
        "fee_gbp": calc["fee_gbp"], "fee_usd": calc["fee_usd"],
        "receiver_gets_gbp": calc["receiver_gets_gbp"], "receiver_gets_usd": calc["receiver_gets_usd"],
        "rate": calc["rate"], "note": note, "status": "completed_instant",
        "sender_balance_after": sender_new, "receiver_balance_after": receiver_new,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    TRANSFERS[tx] = record
    USER_TRANSFERS.setdefault(sender_id, []).append(record)
    USER_TRANSFERS.setdefault(receiver_id, []).append(record)
    _audit("p2p_approved", sender_id, f"£{amount} -> {receiver_id} fee £{calc['fee_gbp']} receiver gets £{calc['receiver_gets_gbp']} tx={tx}")

    return {
        "ok": True, "tx_id": tx, "calculator": calc,
        "sender_balance_after": sender_new, "receiver_balance_after": receiver_new,
        "message": f"P2P instant! Receiver gets £{calc['receiver_gets_gbp']:,.2f} (${calc['receiver_gets_usd']:,.2f}) after £{calc['fee_gbp']:,.2f} fee (5%).",
    }
