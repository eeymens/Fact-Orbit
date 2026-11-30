# Fact Orbit — otomatik bilim Shorts kanalı

Her gün **2 bilim videosu** (15:00 ve 21:00 TR) otomatik olarak üretilip YouTube'a yükleniyor.

```
queue/*.json  →  Kokoro (ses)  →  Cloudflare FLUX (görsel)  →  FFmpeg (altyazı + Ken Burns)  →  YouTube  →  done/
```

Her çalışmada `queue/` içindeki **alfabetik olarak ilk** dosya işleniyor, yüklendikten sonra `done/` klasörüne taşınıyor.

## Haftalık tema düzeni
| Pzt | Sal | Çar | Per | Cum | Cmt | Paz |
|---|---|---|---|---|---|---|
| Uzay | Fizik | Biyoloji | Uzay | Fizik | Biyoloji | Kimya |

## Kurulum (bir kere yapılacak)

### 1. Cloudflare (görseller, ücretsiz)
1. https://dash.cloudflare.com adresinde hesap aç.
2. Sağ menüde **Account ID** yazıyor, kopyala. Bu `CF_ACCOUNT_ID`.
3. **My Profile → API Tokens → Create Token → "Workers AI" şablonu → Create**. Bu `CF_API_TOKEN`.

### 2. YouTube token'ı
1. Google Cloud Console → **Credentials** → Desktop OAuth client → **Download JSON**.
2. Dosyayı `scripts/client_secret.json` olarak kaydet (GitHub'a gitmez, `.gitignore` içinde).
3. Bilgisayarında çalıştır:
   ```
   pip install google-auth-oauthlib
   python scripts/get_youtube_token.py
   ```
4. Açılan tarayıcıda **kanalın Google hesabıyla** giriş yap, izin ver.
5. Ekrana 3 değer basılır: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.

> Consent screen **"In production"** modunda olmalı. "Testing" modunda token 7 günde bir geçersiz oluyor.

### 3. GitHub Secrets
Repo → **Settings → Secrets and variables → Actions**

**Secrets:** `CF_ACCOUNT_ID`, `CF_API_TOKEN`, `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`

**Variables (isteğe bağlı):**
- `YT_PRIVACY`: `private` (varsayılan) → audit onaylanınca `public`
- `VOICE`: Kokoro sesi, varsayılan `af_heart`. Erkek ses için `am_michael`.

### 4. Test (dry run)
**Actions → Post Short → Run workflow** (dry run işaretli). Video üretilir ama yüklenmez. Bittiğinde çalışmanın sayfasından **video** artifact'ını indirip izle.

Her şey yolundaysa dry run işaretini kaldırıp bir kere daha çalıştır. Video bu sefer private olarak yüklenir.

## Yeni video ekleme
`queue/` klasörüne şu formatta bir JSON koy (dosya adı sırayı belirler: `015-...`, `016-...`):
```json
{
  "id": "015-ornek",
  "number": 15,
  "theme": "space",
  "title": "Kısa ve merak uyandıran başlık",
  "script": "60 kelime civarı, ilk cümle hook. ~25 saniye.",
  "image_prompts": ["sahne 1", "sahne 2", "sahne 3"],
  "description": "Tek cümlelik açıklama.",
  "tags": ["ekstra", "etiketler"]
}
```
`theme`: `space` | `physics` | `biology` | `chemistry`

## Notlar
- Bütün videolar YouTube'a **AI içerik etiketiyle** (`containsSyntheticMedia`) yükleniyor.
- Görsel promptlarına karakter, marka ya da gerçek kişi adı yazma.
- Offline test (internet ve key olmadan): `FAKE=1 python -m src.main`
