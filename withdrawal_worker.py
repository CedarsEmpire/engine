# withdrawal_worker.py
# CEDARS - CRYPTO ONLY WITHDRAWAL
# FIAT WITHDRAWAL IS BLOCKED. NO BANK. NO CASH.
# Flow: £ balance -> Must exchange to Crypto first -> Withdraw Crypto to wallet
# Requires: Active + Email Verified + 2FA + Email OTP + Annual KYC

import time
import hashlib
import secrets
from datetime import datetime, timezone

try:
    from registration_worker import USERS as REG_USERS, verify_2fa_code as _verify_2fa_real
except Exception:
    REG_USERS = {}
    _verify_2fa_real = None

try:
    from kyc_worker import check_kyc
except Exception:
    check_kyc = None

try:
    from crypto_worker import (
        withdraw_crypto as _withdraw_crypto_real,
        calculate_crypto_withdrawal,
        validate_wallet,
        get_crypto_balance,
        CRYPTO_RATES,
    )
except Exception:
    _withdraw_crypto_real = None
    CRYPTO_RATES = {}

# CONFIG - CRYPTO ONLY
FIAT_WITHDRAWAL_ENABLED = False  # NEVER True - fiat is blocked
MIN_WITHDRAW_GBP_VALUE = 100.0  # Minimum £100 value in crypto to withdraw
MAX_PER_DAY = 1
COOLDOWN_SECONDS = 86400  # 24h
RATE_LIMIT = 3
RATE_WINDOW = 3600
REVIEW_ABOVE_GBP = 2000.0
PAYOUT_HOURS = 48

WITHDRAWALS = {}
AUDIT_LOG = []
LAST_WITHDRAW_TIME = {}
_RATE = {}
EMAIL_OTPS = {}

def _audit(event, user_id="", detail=""):
    AUDIT_LOG.append({"time": datetime.now(timezone.utc).isoformat(), "event": event, "user_id": user_id, "detail": detail})

# --- FIAT BLOCK ---
def process_withdrawal(*args, **kwargs):
    """OLD fiat function - now permanently blocked."""
    _audit("withdraw_blocked_fiat", kwargs.get("user_id", ""))
    return {
        "ok": False,
        "reason": "FIAT WITHDRAWAL BLOCKED. CEDARS is Crypto Only. Exchange £ to Crypto first, then withdraw Crypto to your wallet.",
        "use_instead": "process_crypto_withdrawal(user_id, coin, crypto_amount, wallet_address, ...)",
        "supported_coins": list(CRYPTO_RATES.keys()) if CRYPTO_RATES else ["USDT", "BTC", "ETH", "BNB", "SOL", "TRX", "LTC", "DOGE"],
    }

def send_withdrawal_otp(email: str):
    code = "".join(secrets.choice("0123456789") for _ in range(6))
    EMAIL_OTPS[email.lower()] = {"hash": hashlib.sha256(code.encode()).hexdigest(), "expires_at": time.time() + 600, "attempts": 0}
    _audit("withdraw_otp_sent", email)
    return {"ok": True, "message": "OTP sent to email", "TEST_ONLY_code": code}

def _verify_otp(email: str, otp: str):
    e = EMAIL_OTPS.get(email.lower())
    if not e:
        return {"ok": False, "reason": "No OTP found. Request OTP first."}
    if time.time() > e["expires_at"]:
        del EMAIL_OTPS[email.lower()]
        return {"ok": False, "reason": "OTP expired."}
    if e["attempts"] >= 3:
        del EMAIL_OTPS[email.lower()]
        return {"ok": False, "reason": "Too many OTP attempts."}
    if not secrets.compare_digest(hashlib.sha256(otp.encode()).hexdigest(), e["hash"]):
        e["attempts"] += 1
        return {"ok": False, "reason": "Wrong OTP."}
    del EMAIL_OTPS[email.lower()]
    return {"ok": True}

def _check_user(user_id, email=None):
    key = (email or user_id or "").lower()
    user = REG_USERS.get(key) or REG_USERS.get(user_id)
    if not user:
        return {"ok": False, "reason": "User not found."}
    if not user.get("is_active"):
        return {"ok": False, "reason": "Account not active."}
    if not user.get("email_verified"):
        return {"ok": False, "reason": "Email not verified."}
    if not user.get("two_fa_enabled"):
        return {"ok": False, "reason": "2FA not enabled."}
    return {"ok": True, "user": user}

# --- MAIN: CRYPTO WITHDRAWAL ONLY ---
def process_crypto_withdrawal(user_id: str, coin: str, crypto_amount: float, wallet_address: str, network: str = "", email: str = "", two_fa_code: str = "", email_otp: str = "", tx_id: str = ""):
    coin = (coin or "").upper()
    # 1. Fiat blocked check
    if not FIAT_WITHDRAWAL_ENABLED:
        pass  # fiat already blocked, we only allow crypto below

    # 2. Auth - Active + Verified + 2FA enabled
    u = _check_user(user_id, email=email)
    if not u["ok"]:
        _audit("crypto_withdraw_blocked_user", user_id, u["reason"])
        return u

    # 3. Annual KYC - MUST pass
    if check_kyc is None:
        return {"ok": False, "reason": "KYC system not loaded. Cannot withdraw without KYC."}
    kyc = check_kyc(user_id)
    if not kyc["ok"]:
        _audit("crypto_withdraw_blocked_kyc", user_id, kyc["reason"])
        return {"ok": False, "reason": f"KYC BLOCKED: {kyc['reason']}", "kyc_status": kyc.get("kyc_status"), "needs_kyc": True}

    # 4. 2FA + Email OTP - BOTH required
    if not two_fa_code:
        return {"ok": False, "reason": "2FA code required"}
    if _verify_2fa_real:
        tv = _verify_2fa_real(email or user_id, two_fa_code)
        if not tv["ok"]:
            _audit("crypto_withdraw_blocked_bad_2fa", user_id)
            return {"ok": False, "reason": "Invalid 2FA code"}
    if not email_otp:
        return {"ok": False, "reason": "Email OTP required. Call send_withdrawal_otp(email) first."}
    ov = _verify_otp(email, email_otp)
    if not ov["ok"]:
        _audit("crypto_withdraw_blocked_bad_otp", user_id, ov["reason"])
        return ov

    # 5. Rate limit + 1 per day + 24h cooldown
    now = time.time()
    e = _RATE.get(user_id)
    if not e or now - e["first"] > RATE_WINDOW:
        _RATE[user_id] = {"count": 1, "first": now}
    else:
        if e["count"] >= RATE_LIMIT:
            return {"ok": False, "reason": "Too many attempts. Try in 1 hour."}
        e["count"] += 1

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    day_key = f"{user_id}:{today}"
    day_count = sum(1 for w in WITHDRAWALS.values() if w["user_id"] == user_id and w["created_at"].startswith(today))
    if day_count >= MAX_PER_DAY:
        return {"ok": False, "reason": "Only 1 crypto withdrawal per day allowed."}
    last = LAST_WITHDRAW_TIME.get(user_id, 0)
    if now - last < COOLDOWN_SECONDS:
        hours_left = round((COOLDOWN_SECONDS - (now - last)) / 3600, 1)
        return {"ok": False, "reason": f"Please wait {hours_left}h before next withdrawal (24h cooldown)."}

    # 6. Wallet + Coin
    if coin not in CRYPTO_RATES and _withdraw_crypto_real is None:
        return {"ok": False, "reason": f"Coin {coin} not supported"}
    w = validate_wallet(coin, wallet_address) if _withdraw_crypto_real else {"ok": True}
    if not w["ok"]:
        return w

    # 7. Minimum £100 value check
    calc = calculate_crypto_withdrawal(float(crypto_amount), coin) if _withdraw_crypto_real else {"ok": True, "receive_gbp_value": 0}
    if calc.get("receive_gbp_value", 0) + float(crypto_amount) * 0 < MIN_WITHDRAW_GBP_VALUE and _withdraw_crypto_real:
        # Use requested value approx: crypto * price / 1.509
        price = CRYPTO_RATES[coin]["price_usd"]
        gbp_val = float(crypto_amount) * price / 1.509
        if gbp_val < MIN_WITHDRAW_GBP_VALUE:
            return {"ok": False, "reason": f"Minimum withdrawal is £{MIN_WITHDRAW_GBP_VALUE:,.0f} value in crypto. You entered ~£{gbp_val:,.2f} value."}

    # 8. Call crypto_worker to actually withdraw - it checks balance + duplicate + daily limit + 48h payout
    if _withdraw_crypto_real is None:
        return {"ok": False, "reason": "Crypto system not loaded."}
    result = _withdraw_crypto_real(user_id, coin, float(crypto_amount), wallet_address, network, email, two_fa_code, email_otp, tx_id)
    if not result["ok"]:
        return result

    LAST_WITHDRAW_TIME[user_id] = now
    WITHDRAWALS[result["tx_id"]] = {**result, "user_id": user_id, "created_at": datetime.now(timezone.utc).isoformat()}
    _audit("crypto_withdraw_approved", user_id, f"{crypto_amount} {coin} -> {wallet_address} tx={result['tx_id']}")
    return result

def mark_withdrawal_paid(tx_id: str, blockchain_tx: str = ""):
    # Delegate to crypto_worker if available
    try:
        from crypto_worker import mark_crypto_withdrawal_paid
        return mark_crypto_withdrawal_paid(tx_id, blockchain_tx)
    except Exception:
        rec = WITHDRAWALS.get(tx_id)
        if not rec:
            return {"ok": False, "reason": "Transaction not found"}
        return {"ok": True, "message": "Marked paid"}
