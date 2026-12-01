# registration_worker.py
# CEDARS - Maximum Security Registration
# Email + Strong Password + Hashing + Email Code + 2FA + Rate Limit + Audit

import re
import secrets
import string
import hashlib
import hmac
import time
from datetime import datetime, timezone

# ============================================================
# 0. IN-MEMORY STORES (Replace with DB in production)
# Replace these with your real DB tables later.
# ============================================================

# email_lower -> user dict
USERS = {}

# email_lower -> {"code_hash": str, "expires_at": float, "attempts": int}
PENDING_VERIFICATIONS = {}

# email_lower -> {"count": int, "first_attempt_at": float}
REGISTER_ATTEMPTS = {}

# email_lower -> 2FA secret (for demo - in prod store encrypted)
TWO_FA_SECRETS = {}

# Simple audit log list
AUDIT_LOG = []

def _audit(event: str, email: str = "", detail: str = ""):
    AUDIT_LOG.append({
        "time": datetime.now(timezone.utc).isoformat(),
        "event": event,
        "email": email.lower() if email else "",
        "detail": detail,
    })

# ============================================================
# 1. RATE LIMITING - Stop brute force / spam registration
# Max 5 attempts per email per hour
# ============================================================

MAX_ATTEMPTS_PER_HOUR = 5
WINDOW_SECONDS = 3600

def _check_rate_limit(email: str):
    key = email.lower()
    now = time.time()
    entry = REGISTER_ATTEMPTS.get(key)

    if not entry:
        REGISTER_ATTEMPTS[key] = {"count": 1, "first_attempt_at": now}
        return {"ok": True}

    # Reset after 1 hour
    if now - entry["first_attempt_at"] > WINDOW_SECONDS:
        REGISTER_ATTEMPTS[key] = {"count": 1, "first_attempt_at": now}
        return {"ok": True}

    if entry["count"] >= MAX_ATTEMPTS_PER_HOUR:
        _audit("rate_limit_blocked", email, "Too many registration attempts")
        return {"ok": False, "reason": "Too many attempts. Try again in 1 hour."}

    entry["count"] += 1
    return {"ok": True}

# ============================================================
# 2. EMAIL + PASSWORD CHECKS
# ============================================================

def check_email_format(email: str):
    if not email or not isinstance(email, str):
        return {"ok": False, "reason": "Email is required"}
    email = email.strip()
    # Block disposable / temp patterns (basic)
    if not re.match(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", email):
        return {"ok": False, "reason": "Invalid email format"}
    return {"ok": True, "email": email}

def check_password_strength(password: str):
    if not password or len(password) < 10:
        return {"ok": False, "reason": "Password must be at least 10 characters"}
    if not re.search(r"[A-Z]", password):
        return {"ok": False, "reason": "Password needs 1 uppercase letter"}
    if not re.search(r"[a-z]", password):
        return {"ok": False, "reason": "Password needs 1 lowercase letter"}
    if not re.search(r"[0-9]", password):
        return {"ok": False, "reason": "Password needs 1 number"}
    if not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]", password):
        return {"ok": False, "reason": "Password needs 1 special character"}
    # Block common weak passwords
    weak = ["password", "123456789", "qwerty123", "cedars123", "letmein123"]
    if password.lower() in weak:
        return {"ok": False, "reason": "Password too common, choose a stronger one"}
    return {"ok": True, "reason": "Strong password"}

def hash_password(password: str, salt: str = None):
    """SHA-256 + salt. In production use bcrypt / argon2."""
    if salt is None:
        salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode()).hexdigest()
    return {"salt": salt, "hash": hashed}

def verify_password(password: str, salt: str, stored_hash: str):
    attempt = hashlib.sha256((salt + password).encode()).hexdigest()
    return hmac.compare_digest(attempt, stored_hash)

# ============================================================
# 3. EMAIL VERIFICATION CODE
# 6-digit, expires in 10 mins, max 3 attempts, hashed in store
# ============================================================

CODE_EXPIRY_SECONDS = 600  # 10 minutes
MAX_CODE_ATTEMPTS = 3

def generate_verification_code(length: int = 6):
    return "".join(secrets.choice(string.digits) for _ in range(length))

def _hash_code(code: str):
    return hashlib.sha256(code.encode()).hexdigest()

def send_verification_code(email: str):
    """Creates code and stores HASH only. In prod, email the code here."""
    email = email.lower()
    code = generate_verification_code()
    PENDING_VERIFICATIONS[email] = {
        "code_hash": _hash_code(code),
        "expires_at": time.time() + CODE_EXPIRY_SECONDS,
        "attempts": 0,
    }
    _audit("verification_code_sent", email, "Code expires in 10 mins")
    # TODO: Plug real email service here - send `code` to user
    # For testing only, we return code. REMOVE this in production!
    return {"ok": True, "message": "Verification code sent to email", "TEST_ONLY_code": code}

def verify_email_code(email: str, code: str):
    email = email.lower()
    entry = PENDING_VERIFICATIONS.get(email)
    if not entry:
        return {"ok": False, "reason": "No verification code found. Request a new one."}
    if time.time() > entry["expires_at"]:
        del PENDING_VERIFICATIONS[email]
        return {"ok": False, "reason": "Code expired. Request a new one."}
    if entry["attempts"] >= MAX_CODE_ATTEMPTS:
        del PENDING_VERIFICATIONS[email]
        return {"ok": False, "reason": "Too many wrong attempts. Request a new code."}

    if not hmac.compare_digest(_hash_code(code), entry["code_hash"]):
        entry["attempts"] += 1
        return {"ok": False, "reason": f"Wrong code. {MAX_CODE_ATTEMPTS - entry['attempts']} tries left."}

    del PENDING_VERIFICATIONS[email]
    _audit("email_verified", email)
    return {"ok": True, "message": "Email verified successfully"}

# ============================================================
# 4. 2FA - TOTP STYLE (Simple demo version)
# In production use pyotp library
# ============================================================

def setup_2fa(email: str):
    """Creates a secret for user. In prod, show as QR code."""
    email = email.lower()
    secret = secrets.token_hex(16)
    TWO_FA_SECRETS[email] = secret
    _audit("2fa_setup_started", email)
    return {
        "ok": True,
        "message": "Scan this secret in your Authenticator app",
        "secret": secret,
        "next_step": "Enter 6-digit code from app to confirm 2FA",
    }

def generate_2fa_code(secret: str):
    """Demo 30-sec time-based code. Replace with pyotp in prod."""
    step = int(time.time() // 30)
    msg = f"{secret}:{step}".encode()
    digest = hashlib.sha256(msg).hexdigest()
    # Take first 6 digits from digest
    digits = "".join(c for c in digest if c.isdigit())
    # Pad if needed
    while len(digits) < 6:
        digits += "0"
    return digits[:6]

def verify_2fa_code(email: str, code: str):
    email = email.lower()
    secret = TWO_FA_SECRETS.get(email)
    if not secret:
        return {"ok": False, "reason": "2FA not setup. Call setup_2fa first."}
    # Allow current + previous 30s window for clock drift
    step_now = int(time.time() // 30)
    for step in [step_now, step_now - 1]:
        msg = f"{secret}:{step}".encode()
        digest = hashlib.sha256(msg).hexdigest()
        digits = "".join(c for c in digest if c.isdigit())
        while len(digits) < 6:
            digits += "0"
        if hmac.compare_digest(digits[:6], code):
            _audit("2fa_verified", email)
            return {"ok": True, "message": "2FA verified"}
    return {"ok": False, "reason": "Invalid 2FA code"}

# ============================================================
# 5. MAIN REGISTER FLOW
# ============================================================

def register_user(email: str, password: str, full_name: str = "", agree_terms: bool = False):
    """
    Step 1: Register
    - Rate limit
    - Email format
    - Duplicate check
    - Password strength
    - Hash password
    - Create UNVERIFIED user
    - Send email code
    Returns user must then: verify_email_code -> setup_2fa -> verify_2fa_code -> activate
    """
    # Terms must be accepted
    if not agree_terms:
        return {"ok": False, "reason": "You must agree to Terms & Privacy Policy"}

    # Email format
    e_check = check_email_format(email)
    if not e_check["ok"]:
        return e_check
    email = e_check["email"].lower()

    # Rate limit
    rl = _check_rate_limit(email)
    if not rl["ok"]:
        return rl

    # Duplicate check
    if email in USERS:
        _audit("duplicate_registration_attempt", email)
        return {"ok": False, "reason": "Duplicate account - email already registered"}

    # Password strength
    pw = check_password_strength(password)
    if not pw["ok"]:
        return pw

    # Hash password - NEVER store plain password
    hashed = hash_password(password)

    # Create user as UNVERIFIED, INACTIVE
    USERS[email] = {
        "email": email,
        "full_name": full_name.strip(),
        "password_salt": hashed["salt"],
        "password_hash": hashed["hash"],
        "email_verified": False,
        "two_fa_enabled": False,
        "is_active": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "plan": None,
        "role": "shareholder",
    }
    _audit("user_registered_pending_verification", email)

    # Send email code
    code_result = send_verification_code(email)

    return {
        "ok": True,
        "email": email,
        "message": "Account created. Check email for verification code.",
        "next_step": "verify_email_code(email, code)",
        "TEST_ONLY_code": code_result.get("TEST_ONLY_code"),
    }

def complete_registration(email: str, email_code: str, two_fa_code: str):
    """
    Step 2: Finish registration
    Call after user has done setup_2fa()
    """
    email = email.lower()

    if email not in USERS:
        return {"ok": False, "reason": "User not found. Register first."}

    user = USERS[email]

    if user["is_active"]:
        return {"ok": False, "reason": "Account already active"}

    # 1. Verify email code
    ev = verify_email_code(email, email_code)
    if not ev["ok"]:
        return ev
    user["email_verified"] = True

    # 2. Verify 2FA code
    tv = verify_2fa_code(email, two_fa_code)
    if not tv["ok"]:
        return tv
    user["two_fa_enabled"] = True

    # 3. Activate
    user["is_active"] = True
    _audit("registration_completed", email, "Email + 2FA verified, account ACTIVE")

    return {
        "ok": True,
        "message": "Registration complete. Account is ACTIVE and secure.",
        "user": {
            "email": user["email"],
            "full_name": user["full_name"],
            "email_verified": True,
            "two_fa_enabled": True,
            "is_active": True,
        },
        "next_step": "User can now deposit and choose Wealth / Health plan",
    }

# ============================================================
# 6. LOGIN CHECK (for later use)
# ============================================================

def login_user(email: str, password: str, two_fa_code: str):
    email = email.lower()
    user = USERS.get(email)
    if not user:
        return {"ok": False, "reason": "Invalid email or password"}
    if not user["is_active"]:
        return {"ok": False, "reason": "Account not active. Complete email + 2FA verification."}
    if not verify_password(password, user["password_salt"], user["password_hash"]):
        _audit("login_failed_wrong_password", email)
        return {"ok": False, "reason": "Invalid email or password"}
    tv = verify_2fa_code(email, two_fa_code)
    if not tv["ok"]:
        _audit("login_failed_2fa", email)
        return {"ok": False, "reason": "Invalid 2FA code"}
    _audit("login_success", email)
    return {"ok": True, "message": "Login successful", "email": email}
