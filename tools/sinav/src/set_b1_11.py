# -*- coding: utf-8 -*-
# B1 Çalışma 11 · dinleme: otobüs şoförü röportajı, gençlik festivali, komşular
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':11,
'L1':dict(t='Everyday situations',q=[
 q([('F',"Did you get the birthday present for Dad? You were going to buy him that gardening book."),('M',"The bookshop had sold the last copy. I looked at some gloves too, but he's already got three pairs. So I bought him a new watering can. His old one has a hole in it.")],
   'What did the man buy for his father?','a watering can',['a gardening book','a pair of gloves'],'detail','Kitap tükenmiş, eldivenden babasında zaten var: "So I bought him a new watering can".'),
 q([('M2',"Hi Jenny, it's Marco. About tomorrow's tennis: the courts in the park are being painted, and the sports centre is fully booked until Sunday. My sister says we can use the court behind her school instead, so let's meet there at ten.")],
   'Where will they play tennis tomorrow?','behind a school',['in the park','at the sports centre'],'detail','Parktaki kortlar boyanıyor, spor merkezi dolu: "we can use the court behind her school".'),
 q([('F2',"You're late. Was the traffic bad again?"),('M3',"No, the roads were quite empty, actually. I left home early, but halfway here I realised my laptop was still on the kitchen table, so I had to drive all the way back. At least the lift was working when I arrived.")],
   'Why was the man late?','He forgot his computer.',['The traffic was heavy.','The lift was broken.'],'detail','Yollar boşmuş, asansör çalışıyormuş; bilgisayarı mutfakta kalmış: "my laptop was still on the kitchen table".'),
 q([('F3',"Attention, shoppers. A small black dog has been found near the fruit section. He's wearing a red collar, but there's no name on it. He's now waiting at the information desk, not at the main entrance. If he's yours, please come and collect him.")],
   'Where is the dog now?','at the information desk',['near the fruit section','at the main entrance'],'detail','Meyve reyonunda bulunmuş ama şimdi danışmada: "He\'s now waiting at the information desk".'),
 q([('M',"Shall I make a salad to go with dinner?"),('F',"We had salad at lunch, and there's no lettuce left anyway. I thought about rice, but it takes too long. There's some fresh bread from this morning, so let's just cut that and have it with the soup.")],
   'What will they eat with the soup?','some bread',['some rice','a salad'],'detail','Marul kalmamış, pilav uzun sürüyor: "let\'s just cut that and have it with the soup".'),
]),
'L2':dict(t='How do they feel?',q=[
 q([('M',"So, you've had your first driving lesson! How did it go?"),('F',"Well, I expected to be shaking all the time. But the teacher was so calm that after ten minutes I was actually enjoying it. I stopped the engine twice, but he just laughed. I've already booked the next one.")],
   'How did the woman feel by the end of the lesson?','pleased',['nervous','annoyed'],'attitude','Korkacağını sanmış ama keyif almış: "after ten minutes I was actually enjoying it".'),
 q([('F2',"Hi Tom, it's Priya. You were brilliant in the school play last night! I know you think everyone noticed when you forgot that line, but I honestly didn't, and neither did my parents. Please stop worrying and enjoy tonight's show.")],
   'Why is Priya calling Tom?','to make him feel better',['to say sorry for a mistake','to ask him for a ticket'],'purpose','Tom repliğini unuttuğu için üzülüyor, Priya onu rahatlatıyor: "Please stop worrying".'),
 q([('M2',"I can't decide whether to sell my bike. I hardly ride it now that I live so near the office."),('F3',"Don't sell it yet. You said you'd like to get fitter, and summer's coming. Keep it until September, and if you still haven't used it, sell it then.")],
   'What does the woman suggest?','waiting before deciding',['selling the bike now','riding to work every day'],'inference','Şimdi satmamasını, eylüle kadar beklemesini söylüyor: "Keep it until September".'),
 q([('F',"Did you like the new café on Hill Street?"),('M3',"The coffee was excellent, and the chairs were really comfortable. But we waited twenty-five minutes for two sandwiches, and there were only three other customers. I might go back for a drink, but definitely not for lunch.")],
   'What is the man unhappy about?','the slow service',['the taste of the coffee','the uncomfortable seats'],'attitude','Kahve ve koltuklar iyiymiş ama sandviç çok geç gelmiş: "we waited twenty-five minutes".'),
 q([('M',"Have you seen Laura this morning? She hasn't said a word to anybody."),('F2',"She's been looking at her phone every two minutes. Her exam results are coming out at twelve. She studied really hard, but she says the last question was a disaster.")],
   'How is Laura probably feeling?','worried',['bored','angry'],'inference','Sınav sonucunu bekliyor, son soru kötü geçmiş: "Her exam results are coming out at twelve".'),
]),
'L3':dict(t='Life behind the wheel',sc=[
 ('M',"My guest today is Sandra Lewis, who has driven a city bus for twelve years. Sandra, how did you start?"),
 ('F',"By accident, really. I was working in a bakery, and every morning I took the first bus at five o'clock. One day I saw a notice inside it saying the company needed drivers and would pay for the training. I applied that same week."),
 ('M',"Was the training difficult?"),
 ('F',"The driving itself was easier than I'd expected. A bus is long, but you sit high up and you can see a lot. What I found hard was doing several things together: watching the mirrors, selling tickets and answering questions about which stop to use."),
 ('M',"What time does your day begin?"),
 ('F',"It depends on the week. On early shifts I get up at half past four. I actually like those, because the streets are quiet and I'm home before my children get back from school. Late shifts are the ones I don't enjoy."),
 ('M',"And the passengers?"),
 ('F',"Most are lovely. There's an old gentleman who gets on every Friday and tells me what he's going to cook. People think we get shouted at all day, but that's rare. What really annoys me is cars parked at bus stops, because then older people can't step on safely."),
 ('M',"How could the city get more people to use the bus?"),
 ('F',"Everyone talks about cheaper tickets, and that would help. New buses are nice too. But in my opinion people mainly want to know the bus will come on time. So we need more lanes that only buses can use. Then we wouldn't sit in traffic with everybody else."),
 ('M',"Finally, do you still travel by bus on your days off?"),
 ('F',"I do! My husband laughs at me. But it's relaxing to sit at the back and let someone else worry about the traffic. I only have to remember not to give the driver advice."),
],q=[
 q(None,'How did Sandra find out about the job?','from a notice on a bus',['from a customer at the bakery','from a driver she knew'],'detail','Otobüsün içinde ilan görmüş: "I saw a notice inside it".'),
 q(None,'What did Sandra find difficult during training?','doing many things at once',['controlling such a long vehicle','seeing what was behind the bus'],'detail','Sürmek kolaymış; zor olan aynı anda birkaç iş: "doing several things together".'),
 q(None,'Why does Sandra like early shifts?','She is home before her children.',['She can get up a bit later.','She meets friendlier passengers.'],'detail','Sokaklar sakin ve eve çocuklardan önce dönüyor: "I\'m home before my children get back from school".'),
 q(None,'What makes Sandra angry?','cars left at bus stops',['passengers who shout','questions about tickets'],'attitude','Durağa park eden araçlar: "What really annoys me is cars parked at bus stops".'),
 q(None,'What does Sandra think would help most?','buses that arrive on time',['tickets that cost less','more modern buses'],'inference','İnsanlar en çok dakiklik istiyor: "people mainly want to know the bus will come on time".'),
]),
'L4':dict(t='A youth festival',sc=[('F',"Hello, everyone, and thanks for offering to help at this year's youth festival. It's on Saturday the sixteenth of May in Riverside Park. All volunteers should arrive at nine o'clock, an hour before the gates open. Please don't come to the main gate. Use the small one beside the library, where Kevin will be waiting with your T-shirts. This year the T-shirts are orange, so visitors can find you easily. The music stage is near the lake, and the art tent is next to it. If you're working in the art tent, you'll be helping children to paint masks. We've got plenty of paint and brushes, but please bring an old towel from home for cleaning hands. There'll be a free lunch for all helpers between one and two. It's rice with vegetables, so it's fine for vegetarians. Finally, if it rains, we won't cancel anything. We'll simply move the workshops into the sports hall across the road. Please wear comfortable shoes too, as you'll probably be on your feet for most of the day. If you can't come after all, send me an email by Wednesday, so that I can find somebody else. Any questions?")],
 notes=[
 ('Volunteers arrive at ___ o\'clock','nine','Gönüllülerin varış saati: "arrive at nine o\'clock".',['five','eight']),
 ('Use the gate beside the ___','library','Küçük kapının yeri: "the small one beside the library".',['bakery','gallery']),
 ('Colour of T-shirts: ___','orange','Tişört rengi: "the T-shirts are orange".',['yellow','purple']),
 ('Children will paint ___','masks','Sanat çadırında: "helping children to paint masks".',['mugs','maps']),
 ('Bring an old ___','towel','Evden getirilecek: "bring an old towel".',['bowl','tablecloth']),
]),
'L5':dict(t='About our neighbours',ins='Beş kişi komşuları hakkında konuşuyor. Her konuşmacının komşusu için ne söylediğini seç.',speakers=[
 ('F',"When I moved in, I didn't know anybody. Then on my second evening the woman from number six knocked with a hot pie. She sat down, told me which shop was cheapest and which day the rubbish is collected, and we've been friends ever since.",
  'My neighbour made me feel welcome.','Taşındığında börekle gelmiş, bilgi vermiş: "knocked with a hot pie".'),
 ('M',"The man upstairs practises the trumpet. He's actually rather good, and he's friendly when we meet on the stairs. But I start work at six, and he starts playing at eleven at night. I've asked him twice, very politely, and nothing has changed.",
  'My neighbour is too noisy at night.','Üst komşu gece on birde trompet çalıyor: "he starts playing at eleven at night".'),
 ('F2',"We go away quite often for my job. Mrs Haddad next door has a key, so she waters our plants, feeds the cat and takes in our parcels. She never wants anything for it, although I usually bring her some sweets from wherever we've been.",
  'My neighbour looks after our home.','Yokken çiçek, kedi ve kargolarla ilgileniyor: "Mrs Haddad next door has a key".'),
 ('M2',"I've lived here for three years, and I couldn't tell you the name of the person across the hall. We say good morning, and that's it. I think she works nights. It isn't that either of us is rude. We're just never at home together.",
  "I hardly know my neighbour.",'Üç yıldır adını bile öğrenmemiş: "I couldn\'t tell you the name".'),
 ('M3',"Mr Kaya used to be an electrician. When our lights went out one night, he came round in his slippers with a torch. Since then he's shown me how to change a tap and put up a shelf. I'm much more confident now.",
  'My neighbour has taught me useful things.','Eski elektrikçi komşu tamirat öğretmiş: "he\'s shown me how to change a tap".'),
]),
}
