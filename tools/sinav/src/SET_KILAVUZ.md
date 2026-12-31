# Çalışma seti yazma kılavuzu
Bir dosya = `src/set_<sv>_<n>.py` (yalnız okuma yazılacaksa `src/oku_<sv>_<n>.py`), içinde `S={...}`. n = uygulamadaki Çalışma numarası. Kurucu `setler.py`; denetim: `python3 set_check.py <sv>_<n>` (tools/sinav içinde). Doğru cevap METNİYLE yazılır, harf yazılmaz.
```python
S={'lv':'B1','n':5,
'L1':dict(t='Kısa İngilizce başlık',q=[ # 5 soru, 3 metin şık. İki kişilik konuşma ya da tek kişilik mesaj/anons. Soru '?' ile biter; soruyu ayrı bir ses okur
  dict(sc=[('F','...'),('M','...')],q='What did the man buy?',right='...',wrong=['...','...'],tg=['detail'],e='Türkçe açıklama: "İngilizce kanıt".'),...5]),
'L2':dict(t=..,q=[...5]),   # duygu, amaç, tutum, öneri, çıkarım soruları (L1 somut ayrıntı)
'L3':dict(t=..,sc=[('M','sunucu'),('F','konuk'),...],q=[dict(q,right,wrong[2],tg,e)...5]),  # röportaj, sorular kayıt sırasında
'L4':dict(t=..,sc=[('F','tek kişilik tanıtım konuşması')],notes=[('Meeting point: the ___ gate','north','Türkçe e: "kanıt"',['sesçe yakın yanlış','sesçe yakın yanlış']),...5]),  # cevap kayıtta AYNEN geçer, 1 kelime/sayı; sırası kayıtla aynı; yanlışlar kayıtta geçmez, satıra dilbilgisi olarak uyar ama kayda göre kesin yanlış
'L5':dict(t=..,ins='Beş kişi ... anlatıyor. Her konuşmacı için ... seç.',speakers=[('F','konuşma ("Speaker one" yazma)','doğru seçenek','e'),...5]),
# okuma isteniyorsa:
'R1':dict(t=..,q=[dict(x='CITY LIBRARY\nOpen ...\n...',xs='sign'|'msg',q=..,right=..,wrong=[2],tg,e)...5]),
'R2':dict(t=..,p=['paragraf (1) ______ ...'],gaps=[dict(right=..,wrong=[3],tg=['collocation'],e=..)...6]),
'R3':dict(t=..,p=[4-5 paragraf],q=[dict(q,right,wrong[3],tg,e)...5]),
'R4':dict(t=..,people=[('Ana: Ana wants ... She ...','Metin adı','e: ... {X}')...4],texts=[('Metin adı','metin')...5]),
'R5':dict(t=..,p=['... (1) ______ ...'],gaps=[('çıkarılan cümle','e')...4],extra=['fazla','fazla']),
}
```
`tg`: gist detail inference attitude purpose vocab reference coherence collocation word-formation. Sesler: yalnız M F M2 F2 M3 F3; cinsiyet konuşana uysun, aynı kayıtta her kişiye ayrı etiket.

## Uzunluk (kelime)
| | L1, L2 her biri | L3 | L4 | L5 her kişi | R1 | R2 | R3 | R4 kişi / metin | R5 |
|---|---|---|---|---|---|---|---|---|---|
| A2 | 30-45 | 200-260 | 130-160 | 35-45 | 15-30 | 120-150 | 200-250 | 25-35 / 40-55 | 170-210 |
| B1 | 40-55 | 320-400 | 180-220 | 45-60 | 20-35 | 150-180 | 300-360 | 35-45 / 60-80 | 280-330 |
| B2 | 50-70 | 420-500 | 230-280 | 60-75 | | | | | |
| C1 | 60-75 | 480-560 | 260-320 | 70-85 | | | | | |

## Kurallar
- Konular genel ve herkesin hayatından; verilen konu planı aynen uygulanır (L3 röportaj konusu, L4 tanıtım, L5 beş kişi). L1/L2/R1 karışık günlük konular olur, setin ana konusuna bağlanmaz.
- **Olağan akış:** olaylar mantıklı, sıradan, gerçekçi; saat, fiyat, mesafe, mevsim tutarlı. Kimse bildiği şeyi sormaz, kimse kendinden üçüncü kişi gibi söz etmez. Zamirlerin (it, they, one) neyi gösterdiği hep belli. Kişi/hayvan adı ilk geçtiğinde kim olduğu söylenir ("our dog Rocky"). Tabelalar gerçek bir yerin asacağı kurallar olsun. Tuhaflıkla zorluk yaratma.
- Tek savunulabilir cevap. Yanlış şıklar kayıtta/metinde geçen bilgiye dayanır ve açıkça elenir; şıklar yakın uzunlukta, doğru şık en uzun olmasın; doğru şık kayıttaki cümlenin aynısı değil, başka sözle anlatımı. L1'de kayıt üç şıktan da söz eder.
- L5: beşi aynı durumu anlatır; konuşmacı seçeneği açıkça söylemez, sonuç çıkarılır; başka seçeneklerin konularını da anar ama yalnız biri doğrudur.
- R4: her kişinin 3 koşulu vardır, üçünü yalnız bir metin karşılar. R5: çıkarılan her cümle zamir/bağlaçla tek yere uyar; fazlalar mantıklı görünür ama hiçbir boşluğa uymaz.
- Seviye dili: A2 kısa cümle, sık kelime; B1 günlük, geçmiş/şart/rapor yapıları; B2 soyut fikir, bağlaç; C1 ince anlam, ima, ton. Kısaltmalı doğal konuşma (I'm, don't).
- Özgün yaz; kitap/sınavdan alma. Yaşayan gerçek kişi, marka, alkol, siyaset yok. Emin olmadığın gerçek bilgi yazma.
- `e` Türkçe, kanıtı İngilizce çift tırnak içinde kayıttaki sözlerle AYNEN verir. Türkçede uzun tire kullanma.
## Bitirmeden
`set_check.py` HATA 0 ve UYARI en az. Sonra /tmp/set_<sv>_<n>.txt'yi (anahtarsız) baştan çöz, `.key` ile karşılaştır, iki cevaplı ya da tuhaf olanı düzelt.
