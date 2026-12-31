# -*- coding: utf-8 -*-
# A2 Çalışma 8 (dinleme): küçük dükkân sahibi / pazar yeri / son aldıkları şey
D=lambda s:[tuple(x.split(': ',1)) for x in s.split(' | ')]
E=lambda e:e.replace('{','"').replace('}','"')
def Q(sc,q,right,wrong,tg,e):
    d=dict(q=q,right=right,wrong=wrong,tg=[tg],e=E(e))
    if sc:d['sc']=D(sc)
    return d
S={'lv':'A2','n':8,
'L1':dict(t='Where, when and what',q=[
Q("F: Where shall we have our picnic, Ali? By the river? | M: It's too wet there after all that rain. The park near the school is closed on Mondays. Let's go up the hill behind the church.",
 'Where are they going to have the picnic?','on the hill',['by the river','in the park'],'detail','Nehir kenarı ıslak, park pazartesi kapalı: {Let\'s go up the hill}.'),
Q("M: Did you paint your bedroom green, Lily? | F: I wanted to, but Mum said it was too dark. My brother's room is blue, and I didn't want the same. So mine's yellow now.",
 'What colour is Lily\'s bedroom?','yellow',['green','blue'],'detail','Yeşil çok koyu bulunmuş, mavi kardeşinin odası: {mine\'s yellow now}.'),
Q("F: Hi, Grandpa. I've got a new phone number. It's nearly the same as the old one, but the last two numbers are different. It was four five, and now it's five four.",
 'What are the last two numbers of the new phone number?','54',['45','55'],'detail','Eskisi dört beş, yenisi tersi: {now it\'s five four}.'),
Q("M: How many people are coming to dinner? Six? | F: There were six, but Jane and her husband can't come. Then my brother phoned, and he's coming. So put five plates on the table.",
 'How many plates does the man need?','five',['six','four'],'detail','Altıdan iki kişi düştü, bir kişi eklendi: {put five plates on the table}.'),
Q("F: What's the matter, Ryan? Have you got a headache? | M: No, my head's fine now. I played basketball yesterday, and today I can't move my arm. My legs are all right.",
 'What part of Ryan\'s body hurts today?','his arm',['his head','his legs'],'detail','Baş ve bacaklar iyi: {today I can\'t move my arm}.'),
]),
'L2':dict(t='Why do they say it?',q=[
Q("M: I'm going to sell my guitar. I never have time to play it. | F: Don't sell it yet. Put it in the living room, not in the cupboard. When you can see it, you'll play it.",
 'What is the woman\'s advice?','Keep the guitar where you can see it.',['Sell the guitar and buy a smaller one.','Find a teacher and have some lessons.'],'purpose','Satmadan önce görünür yere koymasını söylüyor: {Put it in the living room}.'),
Q("F: Look at this photo of me at five. | M: Is that you, Mum? With that short hair? And what are you wearing? That hat is bigger than your head! I can't stop laughing!",
 'How does the boy feel when he sees the photo?','He thinks it is funny.',['He feels a bit sad.','He is angry with her.'],'attitude','Gülmeden duramıyor: {I can\'t stop laughing}.'),
Q("M: This is a message for Mrs Hill. It's Carl at the bike shop. Your bike is ready, but we couldn't find the same red seat, so we've put on a black one. Please tell us if that's a problem.",
 'Why is Carl phoning?','to say the bike is ready, with one change',['to ask Mrs Hill to choose another bike','to say the repair will take another week'],'purpose','Bisiklet hazır, yalnız sele siyah olmuş: {Your bike is ready}.'),
Q("F: Are you coming swimming on Saturday? | M: I'd love to, but I've got to look after my little cousins all day. Ask me again next week, OK? I really need some exercise.",
 'What can we understand about the man?','He would like to go another time.',['He does not enjoy swimming at all.','He will bring his cousins to the pool.'],'inference','Gitmek istiyor ama bu hafta olmaz: {Ask me again next week}.'),
Q("M: The food was great, but we waited fifty minutes for it. | F: I know. But there was only one young waiter for all those tables. I felt sorry for him.",
 'What does the woman think about the waiter?','He had too much work to do.',['He was rude to the people.','He forgot about their food.'],'attitude','Tek garson bütün masalara bakıyordu: {only one young waiter for all those tables}.'),
]),
'L3':dict(t='The shop on the corner',sc=D(
"M: Today I'm in a small shop on Green Street. It belongs to Mrs Farida Khan. How long have you had this shop, Mrs Khan? | "
"F: Twelve years. Before that I was a cook in a school, but I always wanted to talk to people, not to pots! | "
"M: What time do you start? | "
"F: I open the door at seven, but I get up at five, because the fresh bread arrives at six. | "
"M: What do you sell most? | "
"F: People think it's milk or sweets. In fact it's bread. In summer I sell lots of ice cream too, but bread goes every day of the year. | "
"M: There's a big supermarket near here now. Is that a problem? | "
"F: It was at first. Their prices are lower than mine. But I know my customers. When old Mr Ross is ill, I take his shopping to his house. A supermarket doesn't do that. | "
"M: Do you work alone? | "
"F: My son helps me on Saturdays. He's a student. He's very good with the computer, but he can't get up early! | "
"M: What's the hardest thing about your job? | "
"F: Holidays. If I close the shop, people can't get their things. So I only take one week in August. | "
"M: Are you going to stop one day? | "
"F: Not soon. Every morning someone tells me a story. I'd miss that too much."),
q=[
Q(None,'Why did Mrs Khan leave her old job?','She wanted to meet and talk to people.',['She did not like getting up very early.','She could not cook well enough.'],'inference','İnsanlarla konuşmak istiyordu: {I always wanted to talk to people}.'),
Q(None,'What does Mrs Khan sell most?','bread',['milk','ice cream'],'detail','İnsanlar süt sanıyor, dondurma yazın: {In fact it\'s bread}.'),
Q(None,'How is her shop different from the supermarket?','She helps customers at home when they are ill.',['Her things are cheaper than the things there.','Her shop stays open later at night.'],'detail','Hasta müşterisinin alışverişini evine götürüyor: {I take his shopping to his house}.'),
Q(None,'What does Mrs Khan say about her son?','He finds it hard to get up early.',['He works in the shop every day.','He is not good with computers.'],'detail','Yalnız cumartesi yardım ediyor, erken kalkamıyor: {he can\'t get up early}.'),
Q(None,'What is the most difficult thing about her job?','It is not easy to go on holiday.',['The big shop takes all her customers.','She has to carry heavy boxes.'],'detail','Dükkanı kapatırsa insanlar alışveriş yapamıyor: {I only take one week in August}.'),
]),
'L4':dict(t='Welcome to Old Town Market',sc=D(
"F: Good morning, and welcome to Old Town Market. I'm Grace, and here's a map for you. The market is open every Friday and Sunday. There are about sixty tables today. The fruit and vegetables are all near the fountain. They're very fresh, because most farmers cut them this morning. If you like cheese, go to the blue tent. You can try it before you buy it. Next to the tent, a man sells honey from his own bees. Clothes and bags are along the long wall. You can pay by card at most tables, but the flower seller only takes cash. There's a cash machine outside the bank. Please bring your own bag, because we don't give plastic ones. And come early! By one o'clock, the best things have gone. The toilets are behind the clock tower."),
notes=[
('There are about ___ tables today.','sixty',E('Bugün yaklaşık altmış tezgah var: {about sixty tables}.'),['sixteen','seventy']),
('Fruit and vegetables are near the ___.','fountain',E('Meyve sebze çeşmenin yanında: {near the fountain}.'),['mountain','factory']),
('Cheese is in the blue ___.','tent',E('Peynir mavi çadırda: {go to the blue tent}.'),['tin','test']),
('Buy ___ from a man with his own bees.','honey',E('Arıcı bal satıyor: {sells honey from his own bees}.'),['money','coffee']),
('The toilets are behind the clock ___.','tower',E('Tuvaletler saat kulesinin arkasında: {behind the clock tower}.'),['towel','tour']),
]),
'L5':dict(t='The last thing I bought',ins='Beş kişi en son satın aldığı şeyi anlatıyor. Her konuşmacı için onu neden aldığını seç.',speakers=[
('F',"I bought some walking boots yesterday. My old ones weren't broken, but water got into them. We're going to the mountains in April, and we'll walk all day. I don't want cold, wet feet.",
 'to get ready for a trip',E('Nisandaki dağ gezisi için: {We\'re going to the mountains in April}.')),
('M',"I got a big plant in a pot. My new office is all white walls and grey desks, with nothing nice to look at. Now there's something green next to my computer, and I smile at it.",
 'to make a room look better',E('Beyaz gri ofise yeşillik: {Now there\'s something green next to my computer}.')),
('F2',"It was a scarf. Our neighbour fed our cat for two weeks while we were away. She didn't want any money, so I looked for something soft and pretty in her favourite colour.",
 'to say thank you to someone',E('Kedilerine bakan komşuya: {Our neighbour fed our cat for two weeks}.')),
('M2',"I bought an alarm clock, an old kind with a bell. My phone can wake me, of course, but then I look at it in bed for an hour. Now my phone stays in the kitchen.",
 'to change a bad habit',E('Yatakta telefona bakmamak için: {I look at it in bed for an hour}.')),
('M3',"I didn't really need another T-shirt. I've got about twenty. But it was only two pounds on the last table at the market, and I couldn't walk past it. I haven't worn it yet.",
 'because it was very cheap',E('İhtiyacı yoktu, iki pound olunca almış: {it was only two pounds}.')),
]),
}
