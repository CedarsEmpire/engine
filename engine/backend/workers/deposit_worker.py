# Deposit Worker
from engine.backend.engines.verification_engine.engine import verify_deposit
from engine.backend.ledger.ledger import record

def process_deposit(user_id: str, amount: float, proof_provided: bool):
    v = verify_deposit(user_id, amount, proof_provided)
    if v["ok"]:
        record(user_id, "credit", amount, "deposit", "deposit_worker")
        return {"status": "success", "message": "Deposit processed successfully"}
    return {"status": "error", "message": v["reason"]}
