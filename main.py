import os
from flask import Flask, request, jsonify, redirect, send_from_directory, session
from supabase import create_client, Client
from functools import wraps

# CONFIG
SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "")
SECRET_KEY = os.environ.get("SECRET_KEY", "cedars-empire-secret-change-this")

app = Flask(__name__, static_folder=".", static_url_path="")
app.secret_key = SECRET_KEY

supabase: Client = None
if SUPABASE_URL and SUPABASE_KEY:
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# HELPERS
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            return redirect("/login.html")
        return f(*args, **kwargs)
    return decorated

def get_user_profile(user_id):
    if not supabase:
        return None
    try:
        res = supabase.table("profiles").select("*").eq("id", user_id).single().execute()
        return res.data
    except Exception:
        return None

# STATIC PAGES
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/index.html")
def home_html():
    return send_from_directory(".", "index.html")

@app.route("/register")
@app.route("/register.html")
def register_page():
    return send_from_directory(".", "register.html")

@app.route("/login")
@app.route("/login.html")
def login_page():
    return send_from_directory(".", "login.html")

@app.route("/admin")
@app.route("/admin.html")
def admin_page():
    return send_from_directory(".", "admin.html")

@app.route("/kyc")
@app.route("/kyc.html")
def kyc_page():
    return send_from_directory(".", "kyc.html")

@app.route("/live-support")
@app.route("/live-support.html")
def support_page():
    return send_from_directory(".", "live-support.html")

@app.route("/<path:path>")
def static_files(path):
    if path.startswith("api/"):
        return jsonify({"error": "not found"}), 404
    if os.path.exists(path):
        return send_from_directory(".", path)
    return jsonify({"error": "404 - file not found: " + path}), 404

# AUTH API
@app.route("/api/register", methods=["POST"])
def api_register():
    if not supabase:
        return jsonify({"success": False, "error": "Supabase not configured"}), 500
    data = request.get_json(silent=True) or request.form.to_dict()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    username = (data.get("username") or data.get("full_name") or "").strip()
    phone = data.get("phone") or ""
    referral = data.get("referral_code") or data.get("referral") or ""

    if not email or not password:
        return jsonify({"success": False, "error": "Email and password required"}), 400
    if len(password) < 6:
        return jsonify({"success": False, "error": "Password must be at least 6 characters"}), 400

    try:
        auth_res = supabase.auth.sign_up({"email": email, "password": password})
        user_id = auth_res.user.id if auth_res.user else None

        if not user_id:
            return jsonify({"success": False, "error": "Check your email to confirm account"})

        supabase.table("profiles").insert({
            "id": user_id,
            "email": email,
            "username": username,
            "phone": phone,
            "referral_code": referral,
            "balance": 0,
            "total_deposited": 0,
            "lights_planted": 0,
            "rank": "RECRUIT",
            "kyc_status": "pending",
        }).execute()

        session["user_id"] = user_id
        session["email"] = email
        return jsonify({"success": True, "message": "Account created! Welcome Soldier.", "user_id": user_id})
    except Exception as e:
        msg = str(e)
        if "already registered" in msg.lower() or "already exists" in msg.lower():
            return jsonify({"success": False, "error": "This email is already registered. Please login."}), 400
        return jsonify({"success": False, "error": msg}), 400

@app.route("/api/login", methods=["POST"])
def api_login():
    if not supabase:
        return jsonify({"success": False, "error": "Supabase not configured"}), 500
    data = request.get_json(silent=True) or request.form.to_dict()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not email or not password:
        return jsonify({"success": False, "error": "Email and password required"}), 400

    try:
        auth_res = supabase.auth.sign_in_with_password({"email": email, "password": password})
        user_id = auth_res.user.id if auth_res.user else None
        session["user_id"] = user_id
        session["email"] = email
        profile = get_user_profile(user_id)
        return jsonify({"success": True, "message": "Welcome back Commander", "user": profile})
    except Exception as e:
        return jsonify({"success": False, "error": "Wrong email or password. Or check your email to confirm account first."}), 401

@app.route("/api/logout", methods=["POST", "GET"])
def api_logout():
    session.clear()
    if supabase:
        try:
            supabase.auth.sign_out()
        except Exception:
            pass
    return jsonify({"success": True})

@app.route("/api/me", methods=["GET"])
def api_me():
    if "user_id" not in session:
        return jsonify({"logged_in": False})
    profile = get_user_profile(session["user_id"])
    return jsonify({"logged_in": True, "email": session.get("email"), "profile": profile})

# OTHER API
@app.route("/api/deposit", methods=["POST"])
@login_required
def api_deposit():
    data = request.get_json(silent=True) or request.form.to_dict()
    try:
        amount = float(data.get("amount", 0))
    except:
        return jsonify({"success": False, "error": "Invalid amount"}), 400
    if amount <= 0:
        return jsonify({"success": False, "error": "Amount must be > 0"}), 400

    if not supabase:
        return jsonify({"success": False, "error": "Supabase not configured"}), 500
    try:
        supabase.table("transactions").insert({
            "user_id": session["user_id"],
            "type": "deposit",
            "amount": amount,
            "status": "pending"
        }).execute()
        return jsonify({"success": True, "message": f"Deposit of {amount} received, pending approval"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

@app.route("/api/balance", methods=["GET"])
@login_required
def api_balance():
    profile = get_user_profile(session["user_id"])
    if not profile:
        return jsonify({"success": False, "error": "Profile not found"}), 404
    return jsonify({"success": True, "balance": profile.get("balance", 0), "profile": profile})

@app.route("/api/dashboard", methods=["GET"])
@login_required
def api_dashboard():
    profile = get_user_profile(session["user_id"])
    return jsonify({"success": True, "profile": profile})

@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "supabase_connected": bool(supabase)})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)


2. requirements.txt

Flask==3.0.3
supabase==2.5.4


3. vercel.json

{
  "version": 2,
  "builds": [{ "src": "app.py", "use": "@vercel/python" }],
  "routes": [{ "src": "/(.*)", "dest": "app.py" }]
}


SQL for Supabase

create table if not exists public.profiles (
  id uuid primary key,
  email text,
  username text,
  phone text,
  referral_code text,
  balance numeric default 0,
  total_deposited numeric default 0,
  lights_planted int default 0,
  rank text default 'RECRUIT',
  kyc_status text default 'pending',
  created_at timestamp default now()
);
alter table public.profiles disable row level security;

create table if not exists public.transactions (
  id uuid primary key default gen_random_uuid(),
  user_id uuid,
  type text,
  amount numeric,
  status text default 'pending',
  created_at timestamp default now()
);
alter table public.transactions disable row level security;
