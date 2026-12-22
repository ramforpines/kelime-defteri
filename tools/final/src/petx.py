# Hocanın final formatı: Dinleme 35 (Part 1–5), Okuma 35 (Part 1–5). pet/pet2/pet3 içindeki uygun parçalar yeniden kullanılır.
from common import *
import pet,pet2,pet3
def named(p,sec,part,rng,extra=''):
    p['nm']=p['t']='%s Part %d%s (%s)'%({'Dinleme':'Listening','Okuma':'Reading'}[sec],part,extra,rng);return p
# ---- Dinleme 1: resimli (emoji sahnesi) ----
PICS={
'pet1':[['🚶📵','📚✏️','🎬🍿'],['📦🌱','🔋☀️','💡🛏️'],['📱👀','🚏⏳','⏰😴'],['🔍❌','📖🌙','🗣️💯'],['🍽️🕕','🏫📖','👭🛏️'],['£6','£8','£10']],
'pet2':[['🛶🏘️🌊','🏛️🚤','⛰️🏡'],['🥾','🛂','🔌📱'],['🤝🎁','🏷️🥪','🗑️'],['❤️📈','😴🕗','👟📏'],['🚆','✈️','🚌'],['🧤','🛍️','🥤']],
'pet3':[['🚀👽','👻🔪','😂🎭'],['🐦🌳','👩‍🎤⭐','⚓⛵'],['📱▶️','🏫👩‍🍳','👩‍👧🍲'],['8:35','8:15','8:25'],['🏠💻','💰📈','🧑‍🤝‍🧑🏢'],['⚽📺','🎬📺','🎵🎧']]}
KEEP={'pet1':[0,1,2,3,4,5],'pet2':[0,1,2,3,4,5],'pet3':[0,1,2,3,5,6]}
NEW1={'pet1':[
("What is the woman going to buy at the workshop?","F: I've already got a hammer, and I thought about buying paint. But what I really need for my prototype is a pair of safety glasses.",["safety glasses","a hammer","paint"],"'what I really need' = gözlük.",['🥽','🔨','🎨']),
("How does the man relax after class?","M: Some people play video games to relax. I used to go running, but since my knee started hurting I just lie on the sofa with a book.",["reading a book","going running","playing video games"],"Koşu eskidendi; artık kitap.",['🛋️📖','🏃','🎮'])],
'pet2':[
("What has the girl lost?","F: My keys are in my pocket and here's my wallet. It's my camera. I had it on the beach and now it isn't in my bag.",["her camera","her keys","her wallet"],"Kamera çantada yok.",['📷','🔑','👛']),
("What will the family do on Sunday?","M: It's going to rain, so the picnic is off, and the museum's closed. Let's clear out the cupboards and give the old clothes to charity.",["give away old clothes","have a picnic","visit a museum"],"Piknik iptal, müze kapalı.",['👕📦','🧺🌳','🏛️🖼️'])],
'pet3':[
("Where will the friends meet?","F: Shall we meet at the cinema?\nM: It's so crowded outside it. And the café is closed on Mondays. Let's meet by the library steps.\nF: Fine.",["outside the library","outside the cinema","in the café"],"Kütüphane merdivenleri.",['📚🏛️','🎬🎟️','☕🪑']),
("What did the man study last night?","M: I meant to revise history, and my sister wanted help with maths. In the end I spent the whole evening on computer coding.",["computer coding","history","maths"],"Akşamı kodlamayla geçirdi.",['💻⌨️','🏺📜','➗📐'])]}
def listen1(t,old):
    qs=[old['q'][i] for i in KEEP[t]]
    for q,pc in zip(qs,PICS[t]):q['_pics']=pc
    for n,(q,s,o,e,pc) in enumerate(NEW1[t],1):
        qs.append(dict(id=t+'-l1-n%d'%n,q=q,sc=SC(s),o=o,a=0,tg=['detail'],e=e,_pics=pc))
    old['q']=qs;old['ins']='Kaydı dinle ve doğru resmi işaretle.';return named(old,'Dinleme',1,'1–8')
# ---- Dinleme 2: 8 kısa durum ----
NEW2={'pet1':[
("You will hear two friends talking about a gym. Why has the girl stopped going?","M: Not at the gym any more?\nF: It's cheap and it's close. But I had to book every visit days before, and I can never plan that far.",["Booking in advance was difficult.","The membership cost too much.","The building was too far away."],"Günler önce rezervasyon gerekiyordu."),
("You will hear a man talking about an invention. What is his main point?","F: Your tool sells well now.\nM: Now, yes. The first four versions were useless. If I'd stopped then, there'd be nothing. Keep testing.",["Early failures should not stop you.","Selling is harder than designing.","Tools should be tested only once."],"Denemeye devam.")],
'pet2':[
("You will hear two people talking about a smartwatch. Why won't the woman buy one?","M: You should get a watch like mine.\nF: The price is all right. I just don't want a company knowing when I sleep.",["She is concerned about her privacy.","She thinks they cost too much.","She finds them hard to use."],"Uyku verisini bilmelerini istemiyor."),
("You will hear two friends talking about a village. What did the man enjoy most?","F: Was the village beautiful?\nM: Very, though there wasn't much to do. The best thing was eating with the family we stayed with.",["sharing meals with local people","looking at the lovely views","trying different activities"],"Aileyle yemek.")],
'pet3':[
("You will hear two friends talking about a gallery. What does the woman say about it?","M: Was the exhibition worth it?\nF: The ticket was expensive and I only liked two rooms, but those two I'll remember for years.",["Parts of it were very special.","It was cheap but disappointing.","She enjoyed every room equally."],"İki oda unutulmaz."),
("You will hear two colleagues talking about a course. Why is the man taking it?","F: Another course? Is your boss making you?\nM: No, and there's no extra pay. I'd just hate to be the only one who can't use the new system.",["He does not want to fall behind.","His manager has ordered him to.","He hopes to earn more money."],"Geride kalmak istemiyor.")]}
def listen2(t,old):
    for n,(q,s,o,e) in enumerate(NEW2[t],1):old['q'].append(dict(id=t+'-l2-n%d'%n,q=q,sc=SC(s),o=o,a=0,tg=['attitude'],e=e))
    return named(old,'Dinleme',2,'9–16')
# ---- Dinleme 3: röportaj, 7 soru, 3 şık ----
NEW3={'pet1':("What does Arda say about money and volunteers?",["Neither of them is a problem.","The club needs more of both.","Money is short but helpers are not."],"'Money's fine, and we have enough volunteers.'"),
'pet2':("What advice does Lina give about equipment?",["Do not spend a long time buying it.","Buy the best bicycle you can find.","Make sure that you carry a tent."],"Aylarca alışveriş yapma, ödünç al."),
'pet3':("What did Theo plan to be when he was at school?",["an engineer","a painter","a café owner"],"'I planned to be an engineer.'")}
def listen3(t,old):
    for q in old['q']:   # 3 şık: son çeldirici çıkar (doğru şık her zaman ilk)
        q['o']=q['o'][:3]
    q,o,e=NEW3[t];old['q'].append(dict(id=old['id']+'-7',q=q,o=o,a=0,tg=['detail'],e=e))
    old['ins']='Röportajı dinle, soruları cevapla.';return named(old,'Dinleme',3,'17–23')
# ---- Dinleme 4: cümle tamamlama ----
SEN={
'pet1':("""
Young Makers' Day is on Saturday the (1) ______ of May.
This year the event is in the school (2) ______.
Each team needs (3) ______ members.
Students must bring their own (4) ______.
The winners will get a 3D (5) ______.
To take part, register with Mrs (6) ______.
Lunch will cost (7) ______ pounds.
""",('two/2',"'lunch costs two pounds'")," Lunch isn't free this year, I'm afraid. It costs two pounds."),
'pet2':("""
Volunteers should meet at the (1) ______ station.
They should arrive at (2) ______ in the morning.
The volunteers will paint a (3) ______ for children.
Everyone should wear old (4) ______.
A café will provide free (5) ______ and fruit.
Questions should go to Mr (6) ______.
The work will finish at (7) ______ o'clock.
""",('four/4',"'finish at four'")," We'll finish at four o'clock."),
'pet3':("""
Lifelong Learning Week opens on (1) ______ morning.
The first talk is about the future of (2) ______.
The speaker is Professor (3) ______.
The coding class is in Room (4) ______.
A ticket for the week costs (5) ______ pounds.
Visitors should bring a (6) ______ to the coding class.
The week ends with a (7) ______ in the library.
""",('concert',"'a concert in the library'")," On the last evening, we'll close the week with a concert in the library.")}
def listen4(t,old):
    notes,(a,e),more=SEN[t]
    d=COMPL(t+'-l4s',notes,[(x[0],e2) for x,e2 in zip(old['a'],old['e'])],old['sc']+[])
    d['a']=old['a']+[a.split('/')];d['e']=old['e']+[e];d['tg']=[['detail']]*7
    d['sc']=old['sc'][:-1]+[(old['sc'][-1][0],old['sc'][-1][1]+more)]
    d['ins']='Dinle ve her cümleyi BİR ya da İKİ kelimeyle (ya da sayıyla) tamamla.';return named(d,'Dinleme',4,'24–30')
# ---- Dinleme 5: 5 konuşmacı, A–E, fazladan seçenek yok ----
SPK={
'pet1':("why they changed a daily habit",[
("I wanted to sleep better.","F: I used to read messages in bed until one o'clock. Now the phone stays in the kitchen, and I drop off in ten minutes. That was the whole idea.","Uyku için telefonu dışarıda bırakıyor."),
("A friend persuaded me.","M: I never thought of walking to class. My friend Ali kept asking me to join him, and in the end I couldn't say no.","Arkadaşı ısrar etti."),
("I needed to save money.","F: Buying lunch every day was costing me a fortune, so now I cook at the weekend and take it with me.","Para biriktirmek için."),
("A doctor advised me to.","M: After my check-up, the doctor said I sat for too long, so I now stand up every half hour.","Doktor tavsiyesi."),
("I was getting poor marks.","F: Two bad exam results in a row woke me up. I started studying in the library instead of in front of the television.","Kötü notlar.")]),
'pet2':("what they enjoyed most about a trip",[
("the local food","M: The beaches were fine, but what I still dream about is the fish soup the landlady made.","Balık çorbası."),
("the people I met","F: I went alone and was never lonely. A couple on the train and a student at the hostel made the week.","Tanıştığı insanlar."),
("the peace and quiet","M: No cars, no music, no phone signal. I hadn't heard silence like that for years.","Sessizlik."),
("learning something new","F: A woman in the village taught me to weave a basket. I came home with a skill, not a souvenir.","Sepet örmeyi öğrendi."),
("feeling more confident","M: I found my way round without any help, in a language I didn't speak. I feel I can do anything now.","Özgüven.")]),
'pet3':("how technology has changed their work",[
("I no longer travel to an office.","F: I used to spend two hours a day on buses. Now my desk is next to my bedroom.","Ofise gitmiyor."),
("I had to learn new skills.","M: When the new system arrived, I couldn't even open a file. I did an evening course for six months.","Yeni beceri öğrenmek zorunda kaldı."),
("Boring tasks are done for me.","F: The program fills in all the forms now, so I spend my time actually talking to customers.","Sıkıcı işleri program yapıyor."),
("I feel I am watched more.","M: The software records when I start, when I stop, even how fast I type. I don't like it.","Gözetleniyor."),
("I find it harder to switch off.","F: Messages arrive at midnight, and I answer them. Work never really finishes.","İşten kopamıyor.")])}
ORD={'pet1':[2,0,4,1,3],'pet2':[1,3,0,4,2],'pet3':[3,0,2,4,1]}
def listen5(t):
    topic,L=SPK[t];L=[L[i] for i in ORD[t]];sc=[]
    for n,(o,s,e) in enumerate(L,1):
        sp,line=SC(s)[0];sc.append((sp if n<3 else sp+'2','Speaker %s. '%['one','two','three','four','five'][n-1]+line))
    d=MATCH(t+'-l5',"Dinleme 5",[o for o,s,e in L],[('Speaker %d'%n,o,e) for n,(o,s,e) in enumerate(L,1)],sc=sc,k='L',ins='Five people are talking about %s. Her konuşmacıya uyan ifadeyi seç; her harf yalnız bir kez kullanılır.'%topic)
    return named(d,'Dinleme',5,'31–35')
# ---- Okuma 1: 7 kısa metin ----
NEWR={'pet1':[
('sign',"COOKING CLASS\nThis Thursday's class is full.\nAdd your name to the list for next week.","What does the notice say?",["There are no places left this Thursday.","The class will not be held this Thursday.","Next week's class is already full."],"Bu perşembe dolu."),
('msg',"Mum, the library's closing early so I'm coming home to study. Could you ask Ben to keep the music down?\nIrem","What does Irem want her mum to do?",["ask her brother to be quieter","collect her from the library","find her some study music"],"Müziği kıssın.")],
'pet2':[
('sign',"BEACH CAR PARK\nFull after 11 a.m. in summer.\nA free bus runs from the town centre.","What is the notice suggesting?",["Late visitors should use the bus.","The car park closes at 11 a.m.","The bus costs less than parking."],"11'den sonra dolu; ücretsiz otobüs."),
('msg',"Hi Emma, the charity can't collect our old sofa until Friday, so please don't let Dad put it outside yet.\nJo","Why has Jo written?",["to stop the sofa being moved out too soon","to ask Emma to take the sofa to the charity","to say the charity does not want the sofa"],"Cumaya kadar dışarı çıkmasın.")],
'pet3':[
('sign',"MUSEUM\nPhotographs are welcome,\nbut please switch off the flash.","What can visitors do?",["take pictures without using a flash","take pictures only outside the museum","buy photographs at the entrance"],"Flaşsız fotoğraf serbest."),
('msg',"Team, the coding workshop has moved to Room 6 because the projector in Room 2 is broken. Same time.\nMr Brown","Why has the room changed?",["some equipment is not working","more people want to attend","the time of the class is new"],"Projektör bozuk.")]}
def read1(t,old):
    for n,(s,x,q,o,e) in enumerate(NEWR[t],1):old['q'].append(dict(id=t+'-r1-n%d'%n,x=x,xs=s,q=q,o=o,a=0,tg=['purpose'],e=e))
    return named(old,'Okuma',1,'36–42')
# ---- Okuma 2: 9 soruluk cloze (tüm ünitelerin hedef kelimeleri) ----
CL={
'pet1':("A better week","Last term my life was so (1) ______ that I never stopped. Constant (2) ______ from my phone made it hard to think. I did not have the (3) ______ to ignore them, so I turned them off. I also decided to (4) ______ at an animal shelter. At first I found it difficult to (5) ______ with the noise, but the other helpers gave me a lot of (6) ______. Now I feel less (7) ______, and I even have time to cook. I try not to (8) ______ any food, and I (9) ______ my friends to do the same.",[
(['hectic','urgent','spare','remote'],"hectic life"),(['notifications','recommendations','consequences','emissions'],"telefondan gelen bildirimler"),(['willpower','confidence','imagination','curiosity'],"irade"),(['volunteer','donate','invest','launch'],"gönüllü olmak"),(['cope','tackle','handle','overcome'],"cope with"),(['support','demand','effort','profit'],"destek"),(['overwhelmed','abandoned','homesick','redundant'],"bunalmış"),(['waste','spend','lose','miss'],"waste food"),(['encourage','suggest','recommend','insist'],"encourage sb to do")]),
'pet2':("Travel and the planet","Tourism can have a serious (1) ______ on small places. When a (2) ______ becomes too popular, local (3) ______ struggle to live normally. A thoughtful traveller tries to (4) ______ local customs and to (5) ______ pollution. Trains usually produce fewer (6) ______ than planes. Some travellers also wear a (7) ______ that counts their steps, so they walk more. Governments, meanwhile, should (8) ______ in clean energy, because (9) ______ power from the sun and wind will not run out.",[
(['impact','damage','harm','result'],"have an impact on"),(['destination','journey','direction','adventure'],"gidilen yer"),(['residents','strangers','citizenships','audiences'],"yerli halk"),(['respect','express','expect','inspect'],"saygı göstermek"),(['reduce','resign','refuse','remain'],"reduce pollution"),(['emissions','leftovers','setbacks','portions'],"salım"),(['device','sensor data','tool box','breakthrough'],"cihaz"),(['invest','pay','spend','launch'],"invest in"),(['renewable','reliable','affordable','flexible'],"yenilenebilir")]),
'pet3':("Work and art in a new age","Many jobs are changing because of (1) ______. Workers whose jobs become (2) ______ may need to (3) ______. Those who stay curious find it easier to (4) ______ to new situations. Technology is changing art too. A computer can (5) ______ a picture in seconds, but some people say it only (6) ______ real artists. Others think a street (7) ______ painted by hand says more about a community, especially when the owner has given (8) ______. Whatever we choose, we should not give up our (9) ______ without thinking.",[
(['automation','adaptation','subscription','motivation'],"otomasyon"),(['redundant','homesick','abandoned','exhausted'],"işten çıkarılan"),(['retrain','replace','release','recharge'],"yeni meslek öğrenmek"),(['adapt','adjust in','acquire','develop'],"adapt to"),(['generate','diagnose','commute','persevere'],"üretmek"),(['imitates','imports','engages','monitors'],"taklit etmek"),(['mural','graffiti tag','genre','prototype'],"duvar resmi"),(['permission','reputation','feedback','qualification'],"izin"),(['privacy','surveillance','efficiency','vandalism'],"mahremiyet")])}
def read2(t):
    title,text,qs=CL[t]
    d=CLOZE(t+'-r2c',text,[(o,'A',e) for o,e in qs]);d['title']=title;return named(d,'Okuma',2,'43–51')
# ---- Okuma 3: 7 soru ----
NEW7={'pet1':[("How did the writer feel after the fifth failure?",["ready to stop the project","sure the next one would work","angry with her neighbour","proud of what she had learned"],"Her şeyi kutuya koyup bıraktı."),("What would be a good title for the text?",["Learning to stay with a problem","How to get rich at sixteen","Why computers make mistakes","A summer spent in hospital"],"Sabretmek ana fikir.")],
'pet2':[("What did she think of her daughter's idea at first?",["She was unwilling to try it.","She was excited about it.","She had thought of it herself.","She agreed it would be easy."],"'I didn't like the idea.'"),("Why does she still wear the watch?",["It once gave her a useful warning.","It helps her to sleep at night.","Her daughter asks her to do so.","It tells her how she is feeling."],"Kalp atışı uyarısı.")],
'pet3':[("What happened in the second week of the course?",["He lost some work and almost left.","He became quicker than the others.","He asked his son for his money back.","He changed to a different teacher."],"Bir saatlik iş kayboldu."),("What is his job now?",["He follows the city's traffic on screens.","He drives one of the automated buses.","He teaches computing to other drivers.","He writes software for the company."],"Kontrol merkezi.")]}
def read3(t,old):
    for n,(q,o,e) in enumerate(NEW7[t],6):old['q'].append(dict(id=old['id']+'-%d'%n,q=q,o=o,a=0,tg=['detail'],e=e))
    return named(old,'Okuma',3,'52–58')
# ---- Okuma 4: iki alt bölüm, 3 profil, A–D (1 fazla) ----
M4={
'pet1':[("Three students describe what they need. Match each with an offer.",[
("Ada can never find quiet at home and has an important exam.","a silent study room open until midnight","Sessizlik + sınav."),
("Berk sits at a screen all day and wants to move in the fresh air.","a lunchtime walking club in the park","Açık havada hareket."),
("Ceren has an idea for a product but knows nothing about money.","free advice on pricing and profit","Para bilgisi.")],"a weekend course in painting walls"),
("Three clubs are looking for members. Match each group with a club.",[
("Two friends who love repairing broken things.","a monthly evening where people fix things","Tamir."),
("A family that wants to eat together more slowly.","a class on cooking simple meals together","Birlikte yemek."),
("A group of new students who do not know anyone yet.","a city tour for people who have just arrived","Yeni gelenler.")],"a race for experienced long-distance runners")],
'pet2':[("Three travellers describe what they want. Match each with a holiday.",[
("Lara wants to travel alone but not to eat alone.","small guesthouses with one shared table","Ortak sofra."),
("Onur wants his money to help the people who live there.","a tour run entirely by village families","Yerel halka katkı."),
("Sena hates planning and likes to decide on the day.","a rail pass valid on any train you choose","Plansız.")],"a fixed coach tour of three capital cities"),
("Three groups want to help others. Match each group with a project.",[
("Office workers who are only free at lunchtime.","a one-hour collection of unsold food at noon","Öğle arası."),
("A school class with old but clean clothes.","a winter coat drive for a local shelter","Temiz eski giysi."),
("Neighbours who enjoy working outdoors together.","a Sunday clean-up along the river","Açık hava.")],"reading to patients by telephone at night")],
'pet3':[("Three people describe what they want to learn. Match each with a course.",[
("Yusuf lost his job and wants a completely new career.","a six-month evening course in coding","Yeni meslek."),
("Nil wants to use AI without letting it do her thinking.","a workshop on checking what AI tells you","Bilinçli AI."),
("Umut wants to paint large pictures in public legally.","a mural class that arranges permission","İzinli mural.")],"a discussion group about old black and white films"),
("Three groups are planning an evening. Match each group with a place.",[
("Friends who want the biggest sound and screen possible.","a cinema with a new surround system","Büyük ekran ve ses."),
("Parents who cannot leave a sleeping baby.","a streaming service with films on demand","Evde."),
("Citizens worried about cameras in their street.","a public meeting about privacy in the city","Mahremiyet.")],"an online sale of second-hand computers")]}
def read4(t):
    out=[]
    for s,(ins,prof,extra) in enumerate(M4[t],1):
        d=MATCH(t+'-r4-%d'%s,'',[o for p,o,e in prof]+[extra],[(p,o,e) for p,o,e in prof],ins=ins+' Bir seçenek fazladır.')
        out.append(named(d,'Okuma',4,'59–61' if s==1 else '62–64',' · Section %d'%s))
    return out
# ---- Okuma 5: tek metin, iki alt bölüm, 3 boşluk, A–D (1 fazla) ----
G5={
'pet1':("My year without notifications",
("""Last January I turned off every notification on my phone. (1) ______ I was constantly picking up the phone to check whether I had missed something. (2) ______ After about two weeks, however, the urge became weaker.
The biggest surprise was my evenings. (3) ______ Now I cook properly and I have started drawing again.""",
["At first, it made things worse rather than better.","Some days I did this more than a hundred times.","They used to disappear while I scrolled through videos.","So I bought a newer phone with a much larger screen."],["'At first' → sonraki cümlede daha çok bakıyor","'did this' = telefonu eline alma","'They' = akşamlar"]),
("""Not everything was easy. (1) ______ I solved this by asking them to phone me if something was urgent.
Would I recommend it? Yes, but do not change everything at once. (2) ______ That is enough to show you how much time you have. (3) ______ Mine certainly did not end.""",
["My friends complained that I replied too slowly.","Start with one app, or one meal without your phone.","And do not worry that your social life will stop.","Notifications are the most useful thing a phone can do."],["'them' = arkadaşlar","'That is enough' = küçük başlangıç","'Mine did not end' = sosyal hayat"])),
'pet2':("A town that shares",
("""Three years ago, our supermarket threw away boxes of bread and fruit every night. (1) ______ A group of neighbours decided that this had to change. They asked the manager if they could collect it. (2) ______ He was afraid that someone might become ill. The neighbours did not give up. (3) ______ After reading it, the manager agreed to a short trial.""",
["Most of it was still perfectly good to eat.","At first he refused.","They wrote a clear plan for checking and storing everything.","They decided to sell the food for a high price."],["'it' = atılan yiyecek","'He was afraid' → reddetti","'After reading it' = plan"]),
("""Today twenty volunteers take turns. (1) ______ Some of it goes to a school, and the rest to elderly people who live alone.
The project has had another effect. (2) ______ Many say they now waste less at home too. The manager is pleased as well. (3) ______""",
["Each evening they fill their cars with surplus food.","People who had never spoken before have become friends.","His shop now pays much less to have rubbish taken away.","The shop then closed and has not opened since."],["'Some of it' = toplanan yiyecek","'Many say' → komşular","Müdürün memnuniyet sebebi"])),
'pet3':("The wall on Mill Street",
("""The wall behind the old market used to be covered in ugly tags. (1) ______ Then a young artist asked the owner whether she could paint it. The owner hesitated. (2) ______ She showed him drawings and promised to include local people. The work took three weeks. (3) ______ One older man brought her tea every afternoon.""",
["The city painted over them, but they always came back.","He did not want any more trouble.","During that time, neighbours often stopped to watch.","The artist painted the wall secretly during the night."],["'them' = tags","'hesitated' → sorun istemiyor","'that time' = üç hafta"]),
("""When it was finished, a newspaper printed a photograph. (1) ______ A bakery and a small gallery have opened since then. Not everyone is happy. (2) ______ The artist replies that a wall nobody looked at is now one people talk about. (3) ______ She has already had two more offers.""",
["Soon visitors began to arrive from other districts.","Some say the bright colours do not suit such an old area.","Other owners seem to agree with her.","Nobody has visited the street since that day."],["Fotoğraf → ziyaretçiler","'The artist replies' → eleştiri","'two more offers' → diğer mal sahipleri"]))}
def read5(t):
    title,*secs=G5[t];out=[]
    for s,(text,opts,es) in enumerate(secs,1):
        d=SENT(t+'-r5-%d'%s,text,opts,'ABC',es);d['title']=title
        d['ins']='Metnin %s yarısı: her boşluğa uyan cümleyi seç. Bir cümle fazladır.'%('ilk' if s==1 else 'ikinci')
        out.append(named(d,'Okuma',5,'65–67' if s==1 else '68–70',' · Section %d'%s))
    return out
def build():
    res=[]
    for X in pet.EXAMS+[pet2.EXAMS2,pet3.EXAMS3]:
        t=X['id'];O={p['id'][len(t)+1:]:p for p in X['parts']}
        parts=[listen1(t,O['l1']),listen2(t,O['l2']),listen3(t,O['l4']),listen4(t,O['l3']),listen5(t),
               read1(t,O['r1']),read2(t),read3(t,O['r3'])]+read4(t)+read5(t)
        res.append(dict(id=t,t='Practice Exam %s · 70 questions'%t[-1],parts=parts))
    return res
