# Verification Engine - Trust Layer
from engine.backend.ledger.ledger import get_balance

def verify_deposit(user_id: str, amount: float, proof_provided: bool):
    if amount <= 0:
        return {"ok": False, "reason": "Invalid amount"}
    if not proof_provided:
        return {"ok": False, "reason": "No proof provided"}
    if amount > 10000:
        return {"ok": False, "reason": "High value - needs human review", "needs_review": True}
    return {"ok": True, "reason": "Verified"}

def verify_withdrawal(user_id: str, amount: float):
    balance = get_balance(user_id)
    if amount <= 0:
        return {"ok": False, "reason": "Invalid amount"}
    if amount > balance:
        return {"ok": False, "reason": "Insufficient balance"}
    if amount > 5000:
        return {"ok": False, "reason": "High value - needs human review", "needs_review": True}
    return {"ok": True, "reason": "Verified", "balance": balance}

def verify_registration(email: str, existing_emails: list):
    if "@" not in email:
        return {"ok": False, "reason": "Invalid email"}
    if email.lower() in [e.lower() for e in existing_emails]:
        return {"ok": False, "reason": "Duplicate account"}
    return {"ok": True, "reason": "Verified"}
