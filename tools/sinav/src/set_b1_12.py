# -*- coding: utf-8 -*-
# B1 Çalışma 12 · dinleme: ikinci el dükkânı röportajı, dil kursu, erken kalkma nedenleri
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':12,
'L1':dict(t='Short conversations',q=[
 q([('M',"What time's your eye test? Half past two?"),('F',"It was, but the receptionist rang this morning. Two of the staff are ill, so she offered me one o'clock or quarter to four. I can't leave work at lunchtime, so I took the later one.")],
   'What time is the eye test now?','3.45',['2.30','1.00'],'detail','İki buçuk iptal, öğlen işten çıkamıyor; geç olanı seçmiş: "quarter to four".'),
 q([('F2',"Is this your family? Which one's your cousin Diego?"),('M2',"He's not the tall one with the beard, that's my uncle. And he's not the boy holding the baby either. Diego's at the front, the one wearing glasses and a striped jumper. He hates that photo.")],
   'Which person is Diego?','the one in glasses',['the one with a beard','the one with a baby'],'detail','Sakallı olan amcası, bebek tutan da o değil: "the one wearing glasses".'),
 q([('F3',"Good evening, passengers. We're sorry to tell you that the nine o'clock ferry to the island won't leave tonight because of the thick fog. The café will stay open, and there's a free bus to a nearby hotel. The first boat tomorrow sails at seven.")],
   'Why is the ferry not leaving tonight?','It is too foggy.',['It is very windy.','The engine is broken.'],'detail','Yoğun sis yüzünden: "because of the thick fog".'),
 q([('M3',"Have you finished decorating the bedroom?"),('F',"Almost. I painted the walls last weekend, and they look great. The new curtains arrived yesterday and they're already up. I'm still waiting for the carpet, though. The shop says it'll be here on Friday.")],
   'What is still missing from the bedroom?','the carpet',['the curtains','the paint'],'detail','Duvarlar boyalı, perdeler takılmış: "I\'m still waiting for the carpet".'),
 q([('M',"Excuse me, I bought these trainers for my daughter on Monday. They're the right size, and she loves the colour, but look, the bottom of the left one is already coming off. Could I have another pair, please?")],
   'What is wrong with the trainers?','One of them is damaged.',['They are too small.','They are the wrong colour.'],'inference','Numara ve renk doğru, sol tekin altı açılmış: "the bottom of the left one is already coming off".'),
]),
'L2':dict(t='What do they mean?',q=[
 q([('F',"I've been offered a place on the cooking course, but it's on Thursdays."),('M2',"That's your football night, isn't it? Well, you can play football with us any week. This course only runs once a year, and you've been talking about it since January. I'd take it.")],
   'What is the man doing?','advising her to take the course',['asking her to stay in the team','warning her about the price'],'purpose','Kursu kabul etmesini öneriyor: "I\'d take it".'),
 q([('F2',"How's your new flatmate?"),('M',"Hannah? She's friendly, and she pays her bills on time. It's just that she never washes her cup. There are five of them in the living room right now. It's a small thing, I know, but it drives me mad.")],
   'How does the man feel about the cups?','annoyed',['surprised','amused'],'attitude','Küçük şey ama sinirlendiriyor: "it drives me mad".'),
 q([('M3',"Hello, it's Ravi from next door. A delivery driver left a big box with me this afternoon, and it's got your name on it. I'm going out at seven, so could you pick it up before then? Otherwise, tomorrow morning's fine.")],
   'Why is Ravi leaving this message?','to say he has a parcel',['to invite a neighbour out','to ask for help moving'],'purpose','Komşunun kolisi onda: "A delivery driver left a big box with me".'),
 q([('F3',"We could walk along the river to the museum."),('M2',"It's a lovely idea, but have you looked at those clouds? And my mother's knee has been bad all week. It's only three stops on the tram, and it goes right to the door.")],
   'What does the man think they should do?','take the tram',['walk by the river','stay at home'],'inference','Bulutlar ve annesinin dizi yüzünden tramvayı öneriyor: "It\'s only three stops on the tram".'),
 q([('F',"You're still here? I thought your interview was this morning."),('M3',"It's been moved to next week. I'd ironed my shirt, practised all my answers and hardly slept. Then they sent an email at eight! Now I've got to feel like this all over again.")],
   'How does the man feel about the change?','fed up',['relaxed','grateful'],'attitude','Hazırlanmış, uyumamış, şimdi aynı şeyi baştan yaşayacak: "all over again".'),
]),
'L3':dict(t='The second-hand shop',sc=[
 ('F',"Today I'm talking to Omar Said, who runs a second-hand shop near the old market. Omar, why did you open it?"),
 ('M',"I lost my job when the furniture factory closed. I had a garage full of chairs and tables that I'd repaired for fun, and my wife said I should either sell them or find somewhere else to live. So I rented a tiny shop for six months to see what happened. That was nine years ago, and she still reminds me whose idea it was."),
 ('F',"What sells best?"),
 ('M',"When we started, I was sure it would be furniture. People do buy it, but not very often. What disappears fastest is kitchen things: pans, plates, teapots. Students come in September and buy everything they need in one afternoon."),
 ('F',"Where do all these things come from?"),
 ('M',"Mostly from local people who are moving house. They ring me, and I go round with the van. I have a cup of tea, look at everything and offer a price. I used to take everything, which was a mistake. Now I say no to anything electrical, because I can't check that it's safe."),
 ('F',"Has anything arrived that you wouldn't sell?"),
 ('M',"I once bought a box of tablecloths from a lady, and underneath were her mother's photographs and letters. She hadn't noticed. I drove back to her house that evening. She cried, and she's been one of my best customers ever since."),
 ('F',"Have your customers changed?"),
 ('M',"Very much. Ten years ago people came because they didn't have much money, and they didn't always want their friends to know. Now young people tell everyone. They like having something nobody else has, and they hate throwing things away. One girl even brought her friends to see a lamp she'd found."),
 ('F',"What advice would you give to someone buying second-hand?"),
 ('M',"Open every drawer and sit on every chair. Don't just look at the price. And if you love something, buy it then, because it won't be there next week. People go home to think about it, and then they come back. I've seen so many sad faces on Monday mornings."),
],q=[
 q(None,'Why did Omar open the shop?','His factory job had ended.',['His wife wanted to run one.','He needed a bigger garage.'],'detail','Mobilya fabrikası kapanınca işsiz kalmış: "I lost my job when the furniture factory closed".'),
 q(None,'What does Omar sell most quickly?','things for the kitchen',['chairs and tables','clothes for students'],'detail','En hızlı mutfak eşyaları gidiyor: "What disappears fastest is kitchen things".'),
 q(None,'What does Omar say about electrical things?','He does not accept them.',['He repairs them himself.','He sells them to students.'],'detail','Güvenliğini kontrol edemediği için almıyor: "I say no to anything electrical".'),
 q(None,'What did Omar do with the photographs?','He gave them back.',['He sold them to someone.','He put them in his shop.'],'inference','Aynı akşam geri götürmüş: "I drove back to her house that evening".'),
 q(None,'How are customers different today?','They are proud to buy used things.',['They have less money than before.','They complain more about prices.'],'attitude','Eskiden saklarlardı, şimdi herkese anlatıyorlar: "Now young people tell everyone".'),
]),
'L4':dict(t='Welcome to the language course',sc=[('M',"Good evening, and welcome to the language centre. My name's Peter, and I'll explain how your Spanish course works. There are twelve people in your group, and you'll meet twice a week, on Mondays and Wednesdays. Lessons begin at seven and finish at half past eight. Please note that next week we won't be in this room, because the heating is being repaired. Go to room fifteen on the second floor instead. Your teacher is Elena, who comes from the north of Spain. You don't need to buy a coursebook, as we'll lend you one. What you should bring is a small notebook for new words. In the last lesson of each month, we don't use the book at all. Instead, the whole class cooks a simple Spanish dish together and talks about it. If you miss a lesson, you can watch a short video on our website. And the coffee machine by reception is free for students, so do come early. You don't need to know any Spanish at all to join us. Tonight we'll start by learning how to say hello and ask somebody's name.")],
 notes=[
 ('Number of students in the group: ___','twelve','Gruptaki kişi sayısı: "There are twelve people".',['twenty','eleven']),
 ('Next week go to room ___','fifteen','Gelecek haftaki sınıf: "Go to room fifteen".',['fifty','sixteen']),
 ('The teacher\'s name is ___','Elena','Öğretmen: "Your teacher is Elena".',['Helen','Alina']),
 ('Bring a small ___','notebook','Getirilecek şey: "bring is a small notebook".',['backpack','textbook']),
 ('Once a month the class ___ a dish','cooks','Ayın son dersinde: "the whole class cooks a simple Spanish dish".',['books','chooses']),
]),
'L5':dict(t='Early starts',ins='Beş kişi sabahları neden erken kalktığını anlatıyor. Her konuşmacı için nedeni seç.',speakers=[
 ('M',"My alarm goes at half past five. I'm not training for anything, and my office doesn't open until nine. But my dog, Biscuit, doesn't care about that. If I'm not downstairs with his lead by six, he jumps on the bed and licks my ear.",
  'My pet needs to go out.','Köpeği tasmayla dışarı çıkmak istiyor: "with his lead by six".'),
 ('F',"I live quite far from the hospital, and the first direct train goes at six twenty. There is a later one, but then I have to change twice and run for the bus. So I get up in the dark, even though my shift starts at eight.",
  'I have a long journey to work.','Hastane uzak, erken direkt treni yakalıyor: "I live quite far from the hospital".'),
 ('F2',"Once the children are awake, somebody always needs a sock or a signature. Between five and six, nobody asks me for anything. I make coffee, sit by the window and read a few pages. It's the only hour that belongs to me.",
  'I want some quiet time for myself.','Çocuklar uyanmadan kendine ait bir saat: "It\'s the only hour that belongs to me".'),
 ('M2',"I've got exams in June, and in the evenings my brain simply stops. I tried studying until midnight and remembered nothing. Now I go to bed at ten and open my books at six. Everything seems much clearer then, and I can actually remember it the next day.",
  'I study better in the morning.','Akşam kafası durduğu için sabah çalışıyor: "open my books at six".'),
 ('F3',"The pool near me is wonderful before seven, because there are only three or four of us. After that the schools arrive. My doctor told me to swim for my back, and if I don't go first thing, I know I'll never go at all.",
  'I exercise for my health.','Doktor beli için yüzmesini söylemiş: "My doctor told me to swim for my back".'),
]),
}
