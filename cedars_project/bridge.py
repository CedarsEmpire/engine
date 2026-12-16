# bridge.py - CEDARS EMPIRE - MT5 LIVE Bridge
# Run on your MT5 PC: python bridge.py
# Keep MT5 + this file open. Your index.html will then read LIVE Equity / Trades / Price.
# NEVER share this file - it has your broker login.

import MetaTrader5 as mt5
from flask import Flask, request, jsonify
from flask_cors import CORS

# ============ 1. PUT YOUR REAL MT5 DETAILS HERE ============
MT5_LOGIN = 12345678          # <-- Your MT5 login number
MT5_PASSWORD = "YOUR_PASSWORD"  # <-- Your MT5 password
MT5_SERVER = "YourBroker-Server"  # <-- Your broker server, e.g. Exness-MT5Real, FTMO-Server
# ============================================================

app = Flask(__name__)
CORS(app)  # Allow your index.html to talk to this bridge

# Connect to MT5 when bridge starts
if not mt5.initialize(login=MT5_LOGIN, password=MT5_PASSWORD, server=MT5_SERVER):
    print("❌ MT5 initialize failed:", mt5.last_error())
else:
    print("✅ MT5 Connected")
    acc = mt5.account_info()
    if acc:
        print(f"Login: {acc.login} | Broker: {acc.server} | Balance: {acc.balance} | Equity: {acc.equity}")

@app.route("/")
def home():
    return jsonify({"status": "CEDARS MT5 Bridge LIVE", "mt5_connected": True})

@app.route("/status")
def status():
    acc = mt5.account_info()
    if acc is None:
        return jsonify({"error": "MT5 not connected", "detail": str(mt5.last_error())}), 500
    pos = mt5.positions_get()
    return jsonify({
        "login": acc.login,
        "server": acc.server,
        "balance": acc.balance,
        "equity": acc.equity,
        "margin": acc.margin,
        "free_margin": acc.margin_free,
        "currency": acc.currency,
        "open_trades": len(pos) if pos else 0,
        "trades": [
            {
                "ticket": p.ticket,
                "symbol": p.symbol,
                "type": "BUY" if p.type == 0 else "SELL",
                "volume": p.volume,
                "price_open": p.price_open,
                "price_current": p.price_current,
                "profit": p.profit,
                "sl": p.sl,
                "tp": p.tp
            } for p in pos
        ] if pos else []
    })

@app.route("/price/<symbol>")
def price(symbol):
    symbol = symbol.upper()
    # Make sure symbol is visible in Market Watch
    if not mt5.symbol_select(symbol, True):
        return jsonify({"error": f"Symbol {symbol} not found"}), 404
    t = mt5.symbol_info_tick(symbol)
    if t is None:
        return jsonify({"error": "No tick"}), 500
    return jsonify({
        "symbol": symbol,
        "bid": t.bid,
        "ask": t.ask,
        "last": t.last,
        "time": str(t.time)
    })

@app.route("/history")
def history():
    # Last 20 closed deals
    from datetime import datetime, timedelta
    now = datetime.now()
    deals = mt5.history_deals_get(now - timedelta(days=30), now)
    if not deals:
        return jsonify([])
    out = []
    for d in list(deals)[-20:]:
        out.append({
            "ticket": d.ticket,
            "symbol": d.symbol,
            "type": "BUY" if d.type == 0 else "SELL",
            "volume": d.volume,
            "price": d.price,
            "profit": d.profit,
            "time": str(datetime.fromtimestamp(d.time))
        })
    return jsonify(out)

@app.route("/order", methods=["POST"])
def order():
    d = request.json or {}
    symbol = (d.get("symbol") or "GBPUSD").upper()
    side = (d.get("side") or "BUY").upper()
    volume = float(d.get("volume") or 0.01)
    sl = float(d.get("sl") or 0)
    tp = float(d.get("tp") or 0)

    if not mt5.symbol_select(symbol, True):
        return jsonify({"error": f"Symbol {symbol} not found"}), 404

    tick = mt5.symbol_info_tick(symbol)
    price = tick.ask if side == "BUY" else tick.bid
    order_type = mt5.ORDER_TYPE_BUY if side == "BUY" else mt5.ORDER_TYPE_SELL

    req = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": volume,
        "type": order_type,
        "price": price,
        "sl": sl,
        "tp": tp,
        "deviation": 20,
        "magic": 234000,
        "comment": "CEDARS EMPIRE",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(req)
    if result is None:
        return jsonify({"error": "order_send returned None", "last_error": str(mt5.last_error())}), 500

    return jsonify({
        "retcode": result.retcode,
        "comment": result.comment,
        "order": result.order,
        "deal": result.deal,
        "volume": result.volume,
        "price": result.price
    })

@app.route("/close/<int>ticket>", methods=["POST"])
def close(ticket):
    pos_list = mt5.positions_get(ticket=ticket)
    if not pos_list:
        return jsonify({"error": "Position not found"}), 404
    p = pos_list[0]
    tick = mt5.symbol_info_tick(p.symbol)
    price = tick.bid if p.type == 0 else tick.ask
    req = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": p.symbol,
        "volume": p.volume,
        "type": mt5.ORDER_TYPE_SELL if p.type == 0 else mt5.ORDER_TYPE_BUY,
        "position": ticket,
        "price": price,
        "deviation": 20,
        "magic": 234000,
        "comment": "CEDARS CLOSE",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }
    r = mt5.order_send(req)
    return jsonify({"retcode": r.retcode, "comment": r.comment, "deal": r.deal})

if __name__ == "__main__":
    print("\n==========================================")
    print("CEDARS EMPIRE - MT5 BRIDGE LIVE")
    print("Open: http://127.0.0.1:5000/status")
    print("Keep this window OPEN while you trade")
    print("==========================================\n")
    app.run(host="0.0.0.0", port=5000, debug=False)
