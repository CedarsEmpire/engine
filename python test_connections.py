import os, requests
from dotenv import load_dotenv
load_dotenv()

r = requests.get("https://api.brevo.com/v3/account", headers={"api-key": os.getenv("BREVO_API_KEY")})
print("BREVO status:", r.status_code)

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
r2 = requests.get(f"{url}/rest/v1/", headers={"apikey": key, "Authorization": f"Bearer {key}"})
print("SUPABASE status:", r2.status_code)
