# crypto_worker.py
# CEDARS - CRYPTO ONLY SYSTEM
# NO FIAT WITHDRAWAL. NO BANK. NO FIAT CURRENCY.
# Flow: Earn in £ (internal) -> Exchange £ to Crypto -> Withdraw in Crypto -> Any wallet worldwide
# Supported: USDT, BTC, ETH, BNB, SOL, TRX, LTC, DOGE

import time
import hashlib
import secrets
import re
from datetime import datetime, timezone, timedelta

# ============================================================
# CONFIG - CRYPTO ONLY
# ============================================================
# £ to Crypto rates - 1 £ = X Crypto
# Update these from CoinGecko / Binance API daily
# Example: £1 = $1.509, USDT $1 = £0.6626, so £1 = 1.509 USDT
GBP_TO_USD = 1.509

CRYPTO_RATES = {
    # coin: { price_usd, network, min_withdraw, fee_percent, decimals }
    "USDT": {"price_usd": 1.00, "network": "TRC20 / BEP20 / ERC20", "min_withdraw": 10.0, "fee_percent": 2.0, "decimals": 2},
    "BTC": {"price_usd": 97500.0, "network": "Bitcoin", "min_withdraw": 0.0005, "fee_percent": 2.0, "decimals": 8},
    "ETH": {"price_usd": 3400.0, "network": "ERC20", "min_withdraw": 0.01, "fee_percent": 2.0, "decimals": 6},
    "BNB": {"price_usd": 695.0, "network": "BEP20", "min_withdraw": 0.02, "fee_percent": 2.0, "decimals": 6},
    "SOL": {"price_usd": 215.0, "network": "Solana", "min_withdraw": 0.05, "fee_percent": 2.0, "decimals": 6},
    "TRX": {"price_usd": 0.27, "network": "TRON", "min_withdraw": 20.0, "fee_percent": 2.0, "decimals": 2},
    "LTC": {"price_usd": 105.0, "network": "Litecoin", "min_withdraw": 0.10, "fee_percent": 2.0, "decimals": 6},
    "DOGE": {"price_usd": 0.32, "network": "Dogecoin", "min_withdraw": 50.0, "fee_percent": 2.0, "decimals": 2},
}

# Internal earning currency is £ - but NEVER paid out as fiat
INTERNAL_CURRENCY = "GBP"
EXCHANGE_FEE_PERCENT = 2.0  # £ -> Crypto exchange fee
WITHDRAW_CRYPTO_FEE_PERCENT = 2.0  # Crypto withdrawal fee (already in coin rates, kept for clarity)
PAYOUT_HOURS = 48  # Withdrawal paid within 48h
DAILY_CRYPTO_LIMIT_GBP = 20000.0  # Max £ value per day to crypto

# Storage - replace with DB
EXCHANGES = {}
WITHDRAWALS_CRYPTO = {}
DAILY_TOTAL_GBP = {}
AUDIT_LOG = []
BALANCES_GBP = {}  # user_id -> £ balance (internal earnings)
BALANCES_CRYPTO = {}  # (user_id, coin) -> crypto balance
LAST_WITHDRAW = {}

def _audit(event, user_id="", detail=""):
    AUDIT_LOG.append({"time": datetime.now(timezone.utc).isoformat(), "event": event, "user_id": user_id, "detail": detail})

def _make_id(prefix, user_id):
    raw = f"{prefix}:{user_id}:{time.time()}:{secrets.token_hex(8)}"
    return f"{prefix}-" + hashlib.sha256(raw.encode()).hexdigest()[:16].upper()

# ============================================================
# BALANCES
# ============================================================
def set_gbp_balance(user_id: str, amount: float):
    BALANCES_GBP[user_id] = round(float(amount), 2)

def get_gbp_balance(user_id: str):
    return float(BALANCES_GBP.get(user_id, 0.0))

def set_crypto_balance(user_id: str, coin: str, amount: float):
    BALANCES_CRYPTO[(user_id, coin.upper())] = float(amount)

def get_crypto_balance(user_id: str, coin: str):
    return float(BALANCES_CRYPTO.get((user_id, coin.upper()), 0.0))

def get_all_crypto_balances(user_id: str):
    return {coin: bal for (uid, coin), bal in BALANCES_CRYPTO.items() if uid == user_id}

# ============================================================
# RATES
# ============================================================
def set_crypto_price(coin: str, price_usd: float):
    coin = coin.upper()
    if coin in CRYPTO_RATES:
        CRYPTO_RATES[coin]["price_usd"] = float(price_usd)
        return {"ok": True, "coin": coin, "price_usd": float(price_usd)}
    return {"ok": False, "reason": "Coin not supported"}

def get_supported_coins():
    return list(CRYPTO_RATES.keys())

def gbp_to_crypto_rate(coin: str):
    """How much crypto is £1 worth? £1 = $1.509 / price_usd"""
    coin = coin.upper()
    price = CRYPTO_RATES[coin]["price_usd"]
    return GBP_TO_USD / price  # e.g. USDT: 1.509, BTC: 0.00001547

# ============================================================
# CALCULATOR - £ -> Crypto (Universal, Automated)
# ============================================================
def calculate_exchange(gbp_amount: float, coin: str):
    """
    £ -> Crypto exchange calculator.
    Example: £1000 -> USDT: fee 2% = £20, net £980 -> 980 * 1.509 = 1478.82 USDT
    Example: £1000 -> BTC: net £980 -> $1478.82 / 97500 = 0.01516 BTC
    """
    coin = coin.upper()
    if coin not in CRYPTO_RATES:
        return {"ok": False, "reason": f"Coin {coin} not supported. Supported: {list(CRYPTO_RATES.keys())}"}
    gbp_amount = round(float(gbp_amount), 2)
    if gbp_amount <= 0:
        return {"ok": False, "reason": "Amount must be > 0"}
    fee_gbp = round(gbp_amount * (EXCHANGE_FEE_PERCENT / 100.0), 2)
    net_gbp = round(gbp_amount - fee_gbp, 2)
    net_usd = round(net_gbp * GBP_TO_USD, 2)
    rate = gbp_to_crypto_rate(coin)
    crypto_amount = round(net_usd / CRYPTO_RATES[coin]["price_usd"], CRYPTO_RATES[coin]["decimals"])
    return {
        "ok": True,
        "from_gbp": gbp_amount,
        "to_coin": coin,
        "exchange_fee_percent": EXCHANGE_FEE_PERCENT,
        "exchange_fee_gbp": fee_gbp,
        "net_gbp": net_gbp,
        "net_usd": net_usd,
        "rate_gbp_to_crypto": rate,
        "crypto_price_usd": CRYPTO_RATES[coin]["price_usd"],
        "crypto_amount": crypto_amount,
        "network": CRYPTO_RATES[coin]["network"],
        "display": f"£{gbp_amount:,.2f} - £{fee_gbp:,.2f} fee (2%) = £{net_gbp:,.2f} -> {crypto_amount} {coin}",
    }

def calculate_crypto_withdrawal(crypto_amount: float, coin: str):
    """Crypto withdrawal calculator - fee in crypto."""
    coin = coin.upper()
    if coin not in CRYPTO_RATES:
        return {"ok": False, "reason": "Coin not supported"}
    crypto_amount = float(crypto_amount)
    fee = round(crypto_amount * (WITHDRAW_CRYPTO_FEE_PERCENT / 100.0), CRYPTO_RATES[coin]["decimals"])
    receive = round(crypto_amount - fee, CRYPTO_RATES[coin]["decimals"])
    usd_value = round(receive * CRYPTO_RATES[coin]["price_usd"], 2)
    gbp_value = round(usd_value / GBP_TO_USD, 2)
    payout_by = (datetime.now(timezone.utc) + timedelta(hours=PAYOUT_HOURS)).isoformat()
    return {
        "ok": True,
        "coin": coin,
        "requested_crypto": crypto_amount,
        "fee_percent": WITHDRAW_CRYPTO_FEE_PERCENT,
        "fee_crypto": fee,
        "receive_crypto": receive,
        "receive_usd_value": usd_value,
        "receive_gbp_value": gbp_value,
        "payout_within_hours": PAYOUT_HOURS,
        "payout_by": payout_by,
        "display": f"{crypto_amount} {coin} - {fee} {coin} fee (2%) = {receive} {coin} you receive",
    }

def preview_exchange(gbp_amount: float, coin: str):
    return calculate_exchange(gbp_amount, coin)

def preview_crypto_withdrawal(crypto_amount: float, coin: str):
    return calculate_crypto_withdrawal(crypto_amount, coin)

# ============================================================
# WALLET VALIDATION - Worldwide, any wallet
# ============================================================
def validate_wallet(coin: str, address: str):
    coin = coin.upper()
    address = (address or "").strip()
    if len(address) < 20:
        return {"ok": False, "reason": "Wallet address too short"}
    if coin == "BTC" and not (address.startswith("bc1") or address.startswith("1") or address.startswith("3")):
        return {"ok": False, "reason": "Invalid BTC address"}
    if coin in ["ETH", "BNB"] and not (address.startswith("0x") and len(address) == 42):
        return {"ok": False, "reason": f"Invalid {coin} address - must start with 0x and be 42 chars"}
    if coin == "USDT" and not (address.startswith("T") or address.startswith("0x") or address.startswith("bc1")):
        return {"ok": False, "reason": "Invalid USDT address - use TRC20 (T...), ERC20/BEP20 (0x...)"}
    if coin == "TRX" and not address.startswith("T"):
        return {"ok": False, "reason": "Invalid TRX address - must start with T"}
    if coin == "SOL" and len(address) < 32:
        return {"ok": False, "reason": "Invalid SOL address"}
    if coin == "LTC" and not (address.startswith("L") or address.startswith("M") or address.startswith("ltc1")):
        return {"ok": False, "reason": "Invalid LTC address"}
    if coin == "DOGE" and not address.startswith("D"):
        return {"ok": False, "reason": "Invalid DOGE address"}
    # Reject exchange / scam patterns - basic
    if " " in address:
        return {"ok": False, "reason": "Wallet address cannot contain spaces"}
    return {"ok": True}

# ============================================================
# 1. EXCHANGE £ -> CRYPTO (Internal, Instant)
# ============================================================
def exchange_gbp_to_crypto(user_id: str, gbp_amount: float, coin: str):
    if not user_id:
        return {"ok": False, "reason": "user_id required"}
    coin = coin.upper()
    calc = calculate_exchange(gbp_amount, coin)
    if not calc["ok"]:
        return calc
    gbp_amount = calc["from_gbp"]
    # Check £ balance
    bal = get_gbp_balance(user_id)
    if gbp_amount > bal:
        return {"ok": False, "reason": f"Insufficient £ balance. Balance £{bal:,.2f}", "calculator": calc}
    # Deduct £, credit Crypto
    BALANCES_GBP[user_id] = round(bal - gbp_amount, 2)
    old_crypto = get_crypto_balance(user_id, coin)
    new_crypto = round(old_crypto + calc["crypto_amount"], CRYPTO_RATES[coin]["decimals"])
    BALANCES_CRYPTO[(user_id, coin)] = new_crypto
    tx = _make_id("EXC", user_id)
    rec = {
        "tx_id": tx, "user_id": user_id, "type": "exchange",
        "from_gbp": gbp_amount, "fee_gbp": calc["exchange_fee_gbp"], "net_gbp": calc["net_gbp"],
        "to_coin": coin, "crypto_amount": calc["crypto_amount"],
        "rate": calc["rate_gbp_to_crypto"], "price_usd": calc["crypto_price_usd"],
        "gbp_balance_after": BALANCES_GBP[user_id], "crypto_balance_after": new_crypto,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    EXCHANGES[tx] = rec
    _audit("exchange_gbp_to_crypto", user_id, f"£{gbp_amount} -> {calc['crypto_amount']} {coin} tx={tx}")
    return {"ok": True, "tx_id": tx, "calculator": calc, "gbp_balance_after": BALANCES_GBP[user_id], "crypto_balance_after": new_crypto, "message": f"Exchanged! You now have {new_crypto} {coin}"}

# ============================================================
# 2. WITHDRAW CRYPTO TO WALLET - Worldwide, 48h, Tight Security
# ============================================================
def withdraw_crypto(user_id: str, coin: str, crypto_amount: float, wallet_address: str, network: str = "", email: str = "", two_fa_code: str = "", email_otp: str = "", tx_id: str = ""):
    """
    Withdraw in Crypto only. NO fiat.
    Requires: wallet + amount + auth (2FA + Email OTP + KYC checked by caller / withdrawal_worker).
    """
    coin = coin.upper()
    if coin not in CRYPTO_RATES:
        return {"ok": False, "reason": f"Coin {coin} not supported"}
    # 1. Wallet
    w = validate_wallet(coin, wallet_address)
    if not w["ok"]:
        return w
    # 2. Amount + Min
    if crypto_amount is None or float(crypto_amount) <= 0:
        return {"ok": False, "reason": "Invalid amount"}
    crypto_amount = float(crypto_amount)
    min_w = CRYPTO_RATES[coin]["min_withdraw"]
    if crypto_amount < min_w:
        return {"ok": False, "reason": f"Minimum withdrawal for {coin} is {min_w} {coin}"}
    # 3. Duplicate
    if tx_id and tx_id in WITHDRAWALS_CRYPTO:
        return {"ok": False, "reason": "Duplicate withdrawal", "existing_tx": WITHDRAWALS_CRYPTO[tx_id]}
    # 4. Auth - require codes (caller should also verify KYC)
    if not two_fa_code:
        return {"ok": False, "reason": "2FA code required for crypto withdrawal"}
    if not email_otp:
        return {"ok": False, "reason": "Email OTP required for crypto withdrawal"}
    # 5. Balance
    bal = get_crypto_balance(user_id, coin)
    if crypto_amount > bal:
        return {"ok": False, "reason": f"Insufficient {coin} balance. Balance {bal} {coin}"}
    # 6. Daily limit in £ value
    calc_w = calculate_crypto_withdrawal(crypto_amount, coin)
    gbp_value = calc_w["receive_gbp_value"] + round((crypto_amount * CRYPTO_RATES[coin]["price_usd"] / GBP_TO_USD) * 0.02, 2)  # approx total
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    key = f"{user_id}:{today}"
    total_today = DAILY_TOTAL_GBP.get(key, 0)
    if total_today + gbp_value > DAILY_CRYPTO_LIMIT_GBP:
        return {"ok": False, "reason": f"Daily crypto limit £{DAILY_CRYPTO_LIMIT_GBP:,.0f} exceeded. Already withdrew £{total_today:,.2f} today."}
    # 7. Deduct + PENDING payout within 48h
    new_bal = round(bal - crypto_amount, CRYPTO_RATES[coin]["decimals"])
    BALANCES_CRYPTO[(user_id, coin)] = new_bal
    DAILY_TOTAL_GBP[key] = round(total_today + gbp_value, 2)
    tx = tx_id or _make_id("WCR", user_id)
    payout_by = calc_w["payout_by"]
    rec = {
        "tx_id": tx, "user_id": user_id, "type": "crypto_withdrawal",
        "coin": coin, "network": network or CRYPTO_RATES[coin]["network"],
        "wallet_address": wallet_address,
        "requested_crypto": crypto_amount, "fee_crypto": calc_w["fee_crypto"], "receive_crypto": calc_w["receive_crypto"],
        "receive_usd_value": calc_w["receive_usd_value"], "receive_gbp_value": calc_w["receive_gbp_value"],
        "status": "pending_payout", "payout_within_hours": PAYOUT_HOURS, "payout_by": payout_by,
        "crypto_balance_before": bal, "crypto_balance_after": new_bal,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    WITHDRAWALS_CRYPTO[tx] = rec
    _audit("crypto_withdrawal", user_id, f"{crypto_amount} {coin} -> {wallet_address} receive {calc_w['receive_crypto']} {coin} tx={tx}")
    return {
        "ok": True, "tx_id": tx, "calculator": calc_w,
        "status": "pending_payout", "payout_by": payout_by,
        "crypto_balance_after": new_bal,
        "message": f"Crypto withdrawal approved. You receive {calc_w['receive_crypto']} {coin} to your wallet within 48h. Fee {calc_w['fee_crypto']} {coin} (2%). NO FIAT.",
    }

def mark_crypto_withdrawal_paid(tx_id: str, blockchain_tx: str = ""):
    rec = WITHDRAWALS_CRYPTO.get(tx_id)
    if not rec:
        return {"ok": False, "reason": "Transaction not found"}
    if rec["status"] == "paid":
        return {"ok": False, "reason": "Already paid"}
    rec["status"] = "paid"
    rec["paid_at"] = datetime.now(timezone.utc).isoformat()
    rec["blockchain_tx"] = blockchain_tx
    _audit("crypto_withdrawal_paid", rec["user_id"], f"Paid {rec['receive_crypto']} {rec['coin']} tx={tx_id} chain={blockchain_tx}")
    return {"ok": True, "message": "Crypto withdrawal marked as paid", "tx": rec}
