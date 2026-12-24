"""YouTube'u Desk Lamp Sun kanalına bağlar. Bir kere, kendi bilgisayarında çalıştır:

    python get_youtube_token.py

- Google'dan indirdiğin JSON'u kendi bulur (bu klasör, sonra İndirilenler).
  Bulamazsa yolunu ver: python get_youtube_token.py "C:/Users/.../client_secret_....json"
- Eksik paketi kendisi kurar.
- GitHub CLI (gh) kurulu ve girişliyse 3 değeri doğrudan reponun Secrets'ına yazar, ekrana basmaz.
  Değilse değerleri ekrana yazar, sen yapıştırırsın. Bu değerler şifre gibidir, kimseye gönderme.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = "eeymens/Fact-Orbit"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
SECRETS_PAGE = f"https://github.com/{REPO}/settings/secrets/actions"


def find(argv):
    if len(argv) > 1:
        return Path(argv[1].strip('"'))
    here, home = Path(__file__).resolve().parent, Path.home()
    folders = (here, here.parent, home / "Downloads", home / "İndirilenler", home / "OneDrive" / "Downloads", home / "Desktop",
               home / "OneDrive" / "Desktop", Path.cwd())
    found = [p for d in folders if d.is_dir() for p in d.glob("client_secret*.json")]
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


def google_flow():
    """Google's own sign-in library, installed on first use."""
    try:
        from google_auth_oauthlib.flow import InstalledAppFlow
    except ImportError:
        print("Google'ın giriş paketi (google-auth-oauthlib) eksik, kuruyorum...")
        if subprocess.run([sys.executable, "-m", "pip", "install", "-q", "google-auth-oauthlib"]).returncode:
            sys.exit(f"HATA: Kurulamadı. Şunu elle çalıştır:\n  \"{sys.executable}\" -m pip install google-auth-oauthlib")
        import importlib
        import site
        importlib.invalidate_caches()
        if site.getusersitepackages() not in sys.path:   # pip falls back to this folder without admin rights
            sys.path.append(site.getusersitepackages())
        from google_auth_oauthlib.flow import InstalledAppFlow
    return InstalledAppFlow


def github_cli():
    """Path of gh when it is installed, signed in and may change this repository's secrets. Otherwise None."""
    usual = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "GitHub CLI" / "gh.exe"
    gh = shutil.which("gh") or (str(usual) if usual.is_file() else None)
    if not gh:
        return None
    ok = subprocess.run([gh, "secret", "list", "--repo", REPO], capture_output=True).returncode == 0
    return gh if ok else None


def save_to_github(gh, values):
    """Sends each value through standard input, so it shows neither on the screen nor in the process list."""
    for name, value in values.items():
        r = subprocess.run([gh, "secret", "set", name, "--repo", REPO], input=value.encode(), capture_output=True)
        if r.returncode:
            print(f"GitHub {name} değerini kabul etmedi: {r.stderr.decode(errors='replace').strip()[:200]}")
            return False
    return True


def yes(question):
    try:
        return input(f"{question} (e/h): ").strip().lower() in ("e", "evet", "y", "yes")
    except EOFError:
        return False


def main():
    for s in (sys.stdout, sys.stderr):                  # old Windows consoles choke on Turkish letters
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    path = find(sys.argv)
    wrong = check(path)
    if wrong:
        sys.exit("HATA: " + wrong)
    flow = google_flow()
    print(f"Anahtar dosyası: {path}")
    print("Tarayıcı açılıyor. KANALIN Google hesabını seç ve izin ver.\n")
    try:
        creds = flow.from_client_secrets_file(str(path), SCOPES).run_local_server(
            port=0, access_type="offline", prompt="consent",
            success_message="Tamam, bu sekmeyi kapatip terminale don.")
    except Exception as e:                              # shown to a person, so say what to do
        text = str(e)
        if "mismatch" in text:
            text += "\nBaşka bir hesapla girdin. Anahtarı hangi hesapla oluşturduysan onunla gir."
        sys.exit(f"HATA: İzin alınamadı: {text}")
    if not creds.refresh_token:
        sys.exit("HATA: Google kalıcı anahtar vermedi. myaccount.google.com/permissions sayfasından uygulamayı kaldırıp tekrar dene.")
    values = {"YT_CLIENT_ID": creds.client_id, "YT_CLIENT_SECRET": creds.client_secret, "YT_REFRESH_TOKEN": creds.refresh_token}

    gh = github_cli()
    if gh and save_to_github(gh, values):
        print("Bitti: 3 değer GitHub'a yazıldı, YouTube bağlandı.")
        if yes(f"{path.name} artık gerekmiyor, sileyim mi?"):
            path.unlink()
        if yes("Bir deneme videosunu kanala GİZLİ yükleyeyim mi?"):
            r = subprocess.run([gh, "workflow", "run", "try-upload.yml", "--repo", REPO], capture_output=True)
            print("Başladı, birkaç dakikaya Studio'da: https://studio.youtube.com" if r.returncode == 0 else
                  f"Başlatılamadı, buradan elle başlat: https://github.com/{REPO}/actions/workflows/try-upload.yml")
        return
    print(f"Şu sayfayı aç, 'New repository secret' ile üçünü tek tek ekle:\n{SECRETS_PAGE}\n")
    for name, value in values.items():
        print(f"Name:   {name}\nSecret: {value}\n")
    print(f"Ekledikten sonra {path.name} dosyasını sil ve bu pencereyi kapat.")


if __name__ == "__main__":
    main()
