from common import *
TEXT="""
Every summer, millions of people head for the same famous destinations. Photographs on social media persuade thousands to book the same trip, resulting in a problem called "overtourism". In popular places, streets become overcrowded, house prices rise, and the beauty that first attracted visitors begins to disappear. As more people travel around the world, many destinations are finding it difficult to manage the growing number of visitors. The problem is not simply the number of tourists, but also the way they travel and the pressure their choices can place on a destination.
In recent years, however, a quieter style of travel has been growing. Called responsible, or sustainable, tourism, its central idea is simple: to explore the world without damaging it. Rather than treating a country as a backdrop for photographs, responsible travellers try to protect the environment and support local communities. This approach encourages visitors to think about the effect of their choices before and during a trip. It also asks travellers to see themselves as guests rather than simply consumers, and to consider how their presence affects the places they visit.
Emma, a young traveller from Ireland, shows how attitudes are changing. A few years ago, she used to rush from one famous landmark to the next, staying just long enough to take a picture. Today, she seeks out smaller, remote villages. "I want an authentic experience," she explains. "I stay in family-run guesthouses and eat food cooked by local people." For Emma, this new approach has also changed the way she plans her trips. She now spends more time researching places before she visits them and chooses accommodation based on what kind of experience she wants.
Local businesses also benefit. Mr Costa, who runs a small guesthouse in northern Portugal, says these travellers stay longer, eat in village cafés, and hire local guides. This supports local families and helps preserve their way of life. He believes that visitors can have a positive role when they spend their money in ways that connect them with the local community. For small businesses, these choices can make tourism feel more personal and meaningful.
Experts argue that small decisions — like choosing trains over planes or buying directly from local artists — can reduce negative impacts. "You don't have to stop travelling," one researcher points out. "The goal is simply to travel a little more thoughtfully than in the past." There is no single perfect way to travel responsibly, and different destinations may have different needs. What matters is becoming more aware of the choices we make and their possible consequences. Responsible tourism is ultimately about a change in mindset and genuine respect for local communities.
"""
LIS=SC("""
F: You're listening to Going It Alone. Today two travellers share their honest experiences of travelling solo. Priya is twenty-two and has just had her first trip alone. Robert is sixty-six. Priya, were you confident before you left?
F2: Not at all. I was terrified. I'd never even eaten in a restaurant alone before my trip. But things went wrong, a missed bus, a lost booking, and every problem I solved made me more confident.
F: And Robert?
M: Some people think it's strange to travel solo at my age. I don't care. I love it. It has given me a sense of adventure again.
F: Don't you get lonely?
M: I stay in small guesthouses, where I meet other travellers at breakfast, so loneliness never lasts long. And I've learned to enjoy my own company.
F: Any advice for our listeners?
F2: Start small and build up. Try one night in a nearby town first. You're braver than you think.
""")
UNIT=dict(id='u5',t='Unit 5 · Explore',
vocab=rows("""
destination|varış yeri, gidilecek yer|Venice is a popular destination.
authentic|özgün, sahici|She wanted an authentic experience.
overcrowded|aşırı kalabalık|The old town becomes overcrowded in August.
impact|etki|Mass tourism has a serious impact on towns.
preserve|korumak|Responsible travel helps preserve traditions.
resident|sakin, oturan kişi|Residents can barely move through the streets.
remote|ücra, uzak|They stayed in a remote village.
souvenir|hediyelik eşya, hatıra|He bought a handmade souvenir.
respect|saygı göstermek|Travellers should respect local customs.
thoughtful|düşünceli, özenli|A thoughtful traveller makes better choices.
consequence|sonuç (genelde olumsuz)|Every flight has consequences for the planet.
mindset|bakış açısı, zihniyet|It's really about a change in mindset.
solo|tek başına yapılan|She went on a solo trip around Asia.
adventure|macera|Travel gave him a sense of adventure.
freedom|özgürlük|The freedom of solo travel is wonderful.
spontaneous|plansız, anlık|We made a spontaneous decision to stop.
nervous|gergin, tedirgin|I was nervous before my first trip alone.
accommodation|konaklama yeri|Cheap accommodation is easy to find there.
budget|bütçe|Travelling alone stretched my budget.
get around|ulaşım sağlamak, dolaşmak|It's easy to get around by bus.
rewarding|tatmin edici|Solo travel is challenging but rewarding.
stranger|yabancı (tanımadık kişi)|I chatted with friendly strangers.
journey|yolculuk|It was a long but beautiful journey.
broaden your horizons|ufkunu genişletmek|Travelling alone broadens your horizons.
"""),
lang=[('Gezi planı',["We chose… because…","On the first day, we'll…","We're planning to…","We'll support local…","We'll avoid… because…","We'll respect…","Instead of…, we'll…","We think this is a responsible choice because…"]),
('Avantaj / zorluk',["A big advantage is…","One possible challenge is…","On the other hand,…","I would / wouldn't feel comfortable with…","Personally, I would / wouldn't because…","I agree, but I think…","For me, the biggest concern would be…"]),
('Beklenmedik durum',["If I were in this situation, I…","The first thing I'd do is…","We could…","Another option would be…","I wouldn't… because…","That might work, but…","The safest option would be…"])],
parts=[
GAPBOX('u5-gap','destination · authentic · overcrowded · impact · preserve · residents · remote · souvenir · respect · thoughtful',"""
The beach was so ___ that we couldn't find anywhere to sit.|overcrowded|oturacak yer yok = aşırı kalabalık
Buying local products helps ___ traditional skills.|preserve|becerileri korumak
Tourism can have a huge ___ on nature and on prices.|impact|have an impact on
They travelled to a ___ village that few tourists ever reach.|remote|az turist ulaşır = ücra
A ___ traveller thinks about the effect of their choices.|thoughtful|düşünceli gezgin
I bought a small ___ to remember the trip.|souvenir|hatıra eşyası
Barcelona is a world-famous holiday ___.|destination|tatil yeri
Local ___ sometimes struggle to enjoy their own city.|residents|yerli halk
We should always ___ the customs of the places we visit.|respect|geleneklere saygı
She wanted a real, ___ experience, not a tourist show.|authentic|sahici deneyim
"""),
MC('u5-read','Okuma: Travel That Gives Back',[
("What is the writer's main purpose?",["To discourage people from travelling abroad altogether","To describe a more thoughtful style of travel that protects places and communities","To promote small villages in Portugal and Ireland","To explain how tourists can take better holiday photographs"],'B',"Sorumlu turizmi tanıtıyor.",'gist'),
('According to the text, "overtourism" leads to all of the following EXCEPT:',["Local residents struggling to move freely","Housing becoming increasingly unaffordable","The gradual loss of the beauty that attracts tourists","A growing number of job opportunities for local tour guides"],'D',"Metin iş artışından bahsetmiyor; kalabalık, ev fiyatı, güzelliğin kaybı var."),
("What can we infer about how Emma used to travel?",["She avoided taking photographs at tourist attractions.","She focused on quickly seeing famous sights rather than understanding places.","She preferred expensive hotels to local communities.","She was unwilling to travel outside her own country."],'B',"Fotoğraf çekecek kadar kalıp diğerine koşuyordu.",'inference'),
('"Treating a country as a backdrop for photographs" implies that some tourists:',["regard unfamiliar places as dangerous and avoid them","view destinations mainly as settings for photos rather than places to understand","choose destinations because they offer luxury","use foreign destinations for business"],'B',"backdrop = fon; ülkeyi sadece fotoğraf arka planı görmek.",'inference'),
("Which sentence best expresses the researcher's opinion?",["Travellers should feel guilty whenever they take a holiday.","International travel should be significantly reduced.","People can continue travelling as long as they make more thoughtful choices.","Travelling by train is the only acceptable option."],'C',"'You don't have to stop travelling… more thoughtfully'",'attitude')],TEXT),
MATCH('u5-who','Kim ne diyor?',['Emma','Mr Costa','Researcher / Experts','Critics'],[
("Some people use “responsible tourism” just to feel good about themselves.",'Critics',"Metinde yok; eleştirenlere ait (Critics)."),
("You see a completely different side of a country when you slow down.",'Emma',"Yavaşlayıp köyleri gezen Emma."),
("Visitors now buy bread from the baker and hire local guides.",'Mr Costa',"Pansiyon sahibi yerel kazancı anlatıyor."),
("The aim isn't to feel guilty — it's to travel with greater awareness and thoughtfulness.",'Researcher / Experts',"Araştırmacının görüşü."),
("This way of travelling offers a richer experience for visitors while benefiting the local community.",'Mr Costa',"Ziyaretçi + yerel halk faydası; bir konuşan iki kez kullanılıyor (Mr Costa).")],TEXT),
WM('u5-wm',['solo','adventure','freedom','spontaneous','accommodation','budget','get around','rewarding','stranger','journey'],[
("done suddenly, without planning",'spontaneous'),("a place to stay",'accommodation'),("a person you do not know",'stranger'),("done alone",'solo'),("the money you have to spend",'budget'),("an exciting or unusual experience",'adventure'),("the ability to do what you want",'freedom'),("to travel from place to place",'get around'),("giving a good, satisfying feeling",'rewarding'),("an act of travelling from one place to another",'journey')]),
MC('u5-lis','Dinleme: Going It Alone',[
("What is the main purpose of the radio segment?",["To warn listeners that solo travel is dangerous","To share two travellers' honest experiences of going alone","To advertise a travel company","To compare the prices of different countries"],'B',"İki gezginin dürüst deneyimleri.",'purpose'),
("How did Priya feel before her first solo trip?",["Confident and relaxed","Angry","Bored","Terrified"],'D',"'I was terrified.'",'attitude'),
("What is Robert's attitude towards travelling alone at his age?",["He finds it embarrassing and avoids it.","He thinks it is strange but has no choice.","He loves it and feels it has given him adventure again.","He does it mainly to save money."],'C',"'I love it…'",'attitude'),
("Why does Robert mention staying in small guesthouses?",["Because they are always the cheapest option","Because he meets other travellers, so loneliness never lasts long","Because he doesn't like large hotels","Because they are close to the mountains"],'B',"Orada gezginlerle tanışıyor."),
('When Priya says every problem she solved "made me more confident", she means that:',["travelling alone was too difficult for her","facing and solving difficulties increased her self-belief","she never actually had any problems","she paid other people to solve her problems"],'B',"Sorun çözmek özgüvenini artırdı.",'inference')],k='L',sc=LIS),
MATCH('u5-lm','Dinleme: Kim söyledi?',['Priya','Robert'],[
("I'd never even eaten in a restaurant alone before my trip.",'Priya',"İlk gezisini yapan Priya."),
("Some people think it's strange to travel solo at my age.",'Robert',"Yaşı büyük olan Robert."),
("I've learned to enjoy my own company.",'Robert',"Robert'ın sözü."),
("Solving each problem made me more confident.",'Priya',"Priya'nın deneyimi."),
("Start small and build up — you're braver than you think.",'Priya',"Priya'nın tavsiyesi.")],sc=LIS,k='L'),
])
UNIT['parts'][-1]['au']='u5-lis'
