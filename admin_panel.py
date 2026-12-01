# admin_panel.py
# CEDARS - ADMIN PANEL - UNIVERSAL + CRYPTO ONLY
# NO FIAT WITHDRAWAL. Earn in £ -> Exchange to Crypto -> Withdraw Crypto Worldwide
# Features: Users, Balances (£ + Crypto), Transactions, P2P, Withdrawals, Fees, Rates, Audit

import time
import hashlib
from datetime import datetime, timezone, timedelta
from collections import defaultdict

# ============================================================
# IMPORTS - Safe, works even if a worker is missing
# ============================================================
try:
    from registration_worker import USERS as REG_USERS
except Exception:
    REG_USERS = {}

try:
    from kyc_worker import check_kyc, KYC_STORE
except Exception:
    check_kyc = None
    KYC_STORE = {}

try:
    from ledger_worker import ENTRIES as LEDGER_ENTRIES, BALANCES as LEDGER_BALANCES, get_totals, get_fee_summary, get_ledger, get_user_history
except Exception:
    LEDGER_ENTRIES = []
    LEDGER_BALANCES = {}
    get_totals = None
    get_fee_summary = None
    get_ledger = None
    get_user_history = None

try:
    from crypto_worker import (
        CRYPTO_RATES, EXCHANGES, WITHDRAWALS_CRYPTO,
        BALANCES_GBP as CRYPTO_GBP_BALANCES,
        BALANCES_CRYPTO,
        get_crypto_balance, get_gbp_balance, get_all_crypto_balances,
        mark_crypto_withdrawal_paid, set_crypto_price,
        GBP_TO_USD,
    )
except Exception:
    CRYPTO_RATES = {}
    EXCHANGES = {}
    WITHDRAWALS_CRYPTO = {}
    CRYPTO_GBP_BALANCES = {}
    BALANCES_CRYPTO = {}
    GBP_TO_USD = 1.509
    get_crypto_balance = None
    get_gbp_balance = None
    get_all_crypto_balances = None
    mark_crypto_withdrawal_paid = None
    set_crypto_price = None

try:
    from transfer_worker import TRANSFERS as P2P_TRANSFERS
except Exception:
    P2P_TRANSFERS = {}

try:
    from withdrawal_worker import WITHDRAWALS as FIAT_WITHDRAWALS
except Exception:
    FIAT_WITHDRAWALS = {}

# ============================================================
# CONFIG
# ============================================================
ADMIN_AUDIT = []
ADMIN_IDS = {"admin", "cedars_admin"}  # Add your admin user_ids here
SUPPORT_EMAIL = "support@cedars.com"

def _now():
    return datetime.now(timezone.utc)

def _audit(event, admin_id="", detail=""):
    ADMIN_AUDIT.append({
        "time": _now().isoformat(),
        "event": event,
        "admin_id": admin_id,
        "detail": detail,
    })

def _is_admin(admin_id):
    return admin_id in ADMIN_IDS

def _fmt(amount, currency="GBP"):
    sym = {"GBP": "£", "USD": "$", "EUR": "€"}.get(currency, currency + " ")
    return f"{sym}{float(amount):,.2f}"

# ============================================================
# 1. DASHBOARD - One call for everything
# ============================================================
def get_dashboard(admin_id="admin"):
    total_users = len(REG_USERS)
    active_users = sum(1 for u in REG_USERS.values() if u.get("is_active"))
    verified_users = sum(1 for u in REG_USERS.values() if u.get("email_verified"))
    kyc_approved = sum(1 for k in KYC_STORE.values() if k.get("status") == "approved") if KYC_STORE else 0

    # Crypto withdrawals
    pending = [w for w in WITHDRAWALS_CRYPTO.values() if w.get("status") == "pending_payout"]
    paid = [w for w in WITHDRAWALS_CRYPTO.values() if w.get("status") == "paid"]
    pending_gbp_value = round(sum(w.get("receive_gbp_value", 0) for w in pending), 2)
    paid_gbp_value = round(sum(w.get("receive_gbp_value", 0) for w in paid), 2)

    # Fees
    fees = {}
    if get_fee_summary:
        try:
            fees = get_fee_summary()
        except Exception:
            fees = {}

    # P2P
    p2p_count = len(P2P_TRANSFERS)
    p2p_volume = round(sum(float(t.get("sent_gbp", 0)) for t in P2P_TRANSFERS.values()), 2)

    # Exchanges £ -> Crypto
    exc_count = len(EXCHANGES)
    exc_volume_gbp = round(sum(float(t.get("from_gbp", 0)) for t in EXCHANGES.values()), 2)

    return {
        "ok": True,
        "generated_at": _now().isoformat(),
        "users": {"total": total_users, "active": active_users, "email_verified": verified_users, "kyc_approved": kyc_approved},
        "crypto_withdrawals": {"pending_count": len(pending), "pending_gbp_value": pending_gbp_value, "paid_count": len(paid), "paid_gbp_value": paid_gbp_value},
        "p2p": {"count": p2p_count, "volume_gbp": p2p_volume},
        "exchanges_gbp_to_crypto": {"count": exc_count, "volume_gbp": exc_volume_gbp},
        "fees": fees,
        "supported_coins": list(CRYPTO_RATES.keys()) if CRYPTO_RATES else ["USDT", "BTC", "ETH", "BNB", "SOL", "TRX", "LTC", "DOGE"],
        "fiat_withdrawal": "BLOCKED - Crypto Only",
    }

# ============================================================
# 2. USERS - Search, View, Balances, History
# ============================================================
def search_users(query: str = "", limit: int = 50):
    q = (query or "").lower().strip()
    out = []
    for user_id, user in REG_USERS.items():
        email = str(user.get("email", ""))
        name = str(user.get("name", "") or user.get("full_name", ""))
        if not q or q in user_id.lower() or q in email.lower() or q in name.lower():
            out.append({
                "user_id": user_id,
                "email": email,
                "name": name,
                "is_active": bool(user.get("is_active")),
                "email_verified": bool(user.get("email_verified")),
                "two_fa_enabled": bool(user.get("two_fa_enabled")),
                "created_at": user.get("created_at", ""),
            })
        if len(out) >= limit:
            break
    return {"ok": True, "count": len(out), "users": out}

def get_user_details_admin(user_id: str):
    user = REG_USERS.get(user_id)
    if not user:
        # Try by email
        for uid, u in REG_USERS.items():
            if str(u.get("email", "")).lower() == user_id.lower():
                user_id = uid
                user = u
                break
    if not user:
        return {"ok": False, "reason": "User not found"}
    kyc = {}
    if check_kyc:
        try:
            kyc = check_kyc(user_id)
        except Exception:
            kyc = {}
    balances = get_user_balances(user_id)
    return {
        "ok": True,
        "user_id": user_id,
        "email": user.get("email"),
        "name": user.get("name", ""),
        "is_active": bool(user.get("is_active")),
        "email_verified": bool(user.get("email_verified")),
        "two_fa_enabled": bool(user.get("two_fa_enabled")),
        "kyc": kyc,
        "balances": balances,
        "created_at": user.get("created_at", ""),
    }

def get_user_balances(user_id: str):
    gbp = 0.0
    if get_gbp_balance:
        try:
            gbp = get_gbp_balance(user_id)
        except Exception:
            gbp = 0.0
    else:
        gbp = float(CRYPTO_GBP_BALANCES.get(user_id, 0.0))
    crypto = {}
    if get_all_crypto_balances:
        try:
            crypto = get_all_crypto_balances(user_id)
        except Exception:
            crypto = {}
    else:
        crypto = {coin: bal for (uid, coin), bal in BALANCES_CRYPTO.items() if uid == user_id}
    # GBP value of crypto
    crypto_gbp_value = 0.0
    for coin, amt in crypto.items():
        price = CRYPTO_RATES.get(coin, {}).get("price_usd", 0)
        if price:
            crypto_gbp_value += round(float(amt) * price / GBP_TO_USD, 2)
    return {
        "gbp_internal_earnings": round(gbp, 2),
        "crypto": crypto,
        "crypto_gbp_value": round(crypto_gbp_value, 2),
        "total_gbp_value": round(gbp + crypto_gbp_value, 2),
    }

def get_user_transactions(user_id: str, limit: int = 100):
    ledger_tx = []
    if get_user_history:
        try:
            ledger_tx = get_user_history(user_id, limit=limit)
        except Exception:
            ledger_tx = []
    exchanges = [t for t in EXCHANGES.values() if t.get("user_id") == user_id][-limit:]
    crypto_wd = [t for t in WITHDRAWALS_CRYPTO.values() if t.get("user_id") == user_id][-limit:]
    p2p = []
    for t in P2P_TRANSFERS.values():
        if t.get("sender_id") == user_id or t.get("receiver_id") == user_id:
            p2p.append(t)
    p2p = p2p[-limit:]
    return {"ok": True, "ledger": ledger_tx, "exchanges": exchanges, "crypto_withdrawals": crypto_wd, "p2p": p2p}

def admin_adjust_gbp_balance(admin_id: str, user_id: str, amount: float, reason: str = ""):
    if not _is_admin(admin_id):
        return {"ok": False, "reason": "Not admin"}
    old = float(CRYPTO_GBP_BALANCES.get(user_id, 0.0))
    CRYPTO_GBP_BALANCES[user_id] = round(old + float(amount), 2)
    _audit("balance_adjust", admin_id, f"{user_id} {old} -> {CRYPTO_GBP_BALANCES[user_id]} amount={amount} reason={reason}")
    return {"ok": True, "user_id": user_id, "old": old, "new": CRYPTO_GBP_BALANCES[user_id]}

# ============================================================
# 3. CRYPTO WITHDRAWALS - Pending, Approve, Reject, History
# ============================================================
def get_pending_withdrawals(limit: int = 100):
    pending = [w for w in WITHDRAWALS_CRYPTO.values() if w.get("status") == "pending_payout"]
    pending = sorted(pending, key=lambda x: x.get("created_at", ""))[:limit]
    return {"ok": True, "count": len(pending), "pending": pending, "crypto": pending}

def get_all_withdrawals(status: str = "", limit: int = 100):
    out = list(WITHDRAWALS_CRYPTO.values())
    if status:
        out = [w for w in out if w.get("status") == status]
    out = sorted(out, key=lambda x: x.get("created_at", ""), reverse=True)[:limit]
    return {"ok": True, "count": len(out), "withdrawals": out}

def approve_withdrawal(admin_id: str, tx_id: str, blockchain_tx: str = ""):
    if not _is_admin(admin_id):
        return {"ok": False, "reason": "Not admin"}
    w = WITHDRAWALS_CRYPTO.get(tx_id)
    if not w:
        return {"ok": False, "reason": "Transaction not found"}
    if w.get("status") != "pending_payout":
        return {"ok": False, "reason": f"Cannot approve - status is {w.get('status')}"}
    if mark_crypto_withdrawal_paid:
        result = mark_crypto_withdrawal_paid(tx_id, blockchain_tx)
    else:
        w["status"] = "paid"
        w["paid_at"] = _now().isoformat()
        w["blockchain_tx"] = blockchain_tx
        result = {"ok": True, "tx": w}
    _audit("withdrawal_approved", admin_id, f"tx={tx_id} coin={w.get('coin')} amount={w.get('receive_crypto')} to={w.get('wallet_address')} chain={blockchain_tx}")
    return result

def reject_withdrawal(admin_id: str, tx_id: str, reason: str = "Rejected by admin"):
    if not _is_admin(admin_id):
        return {"ok": False, "reason": "Not admin"}
    w = WITHDRAWALS_CRYPTO.get(tx_id)
    if not w:
        return {"ok": False, "reason": "Transaction not found"}
    if w.get("status") != "pending_payout":
        return {"ok": False, "reason": f"Cannot reject - status is {w.get('status')}"}
    # Refund crypto to user
    coin = w.get("coin")
    amt = float(w.get("requested_crypto", 0))
    key = (w.get("user_id"), coin)
    BALANCES_CRYPTO[key] = round(float(BALANCES_CRYPTO.get(key, 0)) + amt, 8)
    w["status"] = "rejected"
    w["rejected_at"] = _now().isoformat()
    w["rejection_reason"] = reason
    _audit("withdrawal_rejected", admin_id, f"tx={tx_id} refunded {amt} {coin} reason={reason}")
    return {"ok": True, "message": f"Rejected and refunded {amt} {coin}", "tx": w}

# ============================================================
# 4. REPORTS - Fees, Volume, Any Currency
# ============================================================
def get_system_report(currency: str = "USD"):
    fees = {}
    totals = {}
    if get_fee_summary:
        try:
            fees = get_fee_summary()
        except Exception:
            fees = {}
    if get_totals:
        try:
            totals = get_totals(currency)
        except Exception:
            totals = {}
    return {
        "ok": True,
        "generated_at": _now().isoformat(),
        "currency": currency,
        "fees": fees,
        "totals": totals,
        "crypto_withdrawals_total": len(WITHDRAWALS_CRYPTO),
        "exchanges_total": len(EXCHANGES),
        "p2p_total": len(P2P_TRANSFERS),
        "users_total": len(REG_USERS),
        "fiat_withdrawal": "BLOCKED",
    }

def get_fee_report():
    if get_ledger:
        try:
            return {"ok": True, **get_ledger()}
        except Exception:
            pass
    return {"ok": True, "entries": LEDGER_ENTRIES, "totals_usd": get_totals("USD") if get_totals else {}}

def get_p2p_report(limit: int = 100):
    out = sorted(P2P_TRANSFERS.values(), key=lambda x: x.get("created_at", ""), reverse=True)[:limit]
    total_sent = round(sum(float(t.get("sent_gbp", 0)) for t in P2P_TRANSFERS.values()), 2)
    total_fees = round(sum(float(t.get("fee_gbp", 0)) for t in P2P_TRANSFERS.values()), 2)
    return {"ok": True, "count": len(out), "total_sent_gbp": total_sent, "total_fees_gbp": total_fees, "transfers": out}

def get_exchange_report(limit: int = 100):
    out = sorted(EXCHANGES.values(), key=lambda x: x.get("created_at", ""), reverse=True)[:limit]
    total_gbp = round(sum(float(t.get("from_gbp", 0)) for t in EXCHANGES.values()), 2)
    total_fees = round(sum(float(t.get("fee_gbp", 0)) for t in EXCHANGES.values()), 2)
    return {"ok": True, "count": len(out), "total_exchanged_gbp": total_gbp, "total_fees_gbp": total_fees, "exchanges": out}

# ============================================================
# 5. CRYPTO RATES - View + Update
# ============================================================
def get_supported_crypto():
    return list(CRYPTO_RATES.keys()) if CRYPTO_RATES else ["USDT", "BTC", "ETH", "BNB", "SOL", "TRX", "LTC", "DOGE"]

def get_crypto_rates():
    if not CRYPTO_RATES:
        return {"USDT": 1.0, "BTC": 97500.0, "ETH": 3400.0, "BNB": 695.0, "SOL": 215.0, "TRX": 0.27, "LTC": 105.0, "DOGE": 0.32}
    return {coin: {"price_usd": v.get("price_usd"), "network": v.get("network"), "min_withdraw": v.get("min_withdraw"), "fee_percent": v.get("fee_percent")} for coin, v in CRYPTO_RATES.items()}

def update_crypto_price(admin_id: str, coin: str, price_usd: float):
    if not _is_admin(admin_id):
        return {"ok": False, "reason": "Not admin"}
    if set_crypto_price:
        result = set_crypto_price(coin, price_usd)
    else:
        coin = coin.upper()
        if coin in CRYPTO_RATES:
            CRYPTO_RATES[coin]["price_usd"] = float(price_usd)
            result = {"ok": True, "coin": coin, "price_usd": float(price_usd)}
        else:
            result = {"ok": False, "reason": "Coin not supported"}
    if result.get("ok"):
        _audit("price_update", admin_id, f"{coin} -> ${price_usd}")
    return result

# ============================================================
# 6. AUDIT
# ============================================================
def get_audit_log(limit: int = 100):
    return {"ok": True, "count": len(ADMIN_AUDIT), "audit": ADMIN_AUDIT[-limit:]}
