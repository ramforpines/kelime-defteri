# -*- coding: utf-8 -*-
# Çalışma 6 (B1) · sağlıklı beslenme / şehir turu / tatilde ters giden küçük şey
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':6,
'L1':dict(t='Around town and at home',q=[
q([('M',"Excuse me, I'm looking for the children's shoes. Are they on the ground floor?"),('F',"They used to be, next to the bags, but we moved everything last month. Go up to the second floor, past the toys. The first floor's only women's clothes now.")],
  'Which floor are the children\'s shoes on?','the second floor',['the ground floor','the first floor'],'detail','Eskiden zemin kattaydı, birinci kat kadın giyim; ikinci kata çıkmalı: "Go up to the second floor".'),
q([('M2',"Which club are you going to join this term, Oliver?"),('M3',"I wanted to do basketball, but it's on Tuesdays, when I have my guitar lesson. Swimming's full already. So I've put my name down for table tennis. My cousin says it's harder than it looks.")],
  'Which club has Oliver chosen?','table tennis',['basketball','swimming'],'detail','Basketbol salıya denk geliyor, yüzme dolu; masa tenisine yazılmış: "I\'ve put my name down for table tennis".'),
q([('F',"Attention, please. The ten fifteen train to Westbury will now leave from platform six, not platform two as shown on your tickets. It's running about five minutes late. The café on platform four is open while you wait.")],
  'Where should passengers for Westbury go?','to platform six',['to platform two','to platform four'],'detail','Biletlerde iki yazıyor, dörtte kafe var; tren altıncı perondan kalkacak: "will now leave from platform six".'),
q([('F2',"I've packed the sun cream and both our swimming things. Have you got the passports?"),('M',"In my jacket pocket. And I've got the phone charger, don't worry. Oh no, the beach towels! I washed them yesterday, and they're still hanging in the bathroom.")],
  'What has the man forgotten to pack?','the beach towels',['the passports','the phone charger'],'inference','Pasaportlar cebinde, şarj aleti yanında; havlular banyoda asılı kalmış: "they\'re still hanging in the bathroom".'),
q([('F',"What shall we give Grandpa for his birthday? Another scarf?"),('M',"He's got about ten. I thought of a book, but he says his eyes get tired these days. He's always out on his balcony with his plants, though. Let's get him a little lemon tree."),('F',"Perfect.")],
  'What are they going to buy for their grandfather?','a small tree',['a warm scarf','a new book'],'inference','Atkısı çok, gözleri yoruluyor; küçük bir limon ağacı alacaklar: "Let\'s get him a little lemon tree".'),
]),
'L2':dict(t='What do they mean?',q=[
q([('F',"You've had your hair cut, Sam."),('M',"Yes, my sister did it in the kitchen. She's watched lots of videos, apparently. One side's a bit shorter than the other, isn't it? Never mind. It was free, and it'll grow again before the school photo in June.")],
  'How does Sam feel about his haircut?','He is not very worried about it.',['He is angry with his sister.','He is extremely pleased with it.'],'attitude','Bir tarafı kısa ama ücretsiz ve saç uzayacak: "Never mind".'),
q([('F2',"Good morning, this is Mrs Dunn from number twelve. I'm afraid your dog has been barking since you left at eight. I don't mind dogs, but I work at night and I need to sleep. Could we talk about it this evening?")],
  'Why has Mrs Dunn left this message?','to complain about a noise',['to offer to walk a dog','to say a dog has got lost'],'purpose','Köpek sabahtan beri havlıyor ve uyuyamıyor: "your dog has been barking since you left".'),
q([('M2',"I've got an interview on Friday and I'm so nervous, Grace."),('F',"I'd write down the questions they might ask and then practise your answers aloud. Don't just read them in your head. Your flatmate could pretend to be the manager.")],
  'What is Grace\'s advice?','to practise speaking the answers',['to learn a list of facts by heart','to arrive well before the time'],'inference','Cevapları sesli çalışmasını öneriyor: "practise your answers aloud".'),
q([('M',"Are you still doing that evening cooking class?"),('F3',"I've been to four lessons now. The teacher's lovely, and it's not expensive. The thing is, we mostly watch him cook and then taste it. I wanted to get my own hands dirty.")],
  'What disappoints the woman about the class?','She gets little chance to cook herself.',['She does not like the man who teaches it.','She finds the lessons cost too much.'],'inference','Öğretmen iyi, fiyat uygun; ama çoğunlukla izliyorlar: "we mostly watch him cook".'),
q([('F',"Dad, the neighbours' boy wants to borrow my old bike."),('M3',"The red one? You haven't ridden it for two years. Check the brakes first, and tell him he needs a helmet. If he looks after it, he may as well keep it.")],
  'What does the father think about lending the bike?','It is a good idea, as long as it is safe.',['It is a bad idea because the boy is careless.','It is too soon, as his daughter still rides it.'],'inference','Frenleri kontrol etmesini ve kask takmasını söylüyor, hatta bisiklet çocukta kalabilir: "Check the brakes first".'),
]),
'L3':dict(t='Eating well without worrying',sc=[
('F',"With me in the studio is Daniel Okoro, who helps people to plan what they eat. Daniel, why did you choose this job?"),
('M',"I'd like to say I always loved vegetables, but that wouldn't be true. My father was told to change his diet after he became ill. He was given a long list of things he couldn't eat, and nothing about what he could cook. I watched him give up in a month."),
('F',"What's the most common mistake people make?"),
('M',"Changing everything on Monday morning. They throw away the biscuits, buy strange expensive food and by Friday they're eating chips. I ask people to change one thing, such as adding some fruit at breakfast, and to keep doing it until they don't notice it."),
('F',"What about people who say they haven't got time to cook?"),
('M',"I believe them. Many of my clients get home at seven, tired. So I don't ask for wonderful dinners. I tell them to make twice as much on Sunday and put half in the freezer. Beans, soup, rice with vegetables. Then on Wednesday, dinner is already there."),
('F',"Is there any food you tell people never to eat?"),
('M',"No. Once you call something forbidden, people think about it all day. A piece of birthday cake with your family won't hurt you. It's what you do most days that matters."),
('F',"What should parents do if a child refuses vegetables?"),
('M',"Don't fight at the table. Put a little on the plate and say nothing. Better still, let the child wash them or cut the soft ones. My own son wouldn't touch tomatoes until he grew them in a pot. Now he eats them before they reach the kitchen."),
('F',"And what do you eat when nobody's watching?"),
('M',"Cheese on toast, standing by the fridge! I don't feel bad about it. I'd had a long day, and it was delicious."),
('F',"Daniel Okoro, thank you.")],
q=[
q(None,'What made Daniel interested in his job?','seeing his father struggle with a new diet',['becoming ill himself when he was younger','enjoying vegetables from a very early age'],'detail','Babasına yalnız yasak listesi verilmiş ve bir ayda bırakmış: "I watched him give up in a month".'),
q(None,'What does Daniel usually ask people to do at first?','make a single small change and stick to it',['stop buying any biscuits or chips at once','try some unusual food from a special shop'],'detail','Her şeyi birden değiştirmek yerine tek bir şey: "I ask people to change one thing".'),
q(None,'What does Daniel suggest to busy people?','cooking extra food to eat later in the week',['buying ready meals when they are very tired','getting up early to prepare a good dinner'],'detail','Pazar günü iki kat yapıp yarısını dondurmak: "make twice as much on Sunday".'),
q(None,'What is Daniel\'s opinion about food such as birthday cake?','It is fine to enjoy it now and then.',['People should never have it at home.','It is healthy if the family makes it.'],'inference','Yasak yok; önemli olan çoğu gün ne yapıldığı: "It\'s what you do most days that matters".'),
q(None,'What helped Daniel\'s son to start eating tomatoes?','growing the plants himself',['being told to finish them','watching his father cook them'],'detail','Domatesleri saksıda yetiştirene kadar dokunmamış: "until he grew them in a pot".'),
]),
'L4':dict(t='A walking tour of the old town',sc=[('M2',
"Good morning, everybody, and welcome to Kingsbridge. My name's Peter, and I'll be showing you the old town today. Can you all hear me at the back? Good. "
"We start here by the clock tower, and the tour lasts about two hours. First we'll walk down to the river to see the stone bridge, which is older than anything else in the city. Please stay on the pavement, because bicycles come very fast along there. "
"After that we go to the market. We'll stop there for twenty minutes, so you can try the honey cakes. They're the thing this town is famous for, and the stall with the yellow roof sells the best ones. "
"Then we climb up to the castle. There are ninety steps, but there's no hurry, and there's a bench halfway. You can take photographs anywhere outside, but not inside the chapel, where the paintings are very delicate. "
"We finish at the museum at half past twelve. Your ticket for today also lets you in free this afternoon, so don't throw it away. If you get lost at any time, look for my green umbrella. I'll be holding it high above my head.")],
notes=[
('The tour starts beside the ___ tower.','clock','Başlangıç noktası: "We start here by the clock tower".',['church','black']),
('The oldest thing in the city is the stone ___.','bridge','Nehirdeki köprü: "to see the stone bridge".',['fridge','brick']),
('The town is famous for its ___ cakes.','honey','Pazarda tadılacak kek: "try the honey cakes".',['lemon','money']),
('No photos are allowed inside the ___.','chapel','Resimler hassas olduğu için: "not inside the chapel".',['chimney','chamber']),
('The guide will carry a ___ umbrella.','green','Kaybolanlar için: "look for my green umbrella".',['grey','clean']),
]),
'L5':dict(t='A small problem on holiday',ins='Beş kişi tatilde yaşadıkları küçük bir aksiliği anlatıyor. Her konuşmacı için sorunun ne olduğunu seç.',speakers=[
('F',"The hotel was right on the sea, just like the pictures. When we opened the door of our room, though, there was one large bed. There are two of us, me and my brother! It took them until the next morning to move us, so he slept in the bath.",'was given the wrong kind of room','Ağabeyiyle iki ayrı yatak gerekirken tek büyük yataklı oda verilmiş: "there was one large bed".'),
('M',"I'd planned a whole week on the beach and hadn't even packed a jumper. It rained from the day we landed until the day we left. I bought a big ugly coat in the only shop that was open, and I've never worn it since.",'had much worse weather than expected','Plaj tatili planlamış ama hafta boyunca yağmur yağmış: "It rained from the day we landed".'),
('F2',"The museum was wonderful, and I spent ages in there. When I came out, I looked for the tour bus, but the space where it had been was empty. I'd written down the wrong time. A taxi back to the hotel cost me nearly all my spending money.",'was left behind by the group','Saati yanlış yazmış, otobüs gitmiş: "the space where it had been was empty".'),
('M2',"At the airport in Rome, everyone picked up their cases and went home. I stood there watching one pink bag go round and round. Mine turned up three days later. Until then I had to wear my father's shirts, which come down to my knees.",'had to wait for some luggage','Kendi bavulu üç gün sonra gelmiş: "Mine turned up three days later".'),
('F3',"We ate at a little place by the harbour, and I pointed at something on the menu because I liked the name. I couldn't read a word of it. What arrived was a huge plate of tiny fish, all looking at me. I ate the bread.",'ordered something without knowing what it was','Menüyü okuyamadan adını beğendiği şeyi göstermiş: "I couldn\'t read a word of it".'),
]),
}
