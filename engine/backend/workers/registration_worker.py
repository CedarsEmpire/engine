# Registration Worker
from engine.backend.engines.verification_engine.engine import verify_registration

def register_user(email: str, existing_emails: list):
    v = verify_registration(email, existing_emails)
    if v["ok"]:
        return {"status": "success", "message": "User registered successfully"}
    return {"status": "error", "message": v["reason"]}
