"""Reads only; never prints the key."""
import os, re, requests
key = os.getenv("IG_ACCESS_TOKEN", "").strip()
F = "https://graph.facebook.com/v27.0/"
def get(path, **p):
    r = requests.get(F + path, params=p, headers={"Authorization": f"Bearer {key}"}, timeout=30)
    print("probe", path, r.status_code, re.sub(r'"access_token":"[^"]+"', "...", r.text.replace(key, "***"))[:600]); return r
r = get("me/assigned_instagram_accounts", fields="id,username")
r2 = requests.get(F + "debug_token", params={"input_token": key}, headers={"Authorization": f"Bearer {key}"}, timeout=30).json()
d = r2.get("data", {})
print("probe debug", {k: d.get(k) for k in ("type", "is_valid", "expires_at", "data_access_expires_at", "issued_at", "scopes", "granular_scopes")}, r2.get("error", {}).get("message"))
for a in r.json().get("data", []):
    get(a["id"], fields="id,username,name"); get(a["id"] + "/content_publishing_limit", fields="quota_usage,config"); get(a["id"] + "/media", fields="id", limit=1)
