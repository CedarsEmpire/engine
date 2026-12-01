# Withdrawal Worker
from engine.backend.engines.verification_engine.engine import verify_withdrawal
from engine.backend.ledger.ledger import record, get_balance

def process_withdrawal(user_id: str, amount: float):
    v = verify_withdrawal(user_id, amount)
    if v["ok"]:
        record(user_id, "debit", amount, "withdrawal", "withdrawal_worker")
        return {"status": "success", "message": "Withdrawal processed successfully", "new_balance": get_balance(user_id)}
    return {"status": "error", "message": v["reason"]}
