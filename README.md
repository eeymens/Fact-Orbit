# Fact Orbit: bilim Shorts hattı

Kaynağı kontrol edilmiş kısa bilim videoları üretir. Her video konusuna özel **çizilmiş animasyon** kullanır, hazır görsel geçişi değildir.

```
topics.json → queue/*.json → kaynak kontrolü → Kokoro (ses) → Skia (animasyon) → FFmpeg → sen izle, onayla → YouTube → done/
```

**Paylaşım şu an kapalı.** Zamanlama yok, elle başlatılsa bile iki kilit açılmadan hiçbir şey yüklenmez.

## Komutlar
| Komut | Ne yapar |
|---|---|
| `python -m src.main check` | Kuyruktaki her bölümü kurallara göre denetler |
| `python -m src.main verify all` | Kaynak sayfaları açar, alıntının gerçekten orada olduğuna bakar |
| `python -m src.main render 001` | Videoyu üretir, `work/` içine koyar, yüklemez |
| `python -m src.main draft` | Konu listesinden yapay zekâ taslağı yazar, `drafts/` içine koyar |
| `python -m src.main post` | Sıradaki **onaylı** bölümü yükler (kilitli) |

GitHub'da: **Actions → Preview** aynı videoları bulutta üretir, çalışmanın sayfasından indirirsin. Bu iş akışında YouTube anahtarı yoktur.

## Kurallar (kod zorluyor)
- Her bilginin güvenilir bir sitede (NASA, ESA, NOAA, müzeler, üniversiteler) kaynağı ve birebir alıntısı olacak. Kaynaklar açıklamaya da yazılır.
- Benzer konu reddedilir. Arka arkaya iki video aynı biçim, ses ve renkte olamaz.
- İlk cümle en fazla 16 kelime. Metin 45-110 kelime.
- Sahnedeki olaylar söylenen kelimeye bağlı. Metin değişip kelime kaybolursa üretim hata verir.

## Neden günde 2 video otomatik değil?
YouTube, 16 Temmuz 2026'da netleştirdiği [para kazanma kuralında](https://support.google.com/youtube/answer/1311392) şunları para kazanamaz sayıyor: görsel geçişleri, şablon hikâyeler ve seri üretim izlenimi veren yapay zekâ içeriği. Bu kanalın ilk tasarımı (3 yapay zekâ görseli + yakınlaştırma) tam olarak buydu. Şimdiki kurallar riski azaltır, sıfırlamaz: kararı kanala bakan kişi verir. Az ve özenli video, çok ve benzer videodan güvenli.

**Taslak metnine güvenme.** Ücretsiz model denemede sayıları doğru kopyaladı ama bir çay kaşığının ağırlığını bütün yıldıza yazdı. Alıntı kontrolü bunu yakalayamaz, metni okuyan biri yakalar.

Bir taslağı videoya çevirmek için ona **kendi konusunu anlatan en az bir sahne** çiz (`src/scenes/`). `generic.py` içindekiler yardımcı parçalardır.

## Lisanslar
| Parça | Kaynak | Ticari kullanım |
|---|---|---|
| Ses | Kokoro-82M | Apache 2.0 |
| Müzik ve efektler | `src/audio.py` sıfırdan sentezliyor | Bizim |
| Animasyon | `src/scenes/` | Bizim |
| Fotoğraf | NASA (`nasa_id`), kaydında başka sahip görünen reddedilir | Serbest, kaynak yazılır, NASA desteği ima edilmez |
| Yazı tipleri | `assets/fonts` | SIL OFL |
| İsteğe bağlı AI görsel | FLUX.1 schnell | Apache 2.0 |

## Kurulum: senin yapacakların
**Secrets** (Repo → Settings → Secrets and variables → Actions → Secrets)
- `CF_ACCOUNT_ID`, `CF_API_TOKEN`: zaten ekli. Sadece taslak yazıcı ve AI görsel için gerekli.
- `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`: **eksik**.

YouTube anahtarları:
1. [Google Cloud Console](https://console.cloud.google.com)'da **kanalın Google hesabıyla** bir proje aç, **YouTube Data API v3**'ü etkinleştir.
2. **OAuth consent screen**'i doldur ve **In production** yap. "Testing" kalırsa token 7 günde bir ölür.
3. **Credentials → Create → OAuth client ID → Desktop app**, JSON'u `scripts/client_secret.json` olarak kaydet (GitHub'a gitmez).
4. Bilgisayarında: `pip install google-auth-oauthlib` ve `python scripts/get_youtube_token.py`.
5. Kanalın hesabıyla giriş yap. Ekrana çıkan 3 değeri Secrets'a ekle, kimseye gönderme.

## Paylaşımı açmak
1. Videoyu izle. Beğendiysen `queue/` dosyasında `"approved": true` yap.
2. **Variables** sekmesine `UPLOAD_ENABLED` = `yes` ekle. `YT_PRIVACY` boşken video **private** yüklenir.
3. **Actions → Post Short**'u önce **Enable** et, sonra **Run workflow**. İlk video private gelsin, Studio'da kontrol et.
4. Her şey yolundaysa `YT_PRIVACY` = `public`. Otomatik saat istersen `post.yml` içine `schedule` eklenir; o zaman da sadece onaylı bölümler çıkar.

## Geliştirme
```
pip install -r requirements.txt pytest     # Linux'ta ayrıca: ffmpeg libegl1 libgl1
python -m pytest -q tests
```
Yeni bölüm: `queue/` içindeki bir dosyayı örnek al. Yeni sahne: `src/scenes/` içinde `@scene` ile bir fonksiyon, `s.at("kelime")` o kelimenin söylendiği anı verir.
