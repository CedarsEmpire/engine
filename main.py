# main.py
# CEDARS - MAIN ENTRY POINT - UNIVERSAL + CRYPTO ONLY
# NO FIAT WITHDRAWAL. Earn in £ -> Exchange to Crypto -> Withdraw Crypto Worldwide
# Ties together: registration, KYC, ledger, crypto, P2P, withdrawal, admin
# Run: python main.py

import time
import sys
from datetime import datetime, timezone

# ============================================================
# SAFE IMPORTS - App still runs even if one worker is missing
# ============================================================
try:
    from registration_worker import register_user, verify_email, login_user, reset_password, USERS as REG_USERS
except Exception as e:
    print(f"[WARN] registration_worker not loaded: {e}")
    register_user = verify_email = login_user = reset_password = None
    REG_USERS = {}

try:
    from kyc_worker import submit_kyc, check_kyc
except Exception as e:
    print(f"[WARN] kyc_worker not loaded: {e}")
    submit_kyc = check_kyc = None

try:
    from ledger_worker import (
        get_balance, get_all_balances, get_user_history,
        get_fee_summary, get_totals, record_entry,
    )
except Exception as e:
    print(f"[WARN] ledger_worker not loaded: {e}")
    get_balance = get_all_balances = get_user_history = get_fee_summary = get_totals = record_entry = None

try:
    from crypto_worker import (
        CRYPTO_RATES, get_supported_coins,
        calculate_exchange, exchange_gbp_to_crypto,
        calculate_crypto_withdrawal,
        get_crypto_balance, get_gbp_balance, get_all_crypto_balances,
        validate_wallet,
    )
except Exception as e:
    print(f"[WARN] crypto_worker not loaded: {e}")
    CRYPTO_RATES = {}
    get_supported_coins = calculate_exchange = exchange_gbp_to_crypto = None
    calculate_crypto_withdrawal = get_crypto_balance = get_gbp_balance = None
    get_all_crypto_balances = validate_wallet = None

try:
    from transfer_worker import initiate_transfer, get_transfer_history
except Exception as e:
    print(f"[WARN] transfer_worker not loaded: {e}")
    initiate_transfer = get_transfer_history = None

try:
    from withdrawal_worker import process_crypto_withdrawal, process_withdrawal, send_withdrawal_otp
except Exception as e:
    print(f"[WARN] withdrawal_worker not loaded: {e}")
    process_crypto_withdrawal = process_withdrawal = send_withdrawal_otp = None

try:
    from admin_panel import (
        get_dashboard, search_users, get_user_details_admin,
        get_user_balances, get_user_transactions,
        get_pending_withdrawals, approve_withdrawal, reject_withdrawal,
        get_system_report, get_crypto_rates, update_crypto_price,
    )
except Exception as e:
    print(f"[WARN] admin_panel not loaded: {e}")
    get_dashboard = search_users = get_user_details_admin = None
    get_user_balances = get_user_transactions = None
    get_pending_withdrawals = approve_withdrawal = reject_withdrawal = None
    get_system_report = get_crypto_rates = update_crypto_price = None

# ============================================================
# HELPERS
# ============================================================
def _inp(prompt):
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
        sys.exit(0)

def _pause():
    _inp("\nPress Enter to continue...")

def _show(result):
    print("\n--- RESULT ---")
    print(result)
    print("--------------")

def _require(fn, name):
    if fn is None:
        print(f"{name} not loaded. Check that file exists.")
        return False
    return True

# ============================================================
# USER MENU
# ============================================================
def user_menu():
    while True:
        print("\n========== CEDARS - USER MENU ==========")
        print("1. Register")
        print("2. Login")
        print("3. Verify Email")
        print("4. Submit KYC")
        print("5. Check KYC")
        print("6. Check My Balances (£ + Crypto)")
        print("7. My History")
        print("8. Exchange £ -> Crypto")
        print("9. Preview Exchange £ -> Crypto")
        print("10. Preview Crypto Withdrawal")
        print("11. Withdraw Crypto to Wallet (48h, Worldwide)")
        print("12. P2P Transfer (Instant, 5% fee)")
        print("13. Back to Main Menu")
        print("0. Exit")
        c = _inp("Choose: ")

        if c == "1":
            email = _inp("Email: ")
            pwd = _inp("Password: ")
            name = _inp("Full name: ")
            if _require(register_user, "register_user"):
                _show(register_user(email, pwd, name))
            _pause()
        elif c == "2":
            email = _inp("Email: ")
            pwd = _inp("Password: ")
            if _require(login_user, "login_user"):
                _show(login_user(email, pwd))
            _pause()
        elif c == "3":
            email = _inp("Email: ")
            code = _inp("Verification code: ")
            if _require(verify_email, "verify_email"):
                _show(verify_email(email, code))
            _pause()
        elif c == "4":
            uid = _inp("User ID / Email: ")
            doc = _inp("Document type (passport/id/license): ")
            num = _inp("Document number: ")
            if _require(submit_kyc, "submit_kyc"):
                _show(submit_kyc(uid, doc, num))
            _pause()
        elif c == "5":
            uid = _inp("User ID / Email: ")
            if _require(check_kyc, "check_kyc"):
                _show(check_kyc(uid))
            _pause()
        elif c == "6":
            uid = _inp("User ID / Email: ")
            print(f"\n£ Balance: {get_gbp_balance(uid) if get_gbp_balance else 'N/A'}")
            print(f"Crypto: {get_all_crypto_balances(uid) if get_all_crypto_balances else 'N/A'}")
            if get_user_balances:
                _show(get_user_balances(uid))
            _pause()
        elif c == "7":
            uid = _inp("User ID / Email: ")
            if _require(get_user_history, "get_user_history"):
                _show(get_user_history(uid))
            _pause()
        elif c == "8":
            uid = _inp("User ID: ")
            try:
                amt = float(_inp("£ Amount to exchange (e.g. 1000): "))
            except ValueError:
                print("Invalid amount"); continue
            coin = _inp("Coin (USDT/BTC/ETH/BNB/SOL/TRX/LTC/DOGE): ").upper()
            if _require(exchange_gbp_to_crypto, "exchange_gbp_to_crypto"):
                _show(exchange_gbp_to_crypto(uid, amt, coin))
            _pause()
        elif c == "9":
            try:
                amt = float(_inp("£ Amount (e.g. 1000): "))
            except ValueError:
                print("Invalid amount"); continue
            coin = _inp("Coin: ").upper()
            if _require(calculate_exchange, "calculate_exchange"):
                _show(calculate_exchange(amt, coin))
            _pause()
        elif c == "10":
            try:
                amt = float(_inp("Crypto amount (e.g. 1000): "))
            except ValueError:
                print("Invalid amount"); continue
            coin = _inp("Coin: ").upper()
            if _require(calculate_crypto_withdrawal, "calculate_crypto_withdrawal"):
                _show(calculate_crypto_withdrawal(amt, coin))
            _pause()
        elif c == "11":
            print("\n--- CRYPTO WITHDRAWAL - NO FIAT ---")
            print("You MUST have: Active + Email Verified + 2FA + Annual KYC")
            uid = _inp("User ID: ")
            email = _inp("Email: ")
            coin = _inp("Coin (USDT/BTC/ETH/BNB/SOL/TRX/LTC/DOGE): ").upper()
            try:
                amt = float(_inp(f"{coin} Amount: "))
            except ValueError:
                print("Invalid amount"); continue
            wallet = _inp("Wallet address: ")
            network = _inp("Network (e.g. TRC20 / BEP20 / ERC20 - Enter for default): ")
            fa = _inp("2FA code (6 digits): ")
            # Send OTP first
            if send_withdrawal_otp:
                otp_res = send_withdrawal_otp(email)
                print(otp_res)
                # TEST_ONLY code is printed in dev - remove in production
            otp = _inp("Email OTP (6 digits): ")
            if _require(process_crypto_withdrawal, "process_crypto_withdrawal"):
                _show(process_crypto_withdrawal(uid, coin, amt, wallet, network, email, fa, otp))
            _pause()
        elif c == "12":
            sender = _inp("Sender ID: ")
            receiver = _inp("Receiver ID / Email: ")
            try:
                amt = float(_inp("£ Amount: "))
            except ValueError:
                print("Invalid amount"); continue
            if _require(initiate_transfer, "initiate_transfer"):
                _show(initiate_transfer(sender, receiver, amt))
            _pause()
        elif c == "13":
            return
        elif c == "0":
            print("Bye!"); sys.exit(0)
        else:
            print("Invalid choice")

# ============================================================
# ADMIN MENU
# ============================================================
def admin_menu():
    admin_id = _inp("Admin ID (admin / cedars_admin): ")
    while True:
        print("\n========== CEDARS - ADMIN MENU ==========")
        print("1. Dashboard")
        print("2. Search Users")
        print("3. User Details + Balances")
        print("4. User Transactions")
        print("5. Pending Crypto Withdrawals")
        print("6. Approve Withdrawal (enter blockchain tx)")
        print("7. Reject Withdrawal (auto-refund)")
        print("8. System Report / Fees")
        print("9. Crypto Rates")
        print("10. Update Crypto Price")
        print("11. Back to Main Menu")
        print("0. Exit")
        c = _inp("Choose: ")

        if c == "1":
            if _require(get_dashboard, "get_dashboard"):
                _show(get_dashboard(admin_id))
            _pause()
        elif c == "2":
            q = _inp("Search (name/email/id, blank = all): ")
            if _require(search_users, "search_users"):
                _show(search_users(q))
            _pause()
        elif c == "3":
            uid = _inp("User ID / Email: ")
            if _require(get_user_details_admin, "get_user_details_admin"):
                _show(get_user_details_admin(uid))
            _pause()
        elif c == "4":
            uid = _inp("User ID / Email: ")
            if _require(get_user_transactions, "get_user_transactions"):
                _show(get_user_transactions(uid))
            _pause()
        elif c == "5":
            if _require(get_pending_withdrawals, "get_pending_withdrawals"):
                _show(get_pending_withdrawals())
            _pause()
        elif c == "6":
            tx = _inp("Withdrawal TX ID (WCR-...): ")
            chain = _inp("Blockchain TX hash: ")
            if _require(approve_withdrawal, "approve_withdrawal"):
                _show(approve_withdrawal(admin_id, tx, chain))
            _pause()
        elif c == "7":
            tx = _inp("Withdrawal TX ID: ")
            reason = _inp("Reason: ")
            if _require(reject_withdrawal, "reject_withdrawal"):
                _show(reject_withdrawal(admin_id, tx, reason))
            _pause()
        elif c == "8":
            if _require(get_system_report, "get_system_report"):
                _show(get_system_report("USD"))
            _pause()
        elif c == "9":
            if _require(get_crypto_rates, "get_crypto_rates"):
                _show(get_crypto_rates())
            else:
                print(CRYPTO_RATES)
            _pause()
        elif c == "10":
            coin = _inp("Coin: ").upper()
            try:
                price = float(_inp("New Price USD: "))
            except ValueError:
                print("Invalid price"); continue
            if _require(update_crypto_price, "update_crypto_price"):
                _show(update_crypto_price(admin_id, coin, price))
            _pause()
        elif c == "11":
            return
        elif c == "0":
            print("Bye!"); sys.exit(0)
        else:
            print("Invalid choice")

# ============================================================
# MAIN
# ============================================================
def main():
    print("\n======================================")
    print("  CEDARS - CRYPTO ONLY - WORLDWIDE")
    print("  Earn in £ -> Exchange to Crypto")
    print("  Withdraw in Crypto - NO FIAT")
    print(f"  Started: {datetime.now(timezone.utc).isoformat()}")
    print("  Coins:", ", ".join(list(CRYPTO_RATES.keys()) if CRYPTO_RATES else ["USDT","BTC","ETH","BNB","SOL","TRX","LTC","DOGE"]))
    print("======================================")
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. User Menu")
        print("2. Admin Menu")
        print("3. Quick Test - £1000 -> USDT")
        print("0. Exit")
        c = _inp("Choose: ")
        if c == "1":
            user_menu()
        elif c == "2":
            admin_menu()
        elif c == "3":
            if calculate_exchange:
                _show(calculate_exchange(1000, "USDT"))
                _show(calculate_exchange(1000, "BTC"))
                _show(calculate_crypto_withdrawal(1000, "USDT") if calculate_crypto_withdrawal else "N/A")
            else:
                print("Crypto worker not loaded")
            _pause()
        elif c == "0":
            print("Bye!"); break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
