"""Run ONCE on your own computer to get the YouTube refresh token.

1. Google Cloud Console > Credentials > your Desktop OAuth client > Download JSON
2. Save it next to this file as client_secret.json  (never commit it!)
3. pip install google-auth-oauthlib
4. python scripts/get_youtube_token.py
5. A browser opens: sign in with the CHANNEL's Google account, allow access.
6. Copy the three printed values into GitHub Secrets.
"""
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
secret = Path(__file__).with_name("client_secret.json")

flow = InstalledAppFlow.from_client_secrets_file(str(secret), SCOPES)
creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")

print("\n=== Put these into GitHub > Settings > Secrets and variables > Actions ===")
print(f"YT_CLIENT_ID      = {creds.client_id}")
print(f"YT_CLIENT_SECRET  = {creds.client_secret}")
print(f"YT_REFRESH_TOKEN  = {creds.refresh_token}")
