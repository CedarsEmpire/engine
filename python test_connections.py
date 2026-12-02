import os, requests
from dotenv import load_dotenv
load_dotenv()

# Brevo test
r = requests.get("https://api.brevo.com/v3/account", headers={"api-key": os.getenv(" xsmtpsib-7863d35af4a332eb505242e76ed79f2dad1d580ab4401068f5f576dd6dde7a71-ghUNr0nfQr0XnyRK")})
print("BREVO status:", r.status_code, "- OK" if r.status_code==200 else "- KEY PROBLEM: " + r.text[:200])

# Supabase test
url = os.getenv(" https://ipyvewpjtpgfuqfwizlr.supabase.co")
key = os.getenv("sb_publishable_0rAiG41KwNmToFlG91RbyQ_K8bJSBdj")
r2 = requests.get(f"{url}/rest/v1/", headers={"apikey": key, "Authorization": f"Bearer {key}"})
print("SUPABASE status:", r2.status_code, "- OK" if r2.status_code in [200,404] else "- PROBLEM: " + r2.text[:200])
