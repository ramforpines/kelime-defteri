# Elle yazılmış sorular: Misafir ağırlamak ve teşekkür notu yazmak
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
QX={}
QX["Make yourself at home."]=[
 Q("A guest has just arrived at your flat and stands nervously at the door. You want them to relax. What could you say?","Come in and make yourself at home.",["Come in and thank you for having me.","Come in and help yourself to the soup."],"Misafiri rahatlatmak için 'Make yourself at home.'; diğerleri teşekkür ve yemek ikramı."),
 Q("Which phrase means “Kendi evinde gibi rahat ol.”?","Make yourself at home.",["Let me show you around.","Thank you for having me."],"'Make yourself at home.' misafire rahat olmasını söyler; diğerleri gezdirme ve teşekkür."),
 Q(N('“Put your bags anywhere and make yourself at home.”'),
   'Relax and feel free, as if this were your place.',
   ['Go back to your own house right now and relax there.', 'Please build a little space for your things.', 'Cook your own meals while you are staying.'],
   "'Make yourself at home' 'rahatına bak' demektir; eve dönmesini söylemez.")]
QX["Let me show you around."]=[
 Q("A visitor says your flat is lovely. You want to offer a tour of the rooms. What could you say?","Thanks. Let me show you around the flat.",["Thanks. Make sure you lock the door.","Thanks. Would you like some more soup?"],"Gezdirmeyi 'Let me show you around.' önerir; diğerleri uyarı ve yemek ikramı."),
 Q("Which phrase means “Sana etrafı göstereyim.”?","Let me show you around.",["Make yourself at home.","Help yourself to ..."],"'Let me show you around.' evi gezdirmeyi önerir; diğerleri rahat etmeyi ve ikramı anlatır."),
 Q(N("“You've never been here before. Let me show you around.”"),
   "I'll take you to see the different parts of the place.",
   ["I'll show you something round that I keep in this place.", 'Allow me to go around and see you some time.', "I'll give you a map so you can explore alone."],
   "'show around' etrafı gezdirmektir; harita verip yalnız bırakmak değildir.")]
QX["Did you have a good journey?"]=[
 Q("Your friend has just arrived at your door after a long trip. What could you ask?","Hi! Did you have a good journey?",["Hi! Would you like some more tea?","Hi! I'm truly grateful for your help."],"Yolculuğu sormak için 'Did you have a good journey?'; diğerleri ikram ve teşekkür."),
 Q("Which phrase means “Yolculuk nasıldı?”?","Did you have a good journey?",["Let me show you around.","Go ahead and ..."],"Yolculuğu sorar; diğerleri gezdirme ve izin verme."),
 Q(N('“Welcome! Did you have a good journey?”'),
   'Was your trip here all right?',
   ['Did you have a good day at work?', 'Would you like to go on a trip?', 'Did you bring a good travel guide?'],
   "Kalıp misafire yolculuğunu sorar; 'journey' gün (day/journée) demek değildir.")]
QX["Go ahead and ..."]=[
 Q("A guest asks politely if they may wash up before dinner. You give permission. What could you say?","Of course. Go ahead and use the shower.",["Of course. It's a local speciality.","Of course. Thank you for having me."],"İzin vermek için 'Go ahead and ...'; diğerleri yemek bilgisi ve teşekkür."),
 Q("Which phrase means “Çekinme, ...”?","Go ahead and ...",["It's a local speciality.","I hope we can do it again soon."],"'Go ahead and ...' çekinmemesini söyler; diğerleri yemek bilgisi ve gelecek dilek."),
 Q(N('A: Could I open the window? B: Of course, go ahead and open it.'),
   'Yes, please do it if you want to.',
   ['Yes, walk in front and I will follow.', 'Yes, but please wait until a bit later.', 'You must open it, whether you want to or not.'],
   "'go ahead' izin verir: 'buyur, yap'. İleri yürümek ya da zorunluluk değildir.")]
QX["Would you like some more ...?"]=[
 Q("Your guest says the soup is delicious and their bowl is nearly empty. What could you ask?","I'm glad. Would you like some more soup?",["I'm glad. Make yourself at home.","I'm glad. Thank you for having me."],"İkram teklif etmek için 'Would you like some more ...?'; diğerleri rahat ettirme ve teşekkür."),
 Q("Which phrase means “Biraz daha ... ister misin?”?","Would you like some more ...?",["Let me show you around.","It's a local speciality."],"Ek ikram teklif eder; diğerleri gezdirme ve yemek bilgisi."),
 Q(N('“Your plate is empty. Would you like some more rice?”'),
   'Can I give you another serving?',
   ['Do you like rice better than this?', 'Could you give me some of your rice?', 'Would you like to cook rice some time?'],
   "'Would you like some more ...?' ikramdır; genel olarak sevip sevmediğini sormaz.")]
QX["Help yourself to ..."]=[
 Q("Dinner is on the table and your guest hesitates. You tell them to take what they want from the salad. What could you say?","Yes, it's ready. Help yourself to some salad.",["Yes, it's ready. Did you have a good journey?","Yes, it's ready. I'm truly grateful for the salad."],"Servis yapmalarını 'Help yourself to ...' söyler; diğerleri yolculuk sorusu ve teşekkür."),
 Q("Which phrase means “İstediğin kadar ... al”?","Help yourself to ...",["Go ahead and ...","Let's try the local place."],"'Help yourself to ...' servis izni verir; diğerleri genel izin ve restoran önerisi."),
 Q(N('“Lunch is on the table, so help yourself to salad.”'),
   'Please take as much as you want.',
   ['Please help me to make the salad.', 'You should only eat salad for your health.', 'Please serve the salad to the other guests.'],
   "'Help yourself' 'buyurun, alın' demektir; yardım etmek değildir.")]
QX["It's a local speciality."]=[
 Q("A visitor asks what a dish on the table is. It is famous in your region. What could you say?","It's a local speciality. You should try it.",["It's a thank-you note. You should try it.","It's my bedroom. You should try it."],"Yöreye özgü yemeği 'It's a local speciality.' tanıtır; diğerleri mantıksız."),
 Q("Which phrase means “Bu yöreye özgü bir yemek.”?","It's a local speciality.",["Help yourself to ...","Make yourself at home."],"Yöresel yemeği tanıtır; diğerleri ikram ve rahat ettirme."),
 Q(N("“You should try this soup. It's a local speciality.”"),
   'It is a dish this area is well known for.',
   ['It is a dish that is sold all over the world.', 'It is a special price only for local people.', 'It is a dish made by a doctor who works nearby.'],
   "'local speciality' yöreye özgü yemektir; yerlilere özel indirim ya da uzman doktor değildir.")]
QX["Let's try the local place."]=[
 Q("You and a visitor are choosing where to eat tonight, and you'd like a small restaurant by the harbour. What could you say?","Let's try the local place near the harbour.",["Thank you for having me near the harbour.","Make yourself at home near the harbour."],"Yerel lokantayı önermek için 'Let's try the local place.'; diğerleri teşekkür ve rahat ettirme."),
 Q("Which phrase means “Yerel lokantayı deneyelim.”?","Let's try the local place.",["It's a local speciality.","Help yourself to ..."],"Yerel mekânı önerir; diğerleri yemek tanıtma ve ikram."),
 Q(N("“We could eat at the hotel, but let's try the local place.”"),
   'I suggest that we eat somewhere typical nearby.',
   ['I insist that you go and test that restaurant today.', 'Let us make an effort to find where we are.', "Let's cook a dish from this area ourselves."],
   "'Let's try' birlikte denemeyi önerir; emir ya da test etmek değildir.")]
QX["Thank you for having me."]=[
 Q("You are leaving after a lovely weekend at a friend's house. What could you say to the host?","Thank you for having me. I had a wonderful time.",["Make yourself at home. I had a wonderful time.","Help yourself to dinner. I had a wonderful time."],"Misafir ev sahibine 'Thank you for having me.' der; diğerleri ev sahibinin sözleri."),
 Q("Which phrase means “Beni ağırladığın için teşekkürler.”?","Thank you for having me.",["Let me show you around.","Would you like some more ...?"],"Misafirin teşekkürüdür; diğerleri ev sahibinin sözleri."),
 Q(N("“We're leaving now. Thank you for having me.”"),
   'I am grateful that you welcomed me as a guest.',
   ['I am grateful that you have something of mine.', 'Thank you for agreeing to marry me one day.', 'Thank you for the food that you gave me to take.'],
   "'having me' 'beni ağırlamak' demektir; 'have' sahip olmak anlamında değildir.")]
QX["I'm truly grateful for ..."]=[
 Q("You are writing a thank-you note and want to express deep thanks for your host's kindness. How could you begin?","I'm truly grateful for your kindness.",["I'm truly welcome for your kindness.","I'm truly going to show you around."],"Derin minnet için 'I'm truly grateful for ...'; diğerleri bağlama uymuyor."),
 Q("Which phrase means “... için gerçekten minnettarım”?","I'm truly grateful for ...",["I hope we can do it again soon.","It meant a lot to me."],"'I'm truly grateful for ...' minnettarlığı bildirir; diğerleri gelecek dilek ve duygusal değer."),
 Q(N("“I'm truly grateful for all the advice you gave me.”"),
   'I really want to thank you for your help.',
   ['I really think your help was rather good.', 'I honestly would like you to help me more.', 'I am truly sorry for taking up your time.'],
   "'grateful' minnettar demektir; 'great' ya da özür ile ilgisi yoktur.")]
QX["It meant a lot to me."]=[
 Q("A friend asks whether you liked the gift she gave you. It touched you deeply. What could you say?","Yes, it meant a lot to me. Thank you.",["Yes, it was a local speciality. Thank you.","Yes, let me show you around. Thank you."],"Duygusal değeri 'It meant a lot to me.' anlatır; diğerleri hediye ile ilgisiz."),
 Q("Which phrase means “Benim için çok anlamlıydı.”?","It meant a lot to me.",["Thank you for having me.","Go ahead and ..."],"Bir şeyin kişisel değerini anlatır; diğerleri ağırlama teşekkürü ve izin."),
 Q(N('“You came to my first concert. It meant a lot to me.”'),
   'It was very important to my feelings.',
   ['It was rather expensive for me.', 'I did not understand what you meant.', 'It was not very kind of you to do that.'],
   "'meant a lot' 'benim için çok değerliydi' demektir; 'mean' burada kaba ya da pahalı değildir.")]
QX["I hope we can do it again soon."]=[
 Q("You are finishing a thank-you note after a lovely evening. How could you end it?","It was a lovely evening. I hope we can do it again soon.",["It was a lovely evening. Help yourself to some more.","It was a lovely evening. Let me show you around."],"Notu 'I hope we can do it again soon.' kapatır; diğerleri ikram ve gezdirme."),
 Q("Which phrase means “Umarım yakında yine yapabiliriz.”?","I hope we can do it again soon.",["It meant a lot to me.","Did you have a good journey?"],"Gelecekte tekrarı diler; diğerleri duygu ve yolculuk sorusu."),
 Q(N('“What a lovely afternoon! I hope we can do it again soon.”'),
   'I would like us to meet like this another time.',
   ['I think we have to repeat this because it failed.', 'I have arranged another meeting with you next week.', 'I would like you to do it again while I watch.'],
   'Kalıp tekrar görüşme dileğidir; kesin plan ya da baştan yapma zorunluluğu değildir.')]
