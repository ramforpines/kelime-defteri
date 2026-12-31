# -*- coding: utf-8 -*-
# A2 Sınav 4: karışık konular
# Odak kelimeleri (core.js, A1/A2; 188):
#   from they can people also see think because very work year day still many never life world
#   great best love home always old high help own during game place school feel team keep family
#   ever city few different however week start already bad water music job later open together
#   black maybe course book talk half often food problem along else friend bit hit close class
#   wait special ask leave watch short low light age red check behind market easy street word
#   field cost town price hear rest space beautiful perfect above happen star inside hour alone
#   sound green eat fast key football dog oil enjoy january lose seven walk door hospital sleep
#   write normal station fair welcome clean train wide beach wear choose drink machine shop
#   weather ride bottom famous bus hill pull adult wild trouble dinner garden boss busy tea
#   sport mountain quarter clothes flat boat terrible expensive exercise restaurant holiday hole
#   quiet journey strange usual bright breakfast customer empty guest noise wet height cake bike
#   loud plastic wheel bread lift chocolate pocket desk flower delicious wooden pound invite
#   furniture exam recipe climb swim stairs vegetable rubbish

def q(sc,qu,right,wrong,tg,e,**kw):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e,**kw)
    if sc:d['sc']=sc
    return d
def l1(n,sc,qu,right,wrong,tg,e):
    # right/wrong: (şık, resim adı)
    return q(sc,qu,right[0],[w[0] for w in wrong],tg,e,im={o:'xa24-n1%s-%s'%(n,f) for o,f in [right]+wrong})

X={'id':'a2-4','lv':'A2','t':'Sınav 4','duzen':2,
'L1':[
l1('a',[('M',"I'd like some hot corn, but I can't see the corn man. Isn't he usually next to the fountain?"),('F',"His fire got wet there. Then he tried a place in front of the post office, but nobody could get in. Look, now he's under the big tree!")],
   'Where is the corn man now?',('under the big tree','tree'),[('next to the fountain','fountain'),('in front of the post office','post')],'detail','Çeşmenin yanında ateşi ıslanmış, postanenin önünde girişi kapatmış: "now he\'s under the big tree".'),
l1('b',[('F2',"Did you take your little brother on the big wheel at the fair?"),('M2',"It was closed because of the wind. I wanted to drive the small cars, but he's only four, and they're for older children. So we rode the wooden horses. I felt a bit silly!")],
   'What did the brothers go on at the fair?',('the wooden horses','horses'),[('the big wheel','wheel'),('the small cars','cars')],'detail','Dönme dolap rüzgar yüzünden kapalı, arabalar büyük çocuklar için: "So we rode the wooden horses".'),
l1('c',[('M',"My aunt has a new flat, and I'd like to take her some roses."),('F',"They'll be dead in a week. What about this little lemon tree?"),('M',"She's never at home, so she'll forget to water it."),('F',"Then take this cactus. It hardly needs any water!"),('M',"Perfect!")],
   'What is the man going to give his aunt?',('a cactus','cactus'),[('some roses','roses'),('a lemon tree','lemon')],'detail','Güller bir haftada solar, limon ağacını sulamayı unutur; kaktüse "Perfect!" diyor.'),
l1('d',[('M',"Did you go bowling with your grandmother again on Saturday?"),('F2',"We wanted to, but it was raining hard, so we stayed at home. We couldn't find her cards. Then she took out the eggs and the chocolate, and we used her old cake recipe. It was delicious!")],
   'What did the girl do with her grandmother on Saturday?',('She made a cake.','cake'),[('She played cards.','cards'),('She went bowling.','bowling')],'inference','Yağmur yüzünden bowlinge gidememişler, kartları da bulamamışlar; yumurta ve çikolatayla tarif yapmışlar: "we used her old cake recipe".'),
l1('e',[('M3',"Did you ask the woman upstairs about the noise?"),('F',"Yes. I thought that she was moving her furniture, but she's hardly got any! She jumps with a rope too, but only in the park. She's learning to dance, and she has to practise every evening.")],
   'What is the woman upstairs doing?',('She is dancing.','dancing'),[('She is moving furniture.','moving'),('She is jumping with a rope.','jumping')],'detail','Neredeyse hiç eşyası yok, ipi de yalnızca parkta atlıyor: "She\'s learning to dance".'),
l1('f',[('F3',"Excuse me, have you still got the star balloon? My son saw it yesterday."),('M',"Sorry, I sold it an hour ago. This big fish is nice."),('F3',"He's already got a fish at home. Oh, look, he's pointing at the elephant. We'll take that one, please.")],
   'Which balloon does the boy get?',('the elephant','elephant'),[('the star','star'),('the fish','fish')],'detail','Yıldız satılmış, balıktan evde var: "he\'s pointing at the elephant. We\'ll take that one".'),
l1('g',[('F',"How was your first day at the gym?"),('M',"It was good. I wanted to lift some weights, but there was no teacher to help me. There was always someone on the exercise bike. So I ran on the machine by the window for half an hour.")],
   'What did the man do at the gym?',('He used the running machine.','running'),[('He used the exercise bike.','cycling'),('He lifted some weights.','lifting')],'detail','Ağırlık için yardım edecek öğretmen yoktu, bisiklet hep doluydu: "I ran on the machine by the window".'),
l1('h',[('F',"Hello, I sent a letter here this morning, and I think I left something."),('F2',"Is it this umbrella?"),('F',"No, I didn't bring one. And I've got my bag. It's my daughter's toy bear."),('F2',"Ah, the bear! He's sitting on my desk. He's been a great help today.")],
   'What did the woman leave at the post office?',('a toy bear','bear'),[('an umbrella','umbrella'),('a bag','bag')],'detail','Şemsiye getirmemiş, çantası yanında: "It\'s my daughter\'s toy bear".'),
],
'L2':[
q([('F',"I'd like to send this to my brother in Canada. His birthday is on Friday."),('M',"Normal post takes ten days. There's a faster way, but it costs forty pounds."),('F',"Forty! No, thank you. I'll sing to him on the phone on Friday, and he can open this later.")],
  'What is the woman going to do?','use the slower and cheaper post',['pay forty pounds for the faster post','give the present to him on Friday'],'inference','Hızlı gönderi pahalı gelmiş, hediye sonra ulaşacak: "he can open this later".'),
q([('F2',"Everyone said that the ghost house at the fair was really scary, so I closed my eyes at the door. Then I opened them. The ghosts were just men in white sheets, and one of them was eating a sandwich! I laughed all the way round.")],
  'How did the woman feel inside the ghost house?','She found it funny.',['She was very afraid.','She was a bit bored.'],'attitude','Hayaletlerden biri sandviç yiyormuş: "I laughed all the way round".'),
q([('M',"We need one more person for our bowling team on Saturday. Are you free?"),('F',"I work on Saturdays now, sorry. But ask my brother Teo. He plays much better than me, and he's always bored at weekends."),('M',"Great! Can you give me his number?")],
  'What does the woman tell the man?','Someone else could play for his team.',['She will change her day at work.','She does not enjoy bowling any more.'],'gist','Kendisi çalışıyor ama kardeşini öneriyor: "ask my brother Teo".'),
q([('F',"Hello, Mr Ferrer. This is Rosalind from the flower shop. Your flowers for Saturday are nearly ready, but we haven't got any yellow ones. I can use white ones, or I can give you some of your money back. Which is better for you? Please call me.")],
  'Why is the woman calling?','to let the customer choose',['to say that the flowers are late','to ask for some more money'],'purpose','İki seçenek sunup hangisini istediğini soruyor: "Which is better for you?".'),
q([('M2',"Welcome to the class, everyone. I can see three new faces today. Please don't try to do everything that the others do. They've come here for years! When you get tired, just sit down and drink some water. Nobody will say anything.")],
  'What does the teacher want the new people to do?','stop for a rest when they need it',['do the same things as the others','bring their own water next time'],'purpose','Yorulunca oturmalarını söylüyor: "When you get tired, just sit down".'),
q([('M',"There's a note by the front door again. Is it about the bikes in the hall?"),('F',"No, everybody keeps them outside now. And the light works again. It's about the door. Somebody never closes it at night, and people on the ground floor are cold.")],
  'What is the note about?','a door that stays open',['bikes that are in the hall','a light that does not work'],'detail','Bisikletler dışarıda, lamba çalışıyor: "Somebody never closes it at night".'),
q([('F3',"How was your evening with the twins? Did they go to bed?"),('M3',"At eight o'clock, like angels! And they ate all their vegetables. But their parents came home at midnight, not at ten. So there were no buses, and I had to walk home.")],
  'What was the problem for the man?','The parents were later than they said.',['The children did not want to sleep.','The children did not eat their dinner.'],'detail','Çocuklar uyumuş, yemeklerini de yemiş; anne baba geç gelmiş: "at midnight, not at ten".'),
q([('M',"Another key like this one? That'll take five minutes. Did you lose yours?"),('F2',"No, it's here in my hand. And my husband has got his too, this time! It's for the woman next door. She waters our plants when we're on holiday.")],
  'Why does the woman need another key?','A neighbour helps them when they are away.',['She cannot find the one that she had.','Her husband has left his at home again.'],'detail','Kendi anahtarı elinde, kocasınınki de yanında: "It\'s for the woman next door".'),
],
'L3':dict(sc=[
('F',"Today on Sea Stories I'm at a small turtle hospital. Kenan, you're a diver, and you help sea turtles. How did it start?"),
('M',"My father had a fishing boat, and I read books about the sea. But I never thought about helping turtles until I was nineteen. I was diving with friends, and I saw one in an old net. It couldn't move. I cut the net, and it swam away."),
('F',"What problems do you see now?"),
('M',"Nets are still a problem, and boats sometimes hit turtles. But that doesn't happen often. Almost every week, though, we find one that is ill because of plastic bags. In the water they look like food."),
('F',"How do you bring a big turtle up?"),
('M',"I never pull it by its legs, and a rope can hurt it. I swim under it and push slowly. Then two friends lift it into the boat."),
('F',"Are you ever afraid?"),
('M',"My mother worries about sharks, but I've never met one here. Dark water is fine, because I've got a good light. But I don't like it when my air is low. So I check it all the time."),
('F',"Which turtle do you remember best?"),
('M',"Pebble! She stayed with us for seven months, and she bit my finger twice. But I'll never forget the day when we took her back to the sea. She turned round and swam next to me for ten minutes. I cried in my mask!"),
('F',"How can our listeners help?"),
('M',"Many people send us money, and that's kind. Some want to dive with me. But the best thing is very easy. When you leave the beach, take your rubbish with you."),
('F',"And what's next for you?"),
('M',"A big hospital in Australia wants me, and my wife says that I should write a book. Maybe one day! This summer, though, I'm going to teach the children in our town about the sea.")],
q=[
q(None,'What first made Kenan want to help sea turtles?','He found one that was in trouble.',['He read some books about the sea.','He saw many from his father\'s boat.'],'inference','Kitaplar ve babasının teknesi de geçiyor ama fikir on dokuz yaşında ağdaki kaplumbağayla başlamış: "It couldn\'t move".'),
q(None,'What is the most usual problem for the turtles that Kenan finds now?','They have eaten something bad for them.',['A boat has hit them near the beach.','They cannot get out of a fishing net.'],'inference','Ağ ve tekne sık değil; neredeyse her hafta plastik torba yüzünden hasta olan var: "they look like food".'),
q(None,'How does Kenan bring a big turtle up to the boat?','He swims below it and pushes it.',['He puts a rope around it and pulls.','He holds its legs and swims up.'],'detail','Bacaklarından çekmiyor, ip zarar verebilir: "I swim under it and push slowly".'),
q(None,'What makes Kenan afraid when he is under the water?','not having enough air to breathe',['seeing a shark come near him','swimming when it is very dark'],'detail','Köpekbalığından annesi korkuyor, karanlık için ışığı var: "I don\'t like it when my air is low".'),
q(None,'What will Kenan always remember about the turtle called Pebble?','She swam beside him before she left.',['She bit him two times on his finger.','She lived at the hospital for months.'],'detail','Üçü de doğru ama unutamadığı şey son gün: "I\'ll never forget the day when we took her back to the sea".'),
q(None,'What does Kenan most want the listeners to do?','leave the beach as clean as they found it',['send some money to the turtle hospital','come to the beach and dive with him'],'inference','Para göndermek de iyi ama "the best thing is very easy": çöpü yanında götürmek.'),
q(None,'What is Kenan going to do this summer?','give lessons to children near his home',['start a new job in a different country','write a book about his life as a diver'],'detail','Avustralya ve kitap "Maybe one day"; bu yaz "I\'m going to teach the children in our town".'),
]),
'L4':dict(title='The first day of a pizza course',sc=[('F2',
"Good evening, and welcome to our pizza course! I'm Carla, and I'll be your teacher. We have five lessons, one every evening from Monday to Friday. Before we begin, please look on your chairs. There's a clean apron there for each of you. Now, a word about clothes. Long trousers are best. Please don't wear shorts in the kitchen, because hot oil can hurt your legs. "
"Our oven is over there. It's very old and very hot. It needs forty minutes to get ready, so on baking days I turn it on before you come. Please don't touch the door. "
"I'm sorry, but tonight we aren't going to eat any pizza! We're going to make the bread part, and that needs time. It'll stay in the fridge until tomorrow. Then we'll put tomatoes and cheese on it. The cheese comes from a farm near here, and it's wonderful. The pizza will be in the oven for only three minutes, so don't walk away! "
"The course costs eighty pounds, and you can pay me after the lesson. If there's any food that you can't eat, please tell me tonight. And here's some good news. When the course is finished, we'll have a party on Sunday. You can bring your family, and you'll cook for them! "
"All right, are you ready? Then let's go and wash our hands, and we can start.")],
notes=[
('There is an apron for each student on the ___.',['chairs'],'"please look on your chairs".',['stairs','shelves']),
('Students must not wear ___ in the kitchen.',['shorts'],'"Please don\'t wear shorts in the kitchen".',['shirts','shoes']),
('The oven needs ___ minutes to get hot.',['forty'],'"It needs forty minutes to get ready".',['fourteen','thirty']),
('The ___ comes from a farm near here.',['cheese'],'"The cheese comes from a farm near here".',['bread','flour']),
('The price of the course is ___ pounds.',['eighty'],'"The course costs eighty pounds".',['eighteen','ninety']),
('There is a party for families on ___.',['Sunday'],'"we\'ll have a party on Sunday".',['Monday','Saturday']),
('Before they start, the students wash their ___.',['hands'],'"let\'s go and wash our hands".',['pans','plants']),
]),
'L5':dict(ins='Beş kişi ilk cep telefonunu anlatıyor. Her konuşmacının telefonu için doğru olan cümleyi seç.',speakers=[
('F',"I got my first phone on my tenth birthday. I really wanted a bike, so I wasn't very excited. But my mum was! She called me on my way to school, at lunch and before football. Dad says that she slept much better after that birthday.",
 'It helped a parent to worry less.','Kendisi bisiklet istiyordu; telefon asıl annesini rahatlatmış: "she slept much better after that birthday".'),
('M',"I worked every weekend for a year, and then I bought a beautiful red phone. My sister wanted to use it, but I said no. The next morning, I went fishing with Dad. It was in my shirt pocket when I looked down at the water. Now the fish have got it!",
 'Its owner had it for a very short time.','Aldığının ertesi sabahı suya düşürmüş: "Now the fish have got it!".'),
('F3',"My brother and I got a phone for New Year. One phone, not two! He had it in the mornings, and I had it after school. When my friends called at the wrong time, he told them terrible jokes. We had that phone for three years, and we had a fight every day.",
 'Two people had to use it.','Sabahları kardeşinde, okuldan sonra kendisinde: "One phone, not two!".'),
('M3',"My uncle gave me his old phone when I was twelve. It was a good one, and it never broke. But it was as big as a shoe! At school it stayed at the bottom of my bag. Once it rang in class, and I said, \"Whose phone is that?\"",
 'Its owner did not want others to see it.','Telefon sağlam ama kocaman; çantanın dibinde saklıyor ve çalınca "Whose phone is that?" diyor.'),
('F2',"My children bought me one when I was sixty-eight. I put it in the kitchen, next to the old radio, and I told them that I would never use it. Then my granddaughter moved to Japan. Now I send her a photo of my breakfast every morning. I even take it to the bathroom!",
 'Someone changed their mind about it.','Hiç kullanmayacağını söylemiş, şimdi elinden bırakmıyor: "I even take it to the bathroom!".'),
]),
'R1':[
q(None,'It is quarter past twelve on Saturday. What can you do here?','buy some stamps for a letter',['send a big box to a friend','come back later this afternoon'],'inference','Cumartesi 12.30\'da kapanıyor, koliler yarım saat önce bitiyor; 12.15\'te yalnızca pul gibi küçük işler olur.',x='HILL STREET POST OFFICE\nMon–Fri  9.00 – 5.30\nSaturday  9.00 – 12.30\nNo boxes in the last 30 minutes, please.\nStamps and letters: until we close',xi='xa24-t1',xk='door',xc="L('M12 8 h56 v32 h-56z M12 8 L40 28 L68 8')"),
q(None,'Two parents and their two children want to ride. What is true?','They pay less if they buy four tickets.',['They pay less for the children\'s tickets.','They pay less if they come after ten.'],'inference','Tek bilet £3, dört bilet birlikte £10; çocuklara ayrı fiyat yok ve 22.00\'de kapanıyor.',x='THE BIG WHEEL\nOpen every day, 2 pm – 10 pm\nOne ticket £3, four tickets £10\nUnder 8? Ride with an adult.\nClosed in strong wind',xi='xa24-t2',xk='stand'),
q(None,'Mrs Aksoy comes on Friday with her son. He is ten. What is true?','She does not pay for his game.',['They can eat while they play.','They must bring special shoes.'],'inference','Cuma günü 12 yaş altı ücretsiz; ayakkabı danışmadan alınıyor, oyun yerinde yemek yok.',x='STAR BOWLING\nAsk for your shoes at the desk.\nNo food or drinks where you play\nFriday is family night:\nunder 12s play free with an adult.',xi='xa24-t3',xk='board',xc="L('M14 26 a14 14 0 1 0 28 0 a14 14 0 1 0 -28 0 M24 20 h1 M30 18 h1 M28 25 h1 M58 40 q-8 -14 0 -24 q-3 -10 3 -12 q6 2 3 12 q8 10 0 24z')"),
q(None,'What should people in the building do?','keep some water for Tuesday morning',['buy bottles of water from Flat 2','stay at home on Tuesday morning'],'purpose','Salı 9-13 arası su yok, önceden şişe doldurulmalı: "Please fill some bottles on Monday".',x='NO WATER ON TUESDAY\nAll flats, from 9 am to 1 pm\nPlease fill some bottles on Monday.\nQuestions? Ring Mr Sezer in Flat 2.',xi='xa24-t4',xk='paper',xc="L('M12 10 h30 q12 0 12 12 v4 h-10 v-4 q0 -2 -4 -2 h-28z M26 10 v-6 M18 4 h16 M49 32 q-6 8 0 9 q6 -1 0 -9')"),
q(None,'Ali left his bag in the sports hall late last night. What should he do?','go to the office and ask for it',['pay one pound to get it back','come back for it after 10 pm'],'inference','22.00\'den sonra kalan çantalar ofise gidiyor; £1 yalnızca dolap için.',x='SPORTS HALL\nClean shoes only. No boots.\nCupboards need a £1 coin.\nYou get your coin back.\nBags here after 10 pm go to the office.',xi='xa24-t5',xk='door',xc="L('M8 16 v12 M14 10 v24 M20 6 v32 M20 22 h40 M60 6 v32 M66 10 v24 M72 16 v12',4)"),
q(None,'What should someone with a bike do here on Sunday morning?','get off and push it along the street',['leave it in the car park at the school','ride slowly past the market tables'],'inference','Pazar 6-16 arası bisikletle geçilir ama binilmez: "please get off and walk". Okulun arkası arabalar için.',x='MARKET STREET\nNo cars on Sundays, 6 am – 4 pm\nFree car park behind the school\nBikes: please get off and walk.',xi='xa24-t6',xk='post',xc="L('M8 30 a11 11 0 1 0 22 0 a11 11 0 1 0 -22 0 M50 30 a11 11 0 1 0 22 0 a11 11 0 1 0 -22 0 M19 30 L30 12 H52 L61 30 M30 12 L42 30 L52 12 M19 30 H42 M52 12 L50 5 h8 M26 12 h9')"),
q(None,'Ece has only four pounds. How can she buy some of these flowers?','by coming here in the evening',['by taking some smaller flowers','by asking for a lower price'],'inference','Hepsi £6 ama 18.00\'den sonra yarı fiyat, yani £3.',x='FLOWERS TO GO\nAll flowers in this fridge: £6\nTake them out and pay at the desk.\nHalf price after 6 pm\nPlease close the door.',xi='xa24-t7',xk='fridge'),
],
'R2':dict(title='The long journey of the potato',p=[
 'The potato comes from the high mountains of South America. People there started to (1) ______ potatoes thousands of years ago. The nights were very cold, so they left some potatoes outside to freeze. Then they dried them in the sun. In this way, they could (2) ______ them for years.',
 'In the 1500s, Spanish ships (3) ______ the first potatoes to Europe. At first, many people were (4) ______ of this strange vegetable from under the ground. They thought that it could (5) ______ them ill.',
 'In France, a man called Parmentier wanted to change this. There is a famous story about him. People say that he had a field of potatoes near Paris, and soldiers stood around it (6) ______ the day. "These plants must be very special!" people thought. At night, when there were no soldiers, they came and (7) ______ the potatoes. That was just what Parmentier wanted!',
 'Today the potato is one of the (8) ______ important foods in the world. It is cheap, and you can cook it (9) ______ many different ways.'],
 gaps=[
 dict(right='grow',wrong=['build','become','rise'],tg=['vocab'],e='Bitki yetiştirmek: "grow potatoes". "rise" nesne almaz.'),
 dict(right='keep',wrong=['stay','wait','spend'],tg=['vocab'],e='Yiyeceği saklamak: "keep them for years". "stay" ve "wait" nesne almaz.'),
 dict(right='brought',wrong=['bring','brings','bringing'],tg=['past-simple'],e='"In the 1500s" bitmiş bir zaman olduğu için geçmiş zaman: "brought".'),
 dict(right='afraid',wrong=['worried','interested','angry'],tg=['collocation'],e='Kalıp "afraid of". Diğerleri "about", "in", "with" ister.'),
 dict(right='make',wrong=['do','give','put'],tg=['collocation'],e='Birini hasta etmek: "make someone ill".'),
 dict(right='during',wrong=['while','between','until'],tg=['vocab'],e='Gündüz boyunca: "during the day". "while" arkasından cümle ister; "until the day" anlam vermez.'),
 dict(right='stole',wrong=['robbed','lost','missed'],tg=['vocab'],e='Bir şeyi çalmak "steal"; "rob" soyulan kişi ya da yer için kullanılır.'),
 dict(right='most',wrong=['more','much','very'],tg=['comparatives-superlatives'],e='"one of the most important": en üstünlük yapısı.'),
 dict(right='in',wrong=['with','by','on'],tg=['collocation'],e='Kalıp "in many different ways".'),
]),
'R3':dict(title='A day on bus number nine',p=[
 "My mum drives a bus. Last Friday my school was closed and Dad was away, so I had to go to work with her. I wasn't happy about it. I wanted to stay in bed and play computer games.",
 'We left home at five. It was dark, and our street was very quiet. At the bus station, the other drivers gave me a hot chocolate and called me "the new boss". After that, the day looked a little better.',
 'I sat behind Mum all morning. I always thought that her job was easy: you sit down and you drive. But she did a hundred things. She helped a man with a wheelchair, told a tourist where to get off and waited for a girl who was running. "She has an exam today," Mum said. She even knew the name of the girl\'s dog.',
 'At noon an old man got on with a big bag. He wasn\'t going anywhere. Every Friday he rides around the town for an hour, because his house is too quiet. He gave Mum some apples from his garden and told me, "Your mother is the best part of my week." I didn\'t know what to say, but I sat up very straight.',
 'In the afternoon it rained, and there were cars everywhere. One man shouted at Mum because we were late. She just smiled. "He isn\'t angry with me," she told me later. "He\'s angry with the rain."',
 'That evening I was so tired that I fell asleep at dinner. I still love computer games. But now, when I get off a bus, I always say thank you to the driver.'],
 q=[
 dict(q='Why did the writer go to work with his mother?',right='He could not stay at home alone.',wrong=['He wanted to see her new bus.','His school asked him to do it.','His computer was not working.'],tg=['inference'],e='Okul kapalı, babası evde değil: "Dad was away, so I had to go to work with her".'),
 dict(q='How did the writer feel after he met the other drivers?',right='happier than before',wrong=['more tired than before','afraid of the dark station','bored with their jokes'],tg=['attitude'],e='Sıcak çikolata ve şakadan sonra: "the day looked a little better".'),
 dict(q='What did the writer learn in the morning?',right="His mother's job was not simple.",wrong=['Bus drivers sit down all day.','Tourists often miss their stop.','Drivers must never wait for people.'],tg=['gist'],e='Kolay sandığı işte annesi yüz ayrı şey yapmış: "she did a hundred things".'),
 dict(q='Why did Mum wait for the girl?',right='It was an important day for her.',wrong=['She was a friend of the writer.','She was with a man in a wheelchair.','She had her dog with her.'],tg=['detail'],e='Kızın sınavı var: "She has an exam today".'),
 dict(q='Why does the old man take the bus on Fridays?',right='He does not like being alone at home.',wrong=['He sells his apples in the town.','He visits a friend every week.','He goes to work in a garden.'],tg=['inference'],e='Bir yere gitmiyor, evi çok sessiz: "his house is too quiet".'),
 dict(q='How did the writer feel when the old man talked about his mother?',right='proud of her',wrong=['angry with him','sorry for her','afraid of him'],tg=['inference'],e='Annesi övülünce dik oturmuş, yani gurur duymuş: "I sat up very straight".'),
 dict(q='What did Mum think about the man who shouted?',right='He was really angry about the weather.',wrong=['He was right to be angry with her.','He did not know where to get off.','He wanted to be the driver himself.'],tg=['detail'],e='Annesi bunu kendi üstüne almamış: "He\'s angry with the rain".'),
]),
'R4':[
 dict(ins='Üç kişi ya da grubun her biri için en uygun doğum günü yerini bul. Bir yer fazladır.',people=[
  ('The Yalman family: Their son will be six in January, and he wants to invite twenty friends. The children need a place where they can run and play inside. The parents do not want to make any food.','Jungle Room','Kapalı ve sıcak salon, 25 kişilik yer, yemeği aşçı yapıyor: {X}. Rocket Park açık havada ve ocakta kapalı.'),
  ('Bora and his friends: Bora will be sixteen, and he and five friends want to do a sport together. They are free only in the evening. Nobody can pay more than ten pounds, and Bora\'s sister is making a cake.','Strike Club','Akşam açık, bilet £8 ve kendi pastanı getirebiliyorsun: {X}. Rocket Park 17.00\'de kapanıyor.'),
  ('Mrs Alves: She will be eighty, and ten people from her family are coming. They want to eat lunch and talk in a quiet place. She cannot climb stairs, and she loves looking at the water.','Lake House','Müzik yok, giriş katı, göl manzarası ve öğle yemeği: {X}. Strike Club gürültülü ve yalnızca akşam açık.')],
  texts=[
  ('Jungle Room','Children from three to nine can climb, jump and play in our big warm hall. There is space for twenty-five guests. Our cook makes pizza and a birthday cake, so please do not bring your own food. Parents can sit down and have a coffee. Parties are on Saturdays and Sundays from eleven to two. The price is £12 for each child.'),
  ('Strike Club','Play in two teams on our eight bowling lanes, and dance to loud music after the game! A party ticket costs £8 for two hours, with shoes and one cold drink. We do not make food, but you can bring a cake, and we will give you plates. We are open from six to eleven every evening. All players must be over twelve.'),
  ('Lake House','Enjoy a slow lunch by our big windows and watch the boats go past. The restaurant is on the ground floor, and you can park next to the door. We never play music, so you can hear your friends. We have tables for up to fifteen people from twelve to four. Our cook will make a cake for the birthday guest.'),
  ('Rocket Park','Have your party under the trees! Our park has a climbing wall, a football field and a small train for children of all ages. There are thirty places at the picnic tables. We can bring you hot food, or you can bring your own cake. Tickets cost £9. The park is open from April to October, from ten to five.')]),
 dict(ins='Üç kişi ya da grubun her biri için en uygun ikinci el bisikleti bul. Bir ilan fazladır.',people=[
  ('Nadir: Nadir starts work at six in the morning, so he always rides in the dark. He can pay up to £100. He is not good with his hands, so he wants a bike that he can use at once.','Good Old Friend','Işıkları güçlü, £85 ve lastikleri yeni, hemen binilir: {X}. Small but Fast\'in arka tekerleği değişmeli.'),
  ('The Weber family: Their daughter is eight, and she grows very fast. They want a bike that she can use for a few years. They would also like a helmet. They can only go and see bikes at the weekend.','Red Rocket','Selesi yükseliyor, kask hediye ve hafta sonu görülebiliyor: {X}. Small but Fast yalnızca hafta içi gösteriliyor.'),
  ('Two sisters: Pelin and Selma are the same height, and they want to ride in the hills together. They need two strong bikes. They have no car, so somebody must bring the bikes to their house.','Ready for Mud','Aynı boyda iki sağlam dağ bisikleti ve ücretsiz teslim: {X}. Diğer ilanlarda tek bisiklet var.')],
  texts=[
  ('Good Old Friend','I rode this black bike to my office for six years, and it never broke! It has strong lights at the front and the back, and a basket for your bag. I put new tyres on it last week, so you can ride it home today. It costs £85. Call me any evening after seven. I live near the hospital.'),
  ('Red Rocket','My son rode this bike from the age of seven to eleven, and now it is too small for him. You can move the seat up when your child grows. It has got new brakes and a bell. I will give you his blue helmet too. The price is £35. Come and try it in our garden on Saturday or Sunday.'),
  ('Ready for Mud','We are selling our two mountain bikes together, because we have a new baby and no time! They are the same size, and their wide wheels are good on stones and wet paths. They have no lights. We want £180 for both. We have a big car, so we can bring them to your door. You do not pay for that.'),
  ('Small but Fast','This green bike is good for small adults and for children over eight, because the seat goes up and down. It has bright new lights, and it is great for the city. The back wheel is broken, but any bike shop can change it. I want £60 for it. You can see it from Monday to Friday, after five o\'clock.')]),
],
'R5':dict(title='The visitor under the roof',parts=[
 dict(p=["One cold Monday in November, Class 4 walked into the sports hall for their lesson. They were putting on their shoes when they heard a soft noise above their heads. (1) ______ They belonged to an owl. It was sitting just under the roof! Their teacher, Mr Bakker, told the children to leave the hall slowly and quietly. (2) ______ Outside the door, however, they all started to talk at the same time. Was it ill? Was it hungry? How did it get in? Mr Bakker found the answer to the last question very quickly. (3) ______ The wind probably broke it on Sunday night, and nobody saw it. He took out his phone and called Greta, a woman who works with wild birds. \"Don't give it any bread, and please don't go near it,\" she said. \"I'll be there this afternoon.\""],
  gaps=[("Everybody looked up and saw two big yellow eyes.",'Ses "above their heads" geliyor, o yüzden yukarı bakıyorlar; ardından "They belonged to an owl" bu gözleri gösterir.'),
        ("They did what he asked, and nobody said a word.",'"he" Mr Bakker\'dır; sonraki "however, they all started to talk" bu sessizlikle karşıtlık kurar.'),
        ("There was a hole in a small window near the roof.",'"How did it get in?" sorusunun cevabı; sonraki "broke it" bu pencereyi gösterir.')],
  extra="It was the smallest bird in the whole town."),
 dict(p=["Greta arrived at two o'clock with long gloves and a big box. She climbed up to the roof and looked at the owl for a long time. (1) ______ \"Owls sleep in the day and fly at night,\" she explained. \"So we'll just wait.\" That evening, Mr Bakker opened the big doors of the hall and turned off all the lights. (2) ______ They sat there with a cup of tea and watched the doors. At ten past seven, something flew over their heads without a sound. The next day the children were happy, but also a little sad. They made a wooden box for the owl and put it in the tallest tree behind the school. (3) ______ Then, one morning in April, a girl called Ilse heard a soft noise in the tree. She looked up. There were two big yellow eyes in the box, and next to them, four small ones!"],
  gaps=[("Luckily, it was not hurt, only very tired.",'"it" Greta\'nın baktığı baykuştur; ardından beklemenin yeterli olduğunu söylüyor.'),
        ("Then he and Greta sat down on the wall outside.",'"he" Mr Bakker\'dır; sonraki "They sat there" duvarı gösterir.'),
        ("All winter, this little house stayed empty.",'"this little house" ağaçtaki kutudur; "Then, one morning in April" kıştan sonrasını anlatır.')],
  extra="She did not want to pay for the food, however.")]),
'S':dict(intro="Hello, my name is Umut and I come from Mersin, a warm city by the sea in the south of Turkey. I am twenty years old, and I am studying to be a cook. I live with my parents and my little sister. On Saturdays, I go shopping with my father, because he knows how to choose good fruit and fish. In my free time, I like swimming and playing basketball with my friends. I also watch cooking programmes in English, and I learn a lot of new words from them. In the future, I want to open a small restaurant near the beach. I would like to cook my grandmother's food for people from different countries.",
 pics=[('xa24-s-1','Bir kadın açık pazarda tezgahtan sebze alıyor, satıcı ona torba uzatıyor.','A woman buying vegetables from a seller at an outdoor market.'),
       ('xa24-s-2','Bir adam büyük bir markette alışveriş arabasıyla rafların arasında yürüyor.','A man pushing a shopping trolley between the shelves of a big supermarket.')],
 pic_q='Look at the two pictures. Say what you can see. Then say where you would prefer to go shopping, and why.',
 pic_model="In the first picture, a woman is buying vegetables at a market. The market is outside, and the seller is giving her a bag. They are smiling at each other. In the second picture, a man is in a big supermarket. He is pushing a trolley and looking at the shelves. He is alone. Both pictures show people who are shopping for food, but only the woman is talking to someone. I would prefer to go to the market because the fruit is fresh and I like talking to the sellers. When I am busy, however, I go to the supermarket because I can find everything in one place.",
 op_q='Do you think it is better to buy things in shops or online? Why?',
 gq=['What do you usually buy online?','What is good about going to a real shop?','Have you ever had a problem with something that you bought?'],
 op_model="In my opinion, it depends on what you need. I like buying books online because it is easy and often cheaper. On the other hand, I never buy shoes online. Last year I bought some, and they were too small, so I had to send them back. In a real shop, you can try things on and ask questions. It is also nice to go out with a friend. To sum up, I buy simple things online, but I go to a shop for clothes and food. That is why I think we need both."),
}
