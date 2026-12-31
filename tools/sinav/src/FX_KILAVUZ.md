# Yeni sınav yazma kılavuzu (hocaların final formatı)
Bir sınav = `src/x_<sv>_<n>.py` içinde tek bir `X` sözlüğü (ör. `x_b2_2.py`). Kurucu `src/fx.py`, denetim `python3 fx_check.py b2_2 --metin`.
Doğru cevabı METNİYLE `right` alanına yaz; harf/sıra yazma, şıkları kurucu karıştırır.

```python
X={'id':'b2-2','lv':'B2','t':'Sınav 2',
'L1':[ # 8 soru, 3 resimli şık. sc: konuşma (en çok 2 kişi). Soru metni kaydın sonunda otomatik okunur.
  dict(sc=[('F','...'),('M','...')],q='What did the man buy?',right='a map',wrong=['a torch','a rope'],
       im={'a map':'xb22-l1a-map','a torch':'xb22-l1a-torch','a rope':'xb22-l1a-rope'},tg=['detail'],e="Türkçe açıklama, \"kanıt\"."),...],
'L2':[ # 8 soru, 3 metin şık, resim yok. Soru '?' ile bitsin
  dict(sc=[...],q='...?',right='...',wrong=['...','...'],tg=['attitude'],e='...'),...],
'L3':dict(sc=[('M','sunucu...'),('F','konuk...'),...],q=[dict(q=..,right=..,wrong=[2 adet],tg=..,e=..)]*7),   # röportaj; sorular kaydın sırasında
'L4':dict(title='...',sc=[('F','tek kişilik konuşma')],notes=[('Meeting point: the ___ gate',['north','northern'],'e'),...7]), # ___ tek; cevap kayıtta AYNEN geçer, 1-2 kelime/sayı; sıra kayıtla aynı; ilk kabul edilen yazım kayıttaki
'L5':dict(ins='Beş kişi ... anlatıyor. Her konuşmacı için ... seç.',speakers=[('F','konuşma (“Speaker one” YAZMA, otomatik)','o kişinin doğru seçeneği','e'),...5]), # 5 seçenek bire bir
'R1':[dict(x='CITY LIBRARY\nkısa metin',xs='sign'|'msg',q='What does the notice say?',right=..,wrong=[2],tg=..,e=..),...7],
'R2':dict(title=..,p=['paragraf (1) ______ ...',...],gaps=[dict(right=..,wrong=[3],tg=['collocation'],e=..),...9]),
'R3':dict(title=..,p=[4-6 paragraf],q=[dict(q=..,right=..,wrong=[3],tg=..,e=..),...7]),
'R4':[dict(people=[('Ana: Ana wants ... She ...','Metin adı','e: ... ({X})'),...3],texts=[('Metin adı','metin'),...4]),dict(...)],  # iki ayrı küme, her birinde 1 metin fazla. {X} yerine harf gelir. C1'de people yerine yazar görüşü soruları olabilir (ins= ile yönergeyi değiştir)
'R5':dict(title=..,parts=[dict(p=['... (1) ______ ...'],gaps=[('çıkarılan cümle','e'),...3],extra='fazla cümle'),dict(...)]),  # aynı metnin iki yarısı; numaralar her yarıda 1-3
'S':dict(intro='~200 kelimelik (A2: 120) tanıtım örneği',pics=[('xb22-s-1','Türkçe açıklama','English description'),('xb22-s-2',..,..)],
   pic_q='Look at the two pictures. Say what you can see / Describe the two pictures. Then say which ... you would prefer, and why.' (hocaların ifadesi: compare YAZMA),pic_model='...',op_q='...',gq=['3 kısa yol gösteren soru'],op_model='...')}
```
`tg`: gist detail inference attitude purpose vocab reference coherence collocation word-formation ya da grammar.js konu id'leri.
Sesler: M F M2 F2 M3 F3 (çeşitlenir); AF/AM Amerikan, IF/IM/SF/SM/FF/IT başka aksanlar. Cinsiyet konuşana uysun.

## Konu çeşitliliği (24 Aralık 2026, kullanıcı kuralı)
Konular sürekli değişir: aynı çerçeve (teknoloji, bilim, arılar, oyun tasarımı, şehir bahçesi ...) sınavlar arasında tekrar etmez ve bir sınavın bölümleri de tek temaya bağlanmaz; L3, L4, L5, R2, R3, R4 (iki küme), R5 birbirinden farklı alanlardan olur. Röportaj konuğu her sınavda bambaşka bir çevreden: sporcu, tırmanışçı, kimyager, esnaf, öğrenci, müzisyen, pilot, balıkçı, aşçı, itfaiyeci ... (kullanıcının örnekleri); aynı meslek ikinci kez kullanılmaz. L5 konuşmacıları ve R4 kişileri de aynı çeşitlilikte. Yeni sınavdan önce `sinav.js`'deki bütün başlıkları listele, konu planını kullanıcıya onaylat.

**KONULAR GENEL OLACAK (kullanıcı, 29.12.2026: "konuları seçerken çok spesifik seçmeye başladın, biraz daha genel konular olmasına özen göster"):** başlıklar herkesin hayatında olan genel konular olsun: spor, sağlık, uyku, yemek, müzik, arkadaşlık, tatil, okul, iş, dil öğrenmek, telefon, çevre, alışveriş, ev, ulaşım. Tek bir nesnenin tarihi, nadir meslek ya da tuhaf olay (alışveriş arabasının icadı, ağaç cerrahı, papağan bakmak) ANA KONU olmaz. Çeşitlilik konunun içindeki kişi, olay ve sorudan gelir. Bu kural yukarıdaki sıra dışı meslek örneklerinin önüne geçer.

**KONUŞMA FOTOĞRAFLARINDA TEK NET DEĞİŞKEN (kullanıcı, 30.12.2026: "değişkenler net olsun, onun üzerine yorum yapılacak sonuçta"):** iki fotoğraf arasında yalnızca sorunun karşılaştırdığı şey değişir; kişi, yaş, kıyafet, kadraj ve (konu yer değilse) ortam AYNI kalır. Kötü: parkta kitap okuyan yaşlı adam / trende tablet kullanan genç kadın (yaş, yer, kişi, araç hepsi farklı). İyi: aynı kadın, aynı koltuk, birinde basılı kitap, ötekinde tablet. Yöntem: ilk fotoğrafı üret, ikincisini onu `imageReferences` ile vererek "aynı kişi, aynı kadraj, yalnızca X değişsin" diye üret. `pic_model` de bu farkın üstüne kurulur.

**İLK KEZ GÖREN GÖZ (kullanıcı, 30.12.2026: "daha önce düşünmemiş biri neler düşünecek diye bakman da lazım"):** yazan kişi "istediğim çıktı mı" diye bakar, saçmalığı görmez. Bu yüzden her yeni sınav ve fotoğraf, NE AMAÇLANDIĞI SÖYLENMEDEN ayrı bir ajana verilir: soruları anahtarsız çözer, tuhaf, mantıksız, doğal olmayan her şeyi yazar. Fotoğraflarda sorulacaklar: boş yer varken ayakta duran var mı, insanlar baktıkları şeye dönük mü, nesneler mümkün mü, örnek cevaptaki her cümle fotoğrafta gerçekten görünüyor mu. Düzeltmeden sonra ikinci bir taze göz bakar. Fotoğraf isteminde "candid, unposed, nobody looks at the camera" yaz; alkol ve marka olmasın.
Konuşma Part 2 çiftleri `src/konusma2.py`'de (bütün sınavlara build.py uygular).

## YENİ DÜZEN (duzen:2) · bundan sonraki HER sınav böyle yazılır (örnek: x_b2_2.py)
Ajana verilecek tam talimat: `src/DUZEN2_TALIMAT.md`.
- `X`'e `'duzen':2` koy.
- **SENARYO GERÇEKÇİ OLACAK (kullanıcı, 24.12.2026: "akıl mantık ve hayatın olağan akışında olsun"):** L1 ve diğer sahneler herkesin yaşayabileceği sıradan olaylar; nesneler normal boyutta. Yasak örnekler: el arabasıyla para, insandan büyük çek, balkabağından kayık, sahada koyun, bacada ayakkabı, orkestrada yere yatmak. Çeşitlilik tuhaflıktan değil, farklı yer, meslek ve kişilerden gelsin; zorluk dilden ve çıkarımdan gelsin. Diğer sınavlarla neredeyse aynı soruyu tekrar etme (aynı yer + aynı şıklar). Çizim tarifinde "realistic, everyday sizes" yaz.
- **L1:** resim tek nesne değil ama sade: düz siyah çizgi, gölge/karakalem/arka plan YOK, sahne başına 3-7 basit nesne (bahçe = 1 ağaç + 4-5 çiçek; kumsal = dalga, şemsiye, şezlong, havlu). Üçü yan yana küçük gösterilir, küçükken seçilmeli. En az bir soru kuşbakışı plan/harita (aynı plan, yalnızca hedefin yeri değişir; `gen_tabela.py`'de çizilir; az bina, büyük yazı), kalanı üç sade sahne. Konuşma üç şıktan da söz eder; ikisi bir gerekçeyle elenir. Aynı sorunun üç sahnesi aynı ortamda olsun.
- **L3:** sorular 12-20 kelime, şıklar 9-15 kelime. Üç şık da kayıtta geçer; doğru olan bağlaç/niteleme ile öne çıkar ("none of that would have ... if", "far more, though"). Doğru şık en uzun olmasın.
- **L4:** yazma yok, şıklı: `notes=[('satır ___',['cevap'],'e',['okunuşu yakın','okunuşu yakın']),...]`. Yanlışlar sesçe yakın ama kayda göre kesin yanlış; cevapla eş anlamlı olmasın.
- **L5:** beşi aynı durumu yaşar, şıklar 10-15 kelime. Konuşmacı seçeneği açıkça söylemez, sonuç çıkarılır; başka seçeneklerin konularını da anar.
- **R1:** hepsi çizilmiş tabela: `xi='x<sv><n>-t1'`, `xk=` door pool stand lift fridge train library board; `x` satırları tabelaya aynen yazılır (`python3 gen_tabela.py <sv>_<n>`). Saat, gün, istisna gibi 3-5 bilgi; soru iki bilgiyi birleştirtsin.
- **R4:** kişi, aile, grup karışık; 55-70 kelime, 3-4 koşul. Metinler 95-125 kelime, dördü de en az bir koşulu karşılar gibi görünsün. Bir metin fazla, bir seçenek tek soruda kullanılır (uygulama kilitler).
- **R5:** her yarı 290-330 kelime; çıkarılan cümleler 10-22 kelime.
- Gerçek sınavdan hatırlanan metin/senaryo KULLANILMAZ, yalnızca soru biçimi alınır.
- B2 sayılarıdır; A2 yaklaşık yarısı, B1 dörtte üçü, C1 %15 fazlası. Aşağıdaki tabloda L3, L5, R4, R5 için bu bölüm geçerlidir.

## Metin uzunlukları (kelime)
| | L1 her biri | L2 her biri | L3 | L4 | L5 (5 kişi toplam) | R1 | R2 | R3 | R4 metin | R5 her yarı |
|---|---|---|---|---|---|---|---|---|---|---|
| A2 | 30-45 | 30-45 | 200-260 | 130-170 | 170-220 | 15-30 | 150-180 | 220-280 | 25-40 | 70-90 |
| B2 | 40-60 | 50-70 | 420-520 | 260-320 | 300-370 | 25-40 | 190-230 | 420-520 | 50-70 | 130-170 |
| C1 | 45-65 | 60-80 | 480-600 | 280-340 | 330-420 | 30-45 | 210-260 | 520-650 | 60-90 | 160-210 |

## İçerik
- Verilen konu planı kullanıcının ONAYLADIĞI plandır, aynen uygula. Okuma konuları R2, R3, R5 ve R4'e; dinleme konuları L3, L4, L5'e. L1/L2/R1/yazılı ayrıntılar ve konuşma da ana temada ama çeşitli olsun. Konuşma resimleri iki karşıt durum göstersin.
- HER ŞEY YENİ: uygulamadaki hiçbir metin, senaryo, soru, resim ya da başlık yeniden kullanılmaz. Başlamadan `sinav.js`'deki başlıklara bak (node ile). Gerçek sınavlardan/kitaplardan kopyalama yok.
- Gerçek bilgiler (bilim, tarih, sayı) doğru olmalı; emin olmadığını yazma. Yaşayan gerçek kişilere söz ya da görüş yakıştırma; röportaj kişileri ve kurumlar kurgusal.
- Seviye dili: A2 kısa cümleler, temel zamanlar, sık kelimeler. B2 soyut fikir, bağlaçlar, dolaylı anlatım. C1 ince anlam, ima, ton; şıklar yorum ister.
- Odak kelimeleri: repo kökündeki core.js'ten o seviyenin (words.js `level`) en az 70 kelimesi doğal ve doğru anlamda geçsin (A2 için A1/A2; B2 için B2; C1 için C1, C1'de en az 60). Dosya başına yorum olarak listele, betikle geçtiğini doğrula.

## Soru kalitesi
- Tek savunulabilir cevap. Her yanlış şık kayıtta/metinde geçen bir bilgiye dayanır ve açıkça elenir. Saçma şık yok. Doğru şık metindeki cümlenin aynısı değil, başka sözle anlatımı olsun (A2'de hafif).
- Doğru şık en uzun olmasın. R2'de yanlış kelimeler o boşluğa dilbilgisi ya da eşdizim yüzünden kesin uymasın; her birini cümlede dene.
- R4: üç koşulu yalnızca tek metin karşılar, diğerleri bir koşulda düşer. R5: her boşluk zamir/bağlaç/zincirle tek cümleye uyar, `extra` hiçbirine uymaz.
- L5'te konuşmacılar diğer seçeneklerin kelimelerini de ansın ama yalnızca biri doğru olsun.
- `e` Türkçe (Türkçe karakterlerle), kanıtı İngilizce tırnakla verir. Türkçe metinde — ve – kullanma.

## Resimler
`gen_x_<sv><n>.py` yaz: gen_svg.py'deki person/head/table ve gen_sp.py'deki yardımcıları örnek al (viewBox 0 0 400 260, düz renk, YAZISIZ; saat ve rakam gerekiyorsa çiz). L1 için 24, konuşma için 2 SVG → img/pet/x<sv><n>-*.svg. Aynı sorunun üç resmi birbirinden bir bakışta ayrılsın ve şıkkı gerçekten göstersin. Hepsini tek sayfada çizdirip Read ile bak, bozukları düzelt. gen_sp.py'yi import etme (dosya yazar), gereken yardımcıları kopyala.

**Gerçek görseller (zorunlu):** SVG yalnızca geçici resimdir. `realfoto/gorsel_x.py`'ye 26 resmin hepsi için İngilizce tarif ekle: konuşma resimleri gerçekçi fotoğraf (örnek cevapta anılan ayrıntılar tarifte geçsin), dinleme şıkları siyah beyaz karakalem çizim (renge dayalı ayrım kurma, yazı/rakam isteme). Saat ve grafik gibi doğruluğu şart olanlara `None` yaz, vektör kalır. Paralel yazımda ajan tarifleri raporuna koyar, birleştiren ekler. Sınav birleştirilince `python3 realfoto/plan_x.py` eksikleri plana ekler; günlük görev Gemini'yle üretir, betaya koyar.

## Bitirmeden
1. `python3 fx_check.py <sv>_<n> --metin`: HATA 0, uzun şık uyarısı en çok 3.
2. /tmp/fx_<sv>_<n>.txt dosyasını anahtara bakmadan baştan sona çöz, sonra .key ile karşılaştır; uyuşmayan ve iki cevaplı soruyu düzelt, yeniden çalıştır.
3. Yalnızca kendi dosyalarını yaz (x_<sv>_<n>.py, gen_x_<sv><n>.py, img/pet/x<sv><n>-*). build.py çalıştırma, ses üretme, git komutu kullanma, başka dosyaya dokunma; geçici dosyalar repo dışında. Diğer beş sınavı paralel ajanlar yazıyor.
Rapor (kısa, Türkçe): bölüm konuları, Odak kelime sayısı, çözümde düzelttiklerin, emin olmadığın bilgiler, bilinen eksikler.

**SORUYU AYRI SES OKUR (30.12.2026):** L1 ve L2'de kaydın sonundaki soru `N` etiketiyle, konuşmacılardan farklı bir sesle okunur (fx.py + sesler.py). Tabela metni değişince o tabelanın sorusunu yeniden çöz: bir bilgiyi yumuşatmak yanlış şıkkı doğru yapabilir.

## Yeni sınav yayına girmeden
- `python3 build.py` çıktısındaki sınav sayısını ve `grep -c '"b1-20"' sinav.js` gibi her yeni kimliği tek tek kontrol et (dosyanın yazılmış olması uygulamaya girdiği anlamına gelmez).
- Lig puanı sunucuda hesaplanır: sınav eklenince ya da bir cevap değişince `node tools/sinav/anahtar.js` çıktısını Supabase'de çalıştır (supabase-sinav-puan.sql). Anahtarı olmayan sınav puan vermez.
