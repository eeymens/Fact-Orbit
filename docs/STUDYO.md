# Stüdyo: minyatür setlerde bölüm çekmek

Yeni bölümler düz çizim yerine Blender'da kurulan küçük setlerde çekilir. Her şey kodla kurulur, dışarıdan alınan model ya da görüntü yoktur.

## Yeni bölüm için en kısa yol
1. Bölümün metni her zamanki gibi `queue/NNN-….json` içinde hazır olsun (kaynaklar, kapanış sorusu, fikirler).
2. `src/studio/films.json` dosyasına `"NNN": "filmadi"` ekle, `src/studio/filmadi.py` dosyasını en yakın örnekten başlat:
   - `plan(at, s)` çekimleri böler: `{"a": (başlangıç, bitiş, {ipucu: saniye})}` ve duyulacak sesler. `at("kelime", sahne, kaçıncı)` o kelimenin söylendiği anı verir.
   - `SETS` her harf için seti kuran fonksiyonu gösterir. Fonksiyon süreyi ve ipuçlarını alır.
3. Önce hazır parçalara bak: [STUDYO-LISTE.md](STUDYO-LISTE.md). Yeni bir eşya başka bölümde de işe yarayacaksa `props3d.py` içine koy.
4. Zaman dosyasını `tests/timings/NNN.json` olarak ekle (`python -m src.studio.finish plan .github/film.json` bunu `work/` içine yazar), testleri çalıştır.
5. `.github/film.json` içine bölümü yazıp `studio` dalına gönder. GitHub kareleri 20 makinede çeker, videoyu `film-out` dalına `NNN.mp4` olarak bırakır. Bir çalışmada en çok 256 parça olur, bu da yaklaşık 5 bölüm eder.
6. Tek çekimi yenilemek için: `{"episode": "NNN", "film": "…", "only": "ce"}` ve aynı satıra `"base": önceki çalışmanın numarası`. Yalnız altyazı ya da ses değişecekse `"only": ""` yeter, hiçbir şey çekilmez. Bir tabela altyazıyla çakışırsa filmin dosyasındaki `CAPTION` o çekimde yazının yüksekliğini değiştirir.

## Kare kuralları
- Kare 9:16. 40 mm mercekle, 9 birim uzaktan bakınca genişlik yaklaşık 4,5 birim: önemli şey x = -2 ile 2 arasında kalsın.
- Altyazı ekranın alt dörtte birinde. Oraya yazı koyma.
- Her çekimde kamera biraz hareket eder (`handheld` artı yavaş bir `move`), bir şey de olur. 7 saniyeden uzun çekimi böl.
- Işık: sıcak ana ışık solda, soğuk dolgu sağda. Parlak renkli ışık anlatılıyorsa dosyaya `VIEW` ve `GLOW` koy (örnek `fireworks.py`).
- Tabelalarda en çok iki üç kelime. Kapanışta `card(...)` ile üç fikir.
- Bilinen bir karakteri, logoyu ya da markayı modelleme.

## Yükleme
`films.json` içindeki bölümler yalnızca `film-out` dalındaki videoyla yüklenir. Film yoksa ya da süresi metne uymuyorsa çalışma durur, eski çizim kullanılmaz.
