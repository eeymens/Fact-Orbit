"""Says what kind of Instagram key is saved, without showing it. Reads only."""
import os
import re

import requests

raw = os.getenv("IG_ACCESS_TOKEN", "")
key = raw.strip()
print(f"length {len(raw)}, after trimming {len(key)}, starts with {key[:2]!r}, only letters and digits: {bool(re.fullmatch(r'[A-Za-z0-9]+', key))}, "
      f"spaces or line breaks inside: {bool(re.search(r'[ \n\r\t]', key))}, quotes: {any(q in key for q in chr(34) + chr(39))}, looks like a link or name=value: {'=' in key or '/' in key}")
for host in ("graph.instagram.com", "graph.facebook.com"):
    for path, fields in (("me", "user_id,username,account_type"), ("me", "id,name"), ("me/permissions", None), ("me/accounts", "id,instagram_business_account{id,username}")):
        r = requests.get(f"https://{host}/v27.0/{path}", params={"fields": fields} if fields else {}, headers={"Authorization": f"Bearer {key}"}, timeout=30)
        text = r.text.replace(key, "***") if key else r.text
        print(host, path, fields, r.status_code, re.sub(r'"access_token":"[^"]+"', "...", text)[:400])
