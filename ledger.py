# Ledger - Single Source of Truth
import json, os
from datetime import datetime

FILE = os.path.join(os.path.dirname(__file__), "ledger.json")

def _load():
    if not os.path.exists(FILE):
        return []
    try:
        return json.load(open(FILE))
    except:
        return []

def _save(e):
    json.dump(e, open(FILE, "w"), indent=2)

def get_balance(user_id: str):
    t = 0
    for e in _load():
        if e["user_id"] == user_id:
            t += e["amount"] if e["type"] == "credit" else -e["amount"]
    return t

def record(user_id: str, type_: str, amount: float, ref: str, verified_by: str):
    entries = _load()
    entry = {"id": len(entries)+1, "user_id": user_id, "type": type_, "amount": amount, "ref": ref, "verified_by": verified_by, "created_at": datetime.utcnow().isoformat()}
    entries.append(entry)
    _save(entries)
    return entry
