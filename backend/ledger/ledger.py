# backend/ledger/ledger.py
import json, os
from datetime import datetime

LEDGER_FILE = os.path.join(os.path.dirname(__file__), "ledger.json")

def _load():
    if not os.path.exists(LEDGER_FILE):
        return []
    with open(LEDGER_FILE) as f:
        return json.load(f)

def _save(entries):
    with open(LEDGER_FILE, "w") as f:
        json.dump(entries, f, indent=2)

def get_balance(user_id: str) -> float:
    total = 0
    for e in _load():
        if e["user_id"] == user_id:
            total += e["amount"] if e["type"] == "credit" else -e["amount"]
    return total

def record(user_id: str, type_: str, amount: float, ref: str, verified_by: str):
    # type_ must be credit or debit
    if type_ not in ["credit", "debit"]:
        raise ValueError("type must be credit/debit")
    if amount <= 0:
        raise ValueError("amount must be > 0")
    entries = _load()
    entry = {
        "id": len(entries) + 1,
        "user_id": user_id,
        "type": type_,
        "amount": amount,
        "ref": ref,
        "verified_by": verified_by,
        "created_at": datetime.utcnow().isoformat()
    }
    entries.append(entry)
    _save(entries)
    return entry
