"""Reads only; never prints the key."""
import os, re, requests
key = os.getenv("IG_ACCESS_TOKEN", "").strip()
H = {"Authorization": f"Bearer {key}"}
def show(name, r): print("probe", name, r.status_code, re.sub(r'"access_token":\s*"[^"]+"', "...", r.text.replace(key, "***"))[:500]); return r
G = "https://graph.facebook.com/"
a = show("app", requests.get(G + "v27.0/app", params={"fields": "id"}, headers=H, timeout=30)).json().get("id")
show("info", requests.get(G + "oauth/access_token_info", params={"client_id": a, "access_token": key}, timeout=30))
show("me", requests.get(G + "v27.0/me", params={"fields": "id,name,client_business_id"}, headers=H, timeout=30))
