"""YouTube anahtarını alır. Bir kere, kendi bilgisayarında çalıştır:

    pip install google-auth-oauthlib
    python scripts/get_youtube_token.py

Google'dan indirdiğin JSON'u bulmaya çalışır (bu klasör, sonra İndirilenler).
Bulamazsa yolunu ver: python scripts/get_youtube_token.py "C:/Users/.../client_secret_....json"
Ekrana çıkan 3 değer şifre gibidir: sadece GitHub Secrets'a yapıştır, kimseye gönderme.
"""
import json
import sys
from pathlib import Path

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
SECRETS_PAGE = "https://github.com/eeymens/Fact-Orbit/settings/secrets/actions"


def find(argv):
    if len(argv) > 1:
        return Path(argv[1].strip('"'))
    here = Path(__file__).resolve().parent
    found = [p for d in (here, here.parent, Path.home() / "Downloads", Path.home() / "İndirilenler", Path.cwd())
             if d.is_dir() for p in d.glob("client_secret*.json")]
    return max(found, key=lambda p: p.stat().st_mtime) if found else None


def check(path):
    """Returns a readable complaint, or None when the file is right."""
    if path is None or not path.is_file():
        return "client_secret ile başlayan JSON dosyası bulunamadı. Google'dan indir ya da yolunu komuta ekle."
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError:
        return f"{path.name} okunamadı, dosyayı yeniden indir."
    if "web" in data:
        return "Bu 'Web application' anahtarı. Google'da türü 'Desktop app' olan yeni bir anahtar oluştur."
    if "installed" not in data:
        return f"{path.name} bir OAuth anahtarı değil."
    return None


def main():
    path = find(sys.argv)
    wrong = check(path)
    if wrong:
        sys.exit("HATA: " + wrong)
    try:
        from google_auth_oauthlib.flow import InstalledAppFlow
    except ImportError:
        sys.exit("HATA: Önce şunu çalıştır: pip install google-auth-oauthlib")
    print(f"Anahtar dosyası: {path}")
    print("Tarayıcı açılıyor. KANALIN Google hesabını seç ve izin ver.\n")
    try:
        creds = InstalledAppFlow.from_client_secrets_file(str(path), SCOPES).run_local_server(
            port=0, access_type="offline", prompt="consent",
            success_message="Tamam, bu sekmeyi kapatip terminale don.")
    except Exception as e:                              # shown to a person, so say what to do
        text = str(e)
        if "mismatch" in text:
            text += "\nBaşka bir hesapla girdin. Anahtarı hangi hesapla oluşturduysan onunla gir."
        sys.exit(f"HATA: İzin alınamadı: {text}")
    if not creds.refresh_token:
        sys.exit("HATA: Google kalıcı anahtar vermedi. myaccount.google.com/permissions sayfasından uygulamayı kaldırıp tekrar dene.")
    print(f"Bitti. Şu sayfayı aç, 'New repository secret' ile üçünü tek tek ekle:\n{SECRETS_PAGE}\n")
    for name, value in (("YT_CLIENT_ID", creds.client_id), ("YT_CLIENT_SECRET", creds.client_secret),
                        ("YT_REFRESH_TOKEN", creds.refresh_token)):
        print(f"Name:   {name}\nSecret: {value}\n")
    print(f"Ekledikten sonra {path.name} dosyasını sil.")


if __name__ == "__main__":
    main()
