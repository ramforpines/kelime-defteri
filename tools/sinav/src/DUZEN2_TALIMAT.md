# Sınavı yeni düzene (duzen:2) çevirme talimatı
Örnek, kullanıcının gördüğü ve "olmuş, böyle iyi" dediği sınavdır: **`src/x_b2_2.py`**. Önce onu BAŞTAN SONA oku, sonra eski sınavını oku, sonra yaz. Amacın onunla yan yana konduğunda aynı elden çıkmış görünmesi. Kendi yorumunu, yeni bölüm türünü ya da farklı biçimi EKLEME.
Genel kurallar `src/FX_KILAVUZ.md`'de; "YENİ DÜZEN" bölümü eskilerin önüne geçer.

## Ne değişir, ne kalır
- KALIR (dokunma): `L2`, `R2`, `R3`, `S`, id, seviye, başlık, ana tema.
- YENİDEN YAZILIR: `L1`, `L3`, `L4` (yalnızca şıklar), `L5`, `R1`, `R4`, `R5`. Konu başlıkları (L3 kişisi/mesleği, L4 konuşması, L5 durumu, R4 iki kümenin türü, R5 konusu) aynı kalır, çünkü kullanıcı o konuları onayladı.
- `X`'e `'duzen':2` ekle.

## Hedef uzunluklar (kelime) · fx_check otomatik ölçer
| | L1 | L3 kayıt | L3 soru / şık | L5 kişi / şık | R4 kişi / metin | R5 yarı / cümle |
|---|---|---|---|---|---|---|
| A2 | 35-50 | 240-320 | 7-16 / 4-11 | 40-55 / 5-11 | 28-42 / 52-75 | 130-175 / 6-14 |
| B2 | 58-80 | 500-600 | 9-24 / 8-16 | 70-92 / 8-16 | 54-72 / 92-125 | 280-330 / 9-23 |
| C1 | 65-88 | 560-700 | 9-26 / 9-18 | 82-105 / 9-18 | 62-82 / 110-145 | 320-385 / 10-26 |

## Bölüm bölüm: kullanıcı ne istedi, örnekte nasıl yapıldı
**L1 · 8 soru, sade çizim.** Kayıt üç şıktan da söz eder, ikisi bir NEDENLE elenir, doğrusu sonda ya da bir bağlaçla gelir. Örnek (x_b2_2 L1 a): kafe eskiden kütüphanenin yanındaydı → istasyonun karşısı önerildi ama kira pahalı → "although it's a bit less central, they've ended up just behind the supermarket". Kötü örnek: "It isn't a map. It isn't a telescope. It's a compass."
 - Tam 1 soru (en çok 2) kuşbakışı plan/harita: aynı plan, üç resimde yalnızca hedefin yeri değişir. En çok 1 saat sorusu (varsa eski SVG'lerini kullan).
 - Kalanlar sade sahne: düz siyah çizgi, **3-7 basit nesne**. Kullanıcının sözü: "bahçe çizeceksen 1 ağaç, yerde 4-5 çiçek; kumsaldan bahsediyorsan dalga, plaj şemsiyesi, havlu, şezlong". Tek nesne (bir pusula) AZ, ayrıntılı tablo ÇOK. Resimler telefonda 80 piksel gösterilir: üçü o boyutta bir bakışta ayrılmalı, renge/ince ayrıntıya/yazıya dayanmamalı. Aynı sorunun üçü aynı ortam olsun (aynı mutfak, farklı sorun).
**L3 · 7 soru.** Sorular uzun, şıklar uzun. Üç şık da kayıtta geçer; hangisinin doğru olduğunu vurgu belirler. Örnek: Helen'e üniversite ödevi, dedikoducu büyükannesi ve hastanedeki olay sorulur, hepsinden söz eder, "none of that would have led to a career if I hadn't been working in a hospital office" doğruyu gösterir. Kalıplar: far more though / I used to..., now I'm / I half expected..., what I found was / that's rarer than you'd think. Her soruda aynı kalıbı kullanma. Doğru şık kayıttaki kelimeleri tekrarlamaz, başka sözle anlatır; yanlışlar kayıttaki kelimeleri taşır.
**L4 · kayıt metnine DOKUNMA** (ses yeniden üretilmesin). Her nota 4. alan: okunuşu yakın iki yanlış, ör. mourning → morning, moaning; Switzerland → Sweden, Swansea; 24 → 34, 21. Yanlış, cevapla eş anlamlı ya da kayda göre doğru olamaz; cümleye dilbilgisi olarak uymalı. Cevap listesinde tek yazım bırak.
**L5 · 5 konuşmacı.** Beşi aynı türden bir durumu yaşar, farklı şeyi hisseder/öğrenir. Seçenek cümlesi konuşmada SÖYLENMEZ, sonuç çıkarılır. Her konuşmacı en az bir başka seçeneğin konusunu da anar (tuzak) ama "bu değildi" denir ya da önemsizleşir. Örnek: "you get used to a dirty pan. What I never quite got over was the timetable on the bathroom door" → "losing the freedom to decide for myself...". Yazınca her konuşmacı için 5 seçeneği tek tek dene: ikinci bir seçenek savunulabiliyorsa düzelt.
**R1 · 7 tabela, hepsi çizilir** (mesaj/e-posta yok). Başlık + 3-5 kısa satır: saat, gün, istisna, ücret, kime başvurulur. Soru iki bilgiyi birleştirtir. Örnek: cumartesi 10-14 açık + "kitchen closes one hour before we do" → 13.30'da ne yapılabilir? Alanlar: `x='BAŞLIK\nsatır\n...'`, `xi='x<sv><n>-t1'..'-t7'`, `xk=` door stand board post paper pool lift fridge train library (en az 4 farklı çerçeve), isteğe bağlı `xc="L('M.. ..')"` (80x44 kutuda sade simge). Yazı karakterleri: Latin harf, rakam, noktalama, £, –.
**R4 · iki küme.** Her kümede 3 kişi/aile/grup + 4 metin; ilk kümede en az biri aile, biri grup. Kişi: 3-4 koşul, biri dolaylı söylensin ("they have no car"). Metin: gerçek bir tanıtım yazısı gibi, 5-7 bilgi. Fazla metin de iki koşulu karşılasın. Bir tablo yapıp her koşulu her metne karşı denetle: yalnızca bir metin hepsini karşılamalı.
**R5 · aynı konu, daha uzun ve bilgi dolu.** Gerçek bilgileri koru; yalnızca emin olduğun bilgiyi ekle, emin değilsen genel anlatım kullan. Çıkarılan cümle zamir/bağlaçla iki yana da tutunur; `extra` konuya uygun ama hiçbir boşluğa uymaz.

## Şıklar (kullanıcının değişmez kuralı)
Üç şık yakın uzunlukta; doğru şık sistemli olarak en uzun ya da en kısa OLMASIN. Çeldiriciler yakın ama kesin yanlış. Seviye dili korunur: A2'de kısa cümle, sık kelime, basit zamanlar; "daha uzun" demek "daha zor kelime" demek değildir.
Her şey özgün: gerçek sınavdan, kitaptan, x_b2_2'den ya da uygulamadaki başka sınavdan metin/senaryo alma. Bu senaryolar YASAK: tamir kafesi haritası, sınıf oturma düzeni, dergi kapağı, elektrik kesintisi, ofis mutfağı, düğün pastası, eczane haritası, otel odası manzarası, ses/radyo anıları, taşınma. Açıklamalar (`e`) doğru Türkçe, kanıt İngilizce tırnakta, — kullanma.

## Dosyaların (yalnızca bunlar)
1. `src/x_<ad>.py` (ör. x_a2_2.py): düzenle. L1 resim adları yeni: `x<sv><n>-n1<a..h>-<kısa>`; saat sorusu eski resim adını koruyabilir. Dosya başındaki Odak listesini metinde gerçekten geçenlere göre güncelle.
2. `gen_plan_<ad>.py`: kuşbakışı planın üç SVG'si. gen_tabela.py içinden çalışır, onun yardımcıları hazır: `box(x,y,w,h,sw,fill,seed=)`, `text(t,x,y,sz,b=)`, `L(d,kalınlık,fill)`, `width`, `TREE`, `w(ad,svg)`. Örnek: gen_tabela.py `townmap` ve `room`. viewBox 0 0 300 300, az bina, yazı en az 24 birim, hedef siyah kutu beyaz yazı. Harita yerine oda, park, müze kat planı, kamp yeri, gemi güvertesi de olur; diğer ajanlarla aynı olmasın diye kendi temana uygun seç.
3. `realfoto/gorsel_ek_<ad>.py`: `EK={'xa22-n1b-..':'english description of 3-7 objects', ..., plan resimleri ve saatler:None}`. Tarif: kısa, sade, nesneleri say; "aynı mutfak" gibi ortak ortamı üçünde de yaz. Marka, yazı, ünlü kişi yok.
Eski L1 SVG'lerini silme (ben silerim). `gen_tabela.py`, `fx.py`, `fx_check.py`, `index.html`, `sinav.js` ve başka sınavlara DOKUNMA. git, build.py, ses üretimi, tarayıcı, alt ajan KULLANMA. Geçici dosyalar /tmp/aj/<ad>/ altında.

## Bitirme sırası (hepsi zorunlu)
1. `cd /home/claude/kelime-defteri/tools/sinav && python3 gen_tabela.py <ad>`; sonra tabela ve planları PNG'ye çevir (`cairosvg` kurulu), tek sayfada birleştir, Read ile BAK: taşan/küçük yazı, çakışan çizgi, 80 pikselde ayrılmayan plan varsa düzelt.
2. `python3 fx_check.py <ad> --metin`: HATA 0, ÖLÇÜ UYARISI 0.
3. `/tmp/fx_<ad>.txt`'yi anahtara bakmadan çöz (L1, L3, L4, L5, R1, R4, R5), sonra `.key` ile karşılaştır. Uyuşmayan ya da iki cevabı savunulabilen soruyu düzelt, 2'yi yinele.
4. Türkçe kısa rapor (en çok 15 satır): L1'deki 8 senaryo tek satırla, L3/L5/R4 özeti, çözümde düzelttiklerin, emin olmadığın bilgi.
