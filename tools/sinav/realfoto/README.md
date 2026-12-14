# Gerçekçi fotoğraf planı (Gemini)
plan.json: 49 görsel, günde ~10 (gün 1-5). Fiyat (£) ve analog saat görselleri vektör kalır.
Yöntem: Gemini (yerleşik tarayıcı, kullanıcı girişli) → "Create an image: ..." istemi (plan.json `prompt`) → "Tam boyutlu resmi indir" → indirme bitmeden sayfa değiştirme, Downloads'ta dosyayı doğrula → `python3 apply.py <id> <dosya>` → `python3 tools/sinav/build.py --no-audio` → APP_VERSION artır, next'e it, ./beta-sync.sh. YAYIN yok ("yayınla" denmedikçe).
Titles: sx görsellerinde tools/sinav/src/titles.py anahtarı da <id>.jpg olmalı (apply.py src/*.py içinde değiştirir).
