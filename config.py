# config.py
# CEDARS - SAFE VERSION - NO SECRETS IN THIS FILE
# Secrets live ONLY in .env (local) or Render/Railway -> Environment Variables
# NEVER paste a real key here. GitHub will block you.

import os

# --- SUPABASE ---
# Get from: Supabase Dashboard -> Settings -> API
# Local: put in .env file. Production: put in Render/Railway Env Vars
SUPABASE_URL = os.getenv("https://ipyvewpjtpgfuqfwizlr.supabase.co", "")
SUPABASE_KEY = os.getenv("sb_publishable_0rAiG41KwNmToFlG91RbyQ_K8bJSBdj", "")  # anon / publishable key ONLY
SUPABASE_SERVICE_KEY = os.getenv("npx skills add supabase/server", "")  # service_role - SERVER ONLY

# --- COINGECKO - FREE, No Key ---
COINGECKO_BASE = "https://api.coingecko.com/api/v3"

# --- BREVO ---
BREVO_API_KEY = os.getenv("BREVO_API_KEY", "")
BREVO_SENDER_EMAIL = os.getenv("BREVO_SENDER_EMAIL", "noreply@cedars.com")
BREVO_SENDER_NAME = "CEDARS"

# --- ALPHA VANTAGE ---
ALPHA_VANTAGE_KEY = os.getenv("ALPHA_VANTAGE_KEY", "")

# --- CEDARS SETTINGS ---
GBP_TO_USD = 1.509
DEFAULT_COINS = ["USDT", "BTC", "ETH", "BNB", "SOL", "TRX", "LTC", "DOGE"]

def check_config():
    missing = []
    if not SUPABASE_URL: missing.append("SUPABASE_URL")
    if not SUPABASE_KEY: missing.append("SUPABASE_KEY")
    if not BREVO_API_KEY: missing.append("BREVO_API_KEY (emails will print to console in dev)")
    return {"ok": len(missing) == 0, "missing": missing}
