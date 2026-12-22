# Fact Orbit: bilim Shorts hattı

Kaynağı kontrol edilmiş kısa bilim videoları üretir. Her video konusuna özel **çizilmiş animasyon** kullanır, hazır görsel geçişi değildir.

```
topics.json → queue/*.json → kaynak kontrolü → Kokoro (ses) → Skia (animasyon) → FFmpeg → sen izle, onayla → YouTube → done/
```

Her gün **21.00** ve **02.00**'de (Türkiye, kış saati; New York'ta 13.00 ve 18.00) sıradaki **onaylı** video çıkar. Kilitler açılana kadar zamanlama çalışsa bile hiçbir şey yüklenmez ve hata maili gelmez.

## Komutlar
| Komut | Ne yapar |
|---|---|
| `python -m src.main check` | Kuyruktaki her bölümü kurallara göre denetler |
| `python -m src.main verify all` | Kaynak sayfaları açar, alıntının gerçekten orada olduğuna bakar. Site o gün kapalıysa daha önce bulunduğu tarihe (`checked`) güvenir |
| `python -m src.main stamp 015` | Aynı kontrolü yapar, bulduğu alıntıya tarih damgası koyar |
| `python -m src.main render 001` | Videoyu üretir, `work/` içine koyar, yüklemez. Sonuna `tr` yazarsan yazıları da Türkçe bir sürüm çıkar |
| `python -m src.main dub 001` | Aynı videonun Türkçe ses izini `work/turkce/` içine koyar |
| `python -m src.main draft` | Konu listesinden yapay zekâ taslağı yazar, `drafts/` içine koyar |
| `python -m src.main ready` | Yüklenecek bir şey var mı, yoksa neden yok, onu söyler |
| `python -m src.main try-upload 001` | Bir bölümü **gizli** deneme olarak yükler, sadece YouTube anahtarı ister |
| `python -m src.main post` | **Onaylı** bölümleri yayın saatleriyle önceden yükler (kilitli) |

GitHub'da: **Actions → Preview** aynı videoları bulutta üretir, çalışmanın sayfasından indirirsin. Bu iş akışında YouTube anahtarı yoktur.

## Kurallar (kod zorluyor)
- Her bilginin güvenilir bir sitede (NASA, ESA, NOAA, müzeler, üniversiteler) kaynağı ve birebir alıntısı olacak. Kaynaklar açıklamaya da yazılır.
- Benzer konu reddedilir. Arka arkaya iki video aynı biçim, ses ve renkte olamaz.
- İlk cümle en fazla 16 kelime. Metin 45-110 kelime.
- Her video, sıradaki konuyu yorumlara yazdıran **kendine özel** bir soruyla biter (`src/scenes/ask.py`). Aynı soru iki kez kullanılamaz, soru açıklamaya da yazılır.
- Sahnedeki olaylar söylenen kelimeye bağlı. Metin değişip kelime kaybolursa üretim hata verir.

## Türkçe ses izi
Video tek: ana ses ve ekrandaki yazılar İngilizce. Türkçe kullanan izleyici aynı videoda Türkçe ses duyabilir. YouTube bunu sadece Studio'dan elle ekletiyor ve kanalda **Advanced features** açık olmalı (Studio → Settings → Channel → Feature eligibility). Kapalıyken videolar İngilizce çıkar, ses izini yayındaki videoya sonradan da ekleyebilirsin.

`python -m src.main dub all`, `work/turkce/` içine her video için iki dosya koyar. İkisinin adı da video başlığıyla başlar:
- `01 - Venus finishes ... - TURKCE.mp3`: videoyla aynı uzunlukta, müziği içinde.
- Aynı adlı `.txt`: Türkçe başlık ve açıklama.

**Eklemek (bilgisayarda):**
1. [YouTube Studio](https://studio.youtube.com) → **Languages** → videoyu seç → **Add language** → **Turkish**.
2. **Dub** yanındaki **Add** → aynı adlı `.mp3` → **Publish**.
3. İstersen başlık ve açıklamayı `.txt` dosyasından yapıştır.

Metin her bölümün `tr` kısmında durur (ses numarası 0-4 kadın, 5-9 erkek, sırayla).
- `{ters|backwards}`, "ters" sözünü İngilizce videodaki `backwards` anına yaklaştırır. `{DNA|=de ne a}` okunuşu verir.
- Kod, İngilizce metinde olmayan bir sayıyı reddeder, sahneye sığmayan cümleyi de söyler.
- Her cümleyi bir konuşma tanıma modeli dinler, anlaşılmayanı yeniden söyletir.
- Otomatik Türkçe altyazı yüklemek YouTube'da daha geniş bir izin ister, o yüzden yok.

## Günde 2 video nasıl çıkıyor?
1. **Haftada bir toplu hazırlık:** 14 bölümün metni yazılır, kaynakları kontrol edilir, her birine kendi sahneleri çizilir.
2. **Sen izlersin:** beğendiklerinin dosyasında `"approved": true` olur. Beğenmediğin kuyrukta bekler.
3. **Gerisi otomatik:** `Post Short` günde 2 kez çalışır, onaylı bölümleri üretip YouTube'a **önceden, gizli ve yayın saati verilmiş** yükler (çalışma başına en çok 7). Bütün hafta bir günde Studio'da olur, YouTube her birini kendi saatinde yayınlar. Kanal günlük yükleme sınırına gelirse kalanlar sonraki çalışmada yüklenir.
4. Onaylı bölüm biterse sessizce bekler.

### Para kazanma riski
YouTube, 16 Temmuz 2026'da netleştirdiği [kuralda](https://support.google.com/youtube/answer/1311392) görsel geçişlerini, şablon hikâyeleri ve seri üretim izlenimi veren yapay zekâ içeriğini para kazanamaz sayıyor. Günde 2 video bu izlenimi artırır. Buradaki önlemler: her videonun kendi sahnesi, farklı biçim, ses ve renk, açıklamada kaynaklar ve yayından önce senin izlemen. Risk azalır, sıfırlanmaz. Bir hafta 14 iyi video yetişmezse sayıyı düşür, kaliteyi düşürme.

### Taslak yazıcı
`draft` komutu ücretsiz bir modele taslak yazdırır. **Metnine güvenme:** denemede sayıları doğru kopyaladı ama bir çay kaşığının ağırlığını bütün yıldıza yazdı. Taslaklar kendiliğinden kuyruğa girmez.

## Lisanslar
| Parça | Kaynak | Ticari kullanım |
|---|---|---|
| İngilizce ses | Kokoro-82M | Apache 2.0 |
| Türkçe ses | Supertonic 3 | Kod MIT, model OpenRAIL-M: ticari kullanım serbest, sesin yapay olduğu belirtilmeli (açıklamada yazıyor) |
| Türkçe zamanlama | Omnilingual ASR | Apache 2.0 |
| Müzik ve efektler | `src/audio.py` sıfırdan sentezliyor | Bizim |
| Animasyon | `src/scenes/` | Bizim |
| Fotoğraf | NASA (`nasa_id`), kaydında başka sahip görünen reddedilir | Serbest, kaynak yazılır, NASA desteği ima edilmez |
| Yazı tipleri | `assets/fonts` | SIL OFL |
| İsteğe bağlı AI görsel | FLUX.1 schnell | Apache 2.0 |

## Kurulum: senin yapacakların
**Secrets** (Repo → Settings → Secrets and variables → Actions → Secrets)
- `CF_ACCOUNT_ID`, `CF_API_TOKEN`: zaten ekli. Sadece taslak yazıcı ve AI görsel için gerekli.
- `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`: **eksik**.

### YouTube'u bağlamak (yaklaşık 10 dakika, bir kere)
Tarayıcıda **sadece kanalın Google hesabı** açık olsun. En kolayı gizli pencere açıp o hesapla girmek.

1. **Anahtarı oluştur:** [Google'ın kişisel uygulama sayfasını](https://console.cloud.google.com/auth/overview/personal) aç. Uygulama türü olarak **Desktop app** seç, şartları okuyup kabul et, **Continue**'ya bas.
2. **Dosyayı indir:** Çıkan pencerede **Download JSON**'a bas. Pencereyi kapatınca bir daha indirilemiyor.
3. **YouTube'u aç:** [YouTube Data API v3](https://console.cloud.google.com/apis/library/youtube.googleapis.com) sayfasında üstte **aynı proje** (genelde `personal-mode-app`) seçiliyken **Enable**'a bas.
4. **Bağla:** Başlat menüsünden **PowerShell**'i aç, şu iki satırı yapıştır:
   ```
   irm https://raw.githubusercontent.com/eeymens/Fact-Orbit/main/scripts/get_youtube_token.py -OutFile yt.py
   python yt.py
   ```
   Betik JSON'u İndirilenler'de bulur, eksik paketi kurar ve tarayıcıyı açar. Yine kanalın hesabını seç, izin ver.
5. **Anahtarlar GitHub'a gitsin:**
   - Bilgisayarında GitHub CLI (`gh`) girişliyse betik 3 değeri kendisi yazar, ekranda göstermez. JSON'u silmeyi ve gizli deneme yüklemesini de sorar.
   - Değilse 3 değeri ekrana yazar. [Secrets sayfasına](https://github.com/eeymens/Fact-Orbit/settings/secrets/actions) **New repository secret** ile tek tek ekle, sonra JSON'u sil. Bu değerleri kimseye, Claude'a da gönderme.

### Denemek
[Try YouTube upload](https://github.com/eeymens/Fact-Orbit/actions/workflows/try-upload.yml) → **Run workflow**. Seçtiğin bölümü **gizli** ve başlığında `TEST:` ile yükler. Yayın saati vermez, günlük akışı açmaz, bölümü kuyruktan almaz. Birkaç dakika sonra Studio'da görürsün, bakıp silersin.

Takılırsan:
- **`client_user_mismatch`:** Farklı hesapla girmişsin. Anahtarı oluşturan hesapla gir.
- **`python` bulunamadı:** [python.org](https://www.python.org/downloads/)'dan kur, kurarken **Add python.exe to PATH** kutusunu işaretle.
- **`API has not been used` ya da `accessNotConfigured`:** 3. adım başka projede yapılmış.
- **"Google hasn't verified this app":** Kişisel sayfa yerine eski usul (External) proje açmışsın. Kendi uygulaman olduğu için **Advanced → Go to ...** ile geçebilirsin, ama o projede **Audience → Publish app** yapılmazsa izin 7 günde bir düşer. Kişisel sayfadan yeniden başlamak daha kolay.
- **Kişisel sayfa kanal hesabında açılmıyorsa** ya da kanal bir marka hesabıysa: External yolunu kullan.

## Paylaşımı açmak
1. Videoları izle, hangilerinin çıkacağını söyle ya da `queue/` dosyasında `"approved": true` yap.
2. [Variables sayfasına](https://github.com/eeymens/Fact-Orbit/settings/variables/actions) `UPLOAD_ENABLED` = `yes` ekle.
3. **Actions → Post Short → Enable workflow**, sonra **Run workflow**. `YT_PRIVACY` boş olduğu için ilk video **gizli** gelir, Studio'da kontrol et.
4. Doğru görünüyorsa `YT_PRIVACY` = `public` ekle. Bundan sonra günde 2 video kendi saatinde çıkar.

**Kapak:** Her videoya ilk sahnesinden kapak eklenir. Bunun için kanalın [telefonla doğrulanmış](https://www.youtube.com/verify) olması gerekir. Değilse video yine çıkar, kapağı YouTube seçer.

**Hata olursa:** Çalışma kırmızı olur, sana mail gelir ve kayıtta ne yapacağın yazar. Bölüm kuyrukta kalır, bir sonraki çalışmada yeniden denenir.

**Durdurmak:** `UPLOAD_ENABLED`'ı sil. Yüklenmiş ama saati gelmemiş videoyu Studio'dan kaldırırsın.

## Geliştirme
```
pip install -r requirements.txt pytest     # Linux'ta ayrıca: ffmpeg libegl1 libgl1
python -m pytest -q tests
```
Yeni bölüm: `queue/` içindeki bir dosyayı örnek al. Yeni sahne: `src/scenes/` içinde `@scene` ile bir fonksiyon, `s.at("kelime")` o kelimenin söylendiği anı verir.
