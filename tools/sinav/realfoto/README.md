# Gerçekçi fotoğraf planı (Gemini)
plan.json: 49 görsel, günde ~10 (gün 1-5). Fiyat (£) ve analog saat görselleri vektör kalır.
Yöntem: Gemini (yerleşik tarayıcı, kullanıcı girişli) → "Create an image: ..." istemi (plan.json `prompt`) → "Tam boyutlu resmi indir" → indirme bitmeden sayfa değiştirme, Downloads'ta dosyayı doğrula → `python3 apply.py <id> <dosya>` → `python3 tools/sinav/build.py --no-audio` → APP_VERSION artır, next'e it, ./beta-sync.sh. YAYIN yok ("yayınla" denmedikçe).
Titles: sx görsellerinde tools/sinav/src/titles.py anahtarı da <id>.jpg olmalı (apply.py src/*.py içinde değiştirir).

## Yeni format sınavlar (src/x_*.py): otomatik
1. Sınav yazılınca tarifler `gorsel_x.py`'ye eklenir, `python3 plan_x.py` eksikleri plan.json'a yazar (günde 10).
2. plan.json'daki `sayfa-NN` kayıtları iki sorunun 6 sade çizimidir (3 sütun, 2 satır), fotoğraf ya da karakalem değil. Aynı yöntem: istemi ver, indir, `python3 apply.py sayfa-NN <dosya>`; betik hücrelere böler. Ardından üretilen PNG'lere tek tek bak: `items` sırası ve tarifle uyuşmayan, kesilmiş ya da yazılı çizim varsa sayfayı yeniden üret.
3. `oto` kayıtlarda kaynak dosya değişmez, eski SVG silinir; `build.py --no-audio` yeni uzantıyı kendisi bulur.
4. Plan bitince (hepsi done:true) günlük görevi SİLME: yeni sınavlar eklendikçe plan yeniden dolar. Bekleyen yoksa sessizce bitir.
5. İndirme "Farklı kaydet" penceresinde takılırsa: resme tıklayıp büyüt, zoom ile PNG yakala (resmin dışına tıklama; geri oku sohbetten çıkarır), hücreleri elle kes.
6. Üretilen sahnede gerçek logo (ör. metro/durak amblemi) varsa sil.

## Dinleme çizimleri: Canva yolu (24 Aralık 2026)
Gemini limiti dolunca Canva bağlantısı kullanılır, tarz aynı çıkar: `generate-image` ile kare sayfada 3x3 çizim (satır = bir soru, istem örnekleri `duzen2_istem.json`), sonra "DAHeol8dIeM" tasarımında `update_fill` (kaydetmeden) 600 piksellik görüntüyü verir, `dilim3.py <dosya eki> 'a|b|c' 'd|e|f' 'g|h|i'` keser. Her sayfaya bakılır; zayıf çıkan çizim yeniden istenir. Eski sınavın yerine yazılan `src/x_<sv>_<n>.py`, çizimleri tamamlanınca build.py'de kendiliğinden devreye girer.

**Fotoğraflar tam boy (30 Aralık 2026):** Konuşma çiftinde ilk foto `generate-image`, ikincisi `imageReferences` ile aynı kişiyle üretilir. "DAHeol8dIeM" tasarımına geçici 1620x1080 sayfalar eklenip fotoğraflar konur, kaydedilir, `export-design` png `as_single_image` width 960 ile tek dosya alınır; adres sandbox'tan `curl` ile iniyor. Eşit parçaya bölünüp `img/pet/sp-<id>-1/2.jpg` olur, sonra geçici sayfalar silinir.
