# -*- coding: utf-8 -*-
# A2 Sınav 5: karışık konular
# Odak kelimeleri (core.js, A1/A2; 186):
#   from they can people also see think because very work year day still many never life world
#   great best love home always old high help own during game place school end feel keep family
#   real few different however week start already bad water music job later open together black
#   face course book talk half often food problem along friend bit hit close class wait ask
#   leave watch short light red reason fun behind plan street meet word march across month field
#   cost board town hear rest space beautiful perfect above hold inside hour middle july alone
#   sound stand green step eat fast key football stage dog oil january lose seven walk door
#   hospital listen sleep visit ball write station welcome sale sell clean train none beach wear
#   choose trip drink doctor shop weather library ride glass partner bus metal village hill wood
#   dinner cat garden patient boss busy medicine quarter clothes flat terrible expensive
#   comfortable laugh leg quiet strange meat usual bright empty fruit noise concert plate wet
#   cake loud bread lift tower chocolate meal thin gate desk flower repair nowhere arrive grass
#   wooden exam duck

def q(sc,qu,right,wrong,tg,e,**kw):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e,**kw)
    if sc:d['sc']=sc
    return d
def l1(n,sc,qu,right,wrong,tg,e):
    # right/wrong: (şık, resim adı)
    return q(sc,qu,right[0],[w[0] for w in wrong],tg,e,im={o:'xa25-n1%s-%s'%(n,f) for o,f in [right]+wrong})

X={'id':'a2-5','lv':'A2','t':'Sınav 5','duzen':2,
'L1':[
l1('a',[('F',"Good morning, Class 3. I know you all want to see our new hamster! I didn't put him by the door, because it's too noisy there. And the window is too hot for him. So his little house is in front of the board.")],
   "Where is the hamster's house?",('in front of the board','board'),[('by the door','door'),('by the window','window')],'detail','Kapının yanı gürültülü, pencere fazla sıcak: "his little house is in front of the board".'),
l1('b',[('M',"Hello again! Is this cream for your father?"),('F',"No, he's much better now, thank you. And the baby's fine too. It's for our dog! He walked on some glass in the park, and now his foot hurts. The vet told me to buy this.")],
   'Who is the woman buying the cream for?',('her dog','dog'),[('her father','father'),('her baby','baby')],'detail','Babası iyileşmiş, bebek de iyi: "It\'s for our dog!".'),
l1('c',[('M3',"Is it true that your train stopped in the snow for three hours? Did you walk to the next station?"),('F3',"No, it was too cold outside. We wanted to eat, but there was no food left. Then a man took out his guitar, and everybody danced between the seats!")],
   'What did the people do when the train stopped?',('They danced on the train.','dance'),[('They walked in the snow.','walk'),('They ate a meal together.','eat')],'detail','Dışarısı çok soğuktu, yiyecek de kalmamıştı: "everybody danced between the seats".'),
l1('d',[('F',"Are you playing the piano in the school concert?"),('M2',"No, Lotta's doing that. I asked for the big drum, but the teacher says I'm too loud already! So she gave me the trumpet. It's much louder than a drum, but I didn't tell her.")],
   'What is the boy going to play in the concert?',('the trumpet','trumpet'),[('the piano','piano'),('the drum','drum')],'detail','Piyanoyu Lotta çalıyor, davulu öğretmen vermemiş: "she gave me the trumpet".'),
l1('e',[('M',"What about these high shoes for the wedding? They're beautiful."),('F2',"They are, but the party's on a beach, and I'd fall over in the sand. And it's too hot to wear my long boots. I'll take these open ones with the flower on top.")],
   'Which shoes is the woman going to wear to the wedding?',('open shoes with a flower','open'),[('shoes with high heels','high'),('long boots','boots')],'detail','Yüksek topuklu kumda olmaz, çizme de sıcak tutar: "I\'ll take these open ones with the flower on top".'),
l1('f',[('F',"Was your son afraid of the shark at the aquarium?"),('M',"It was asleep, so he was a bit bored! He wanted to hold a crab too, but he's too small. Then he found the octopus. It put one long arm on the glass, and he didn't want to go home.")],
   'What did the boy like best at the aquarium?',('the octopus','octopus'),[('the shark','shark'),('the crab','crab')],'inference','Köpekbalığı uyuyordu, yengeci tutmasına izin yoktu; ahtapotu bulunca "he didn\'t want to go home".'),
l1('g',[('M2',"How did you all go down the snowy hill? On your skis?"),('F2',"They're too small for us now. And Dad broke the sledge last winter. But our new fridge came in a very big box. All three of us sat in it, and we went down really fast!")],
   'How did the children go down the hill?',('in a big box','box'),[('on skis','skis'),('on a sledge','sledge')],'detail','Kayaklar küçük, kızak kırık: "our new fridge came in a very big box. All three of us sat in it".'),
l1('h',[('M',"It's so quiet in here! Are the children asleep?"),('F3',"Nobody wanted to sleep today. And they can't paint, because we haven't got any paper. So I gave them all my empty milk boxes, and now they're building a tower. Shh! Don't open the door too fast.")],
   'What are the children doing at the moment?',('building a tower','tower'),[('sleeping','sleep'),('painting','paint')],'detail','Kimse uyumak istememiş, resim için kağıt yok: "now they\'re building a tower".'),
],
'L2':[
q([('F',"Take one of these in the morning and one at night, always after food."),('M',"Thank you. I'm going to drive to the airport this evening. Is that all right?"),('F',"Mm, I wouldn't. They make some people very sleepy. Can you go by bus?")],
  'What is the woman telling the man?','He should not go by car tonight.',['He should take them before he eats.','He should try to sleep on the bus.'],'purpose','İlaç uyku getirebilir, bu yüzden otobüsü öneriyor: "They make some people very sleepy".'),
q([('M',"Excuse me, I think you're in my seat. I've got number fourteen, by the window."),('F2',"I've got fourteen too! Look. Oh, wait, is this the front half of the train? My ticket says that I'm in the back half. I'm so sorry!")],
  'What did the woman do wrong?','She sat in the wrong part of the train.',['She got on a train to the wrong town.','She read the wrong number on her ticket.'],'detail','Numara doğru ama bileti trenin arka yarısı için: "I\'m in the back half".'),
q([('M2',"I made your chocolate cake, but it's as flat as a plate!"),('F',"Did you forget the eggs?"),('M2',"No, I used all four. And I took it out after forty minutes, just like you said. I looked at it every five minutes too."),('F',"With the oven door open? Ah, that's why!")],
  'Why is the cake flat?','The man opened the oven too often.',['The man forgot to use any eggs.','The man took the cake out too late.'],'inference','Yumurta da süre de doğru; her beş dakikada bir kapağı açmış: "With the oven door open? Ah, that\'s why!".'),
q([('F',"Good evening, everyone. I'm afraid our singer, Miss Bellini, is ill and can't sing tonight. But please don't go home. Her sister is here, and she's going to play the piano for you at eight, as planned. If you'd like your money back, please come to the desk.")],
  'What is true about the concert tonight?','There will be music but no singer.',['It will start later than planned.','It will be free for everybody.'],'detail','Şarkıcı hasta ama kız kardeşi piyano çalacak: "she\'s going to play the piano for you".'),
q([('F3',"Are those your new shoes? They look great."),('M',"Thanks. They're very comfortable too. But listen! They make this terrible sound with every step. I came back from lunch late today, and my boss heard me from the other side of the building.")],
  "What is the problem with the man's shoes?",'They are too noisy.',['They hurt his feet.','They look strange.'],'inference','Güzel ve rahatlar ama her adımda ses çıkarıyorlar: "my boss heard me from the other side of the building".'),
q([('F2',"I run in the park most mornings, but I don't really like running. There's an old man there with three little dogs, and we always stop and talk for five minutes. He tells me about his life on ships. On the days when I stay in bed, I miss his stories.")],
  'Why does the woman go to the park?','She enjoys talking to someone there.',['She likes to run before work.','She has to walk her three dogs.'],'inference','Koşmayı pek sevmiyor, köpekler de yaşlı adamın: "I miss his stories".'),
q([('M3',"My car's under a metre of snow, and my exam starts at ten!"),('F',"There are no buses, and we can't clean the car in time. But the school's only two kilometres away, and we've both got good boots. Come on! I can ask you some questions on the way.")],
  'What does the woman want to do?','go to the school on foot',['get the snow off the car','wait for the next bus'],'inference','Otobüs yok, arabayı temizlemeye zaman yok; çizmeleri var: "we\'ve both got good boots. Come on!".'),
q([('F',"Hello, Mr Ito. It's Sunflower Nursery. Don't worry, your daughter's fine. It's time for lunch, but she's sitting under a tree in the garden, and she won't come in. She says that she'll only listen to you. Could you talk to her on the phone for a minute?")],
  'Why is the woman calling?','to ask the father for some help',['to say that the child is ill','to ask what the child eats'],'purpose','Çocuk iyi ama içeri girmiyor; babasının konuşmasını istiyor: "Could you talk to her on the phone".'),
],
'L3':dict(sc=[
('M',"Today I'm in a very small hospital. The patients are all dolls and toy bears! Vesna, you're seventy-eight. When did you start?"),
('F2',"Only nine years ago! I was a cook all my life, and later I made clothes for my grandchildren. One day, our neighbour's little girl knocked on my door. The dog had her doll's arm in its mouth, and she was crying. I couldn't say no. That was my first patient."),
('M',"What do most of your patients need?"),
('F2',"Some have only one eye, and some lose a leg. I see that every month or two. But hair! Children love playing hairdressers with real scissors. I make new hair nearly every day."),
('M',"What do you do first with a new patient?"),
('F2',"Well, I don't wash it, and I don't look for the problem. I ask, \"What's its name? Where does it sleep?\" I write everything in my big book."),
('M',"Do you make mistakes?"),
('F2',"Oh yes. A boy brought me a very old bear with one ear. I made him a beautiful new ear, and I washed him too. But the boy looked at him and said, \"That isn't my bear.\" So I took the ear off again!"),
('M',"Do adults come here too?"),
('F2',"More than children! A few sell old dolls, and one or two have hundreds at home. But most just want to hold something from when they were small. One man of ninety sleeps with his bear again."),
('M',"Is it expensive?"),
('F2',"My son thinks that I should ask everybody for twenty pounds. Some people bring me a cake. But children only have to draw their doll for me. Look at my walls!"),
('M',"Will you stop one day?"),
('F2',"My daughter wants me to close the shop and live near the sea. But that little girl is eighteen now, and I'm teaching her everything. When she's ready, she can have my key. Not before!")],
q=[
q(None,'Why did Vesna start to repair dolls?','A child came and asked her for help.',['She wanted to make clothes for them.','She was tired of her job as a cook.'],'inference','Aşçılık ve torunlarına diktiği kıyafetler de geçiyor ama başlangıç kapıyı çalan ağlayan kız: "I couldn\'t say no".'),
q(None,'What does Vesna have to do most often for the dolls?','give them some new hair',['put in one of their eyes','repair one of their legs'],'detail','Göz ve bacak ayda bir iki; "I make new hair nearly every day".'),
q(None,'What does Vesna do first when somebody brings her a doll?','She asks questions about its life.',['She washes it with great care.','She tries to find the problem.'],'inference','Yıkamıyor, sorunu da aramıyor; adını ve nerede uyuduğunu soruyor: "Where does it sleep?".'),
q(None,'Why was the boy not happy when he saw his bear again?','It did not look the same as before.',['It still had only one of its ears.','It was still dirty when he got it.'],'inference','Yeni kulak takılmış ve yıkanmış; çocuk tanımamış: "That isn\'t my bear".'),
q(None,'Why do most adults bring their old toys to Vesna?','They want to keep something from their childhood.',['They want to sell them for more money.','They want to have hundreds of them.'],'inference','Satanlar ve biriktirenler az; çoğu "something from when they were small" istiyor.'),
q(None,'What do children have to give Vesna for her work?','a picture that they have made',['a cake that they have baked','a little of their own money'],'detail','Yirmi pound oğlunun fikri, keki bazıları getiriyor: "children only have to draw their doll for me".'),
q(None,"What is Vesna's plan for the future?",'to work until a younger person is ready',['to close the shop and move to the sea','to teach her own daughter how to do it'],'inference','Deniz kenarını kızı istiyor; komşunun kızına öğretiyor: "When she\'s ready, she can have my key".'),
]),
'L4':dict(title='A night walk at the zoo',sc=[('M',
"Good evening, everyone, and welcome to our night walk. I'm Femi, and I work with the animals here. The zoo is very different after dark, because many of our animals only wake up now. Our walk takes seventy minutes, and we'll come back to this gate at the end. "
"First, please turn off your phones. Bright light is bad for the animals' eyes. I'm going to give each of you a small red lamp. Red light doesn't worry most of them. Please walk slowly, and don't run. "
"We'll start with the bats. They're having their dinner at the moment. Everybody thinks that bats are scary, but ours only eat fruit, and they love soft pears. "
"Then we'll go to the wolves. They live behind the hill, so you won't see them at first. But stop and listen! Some nights they sing to each other, and it's a beautiful sound. "
"After that, we'll have a rest. There's a small café next to the lake, and you can have a hot chocolate there. "
"Our last visit is to the kangaroos. We've got a baby kangaroo! She was born in June, but she stayed in her mother's bag for a long time. Now she sometimes jumps out and looks at visitors. "
"It's going to get cold later. If you haven't got a warm coat, take a blanket from the box over there. Has everybody got a lamp? Good. Then please follow me, and be as quiet as a cat!")],
notes=[
('The walk takes ___ minutes.',['seventy'],'"Our walk takes seventy minutes".',['seventeen','sixty']),
('Each visitor gets a small red ___.',['lamp'],'"I\'m going to give each of you a small red lamp".',['map','cap']),
('The bats like to eat soft ___.',['pears'],'"they love soft pears".',['bread','berries']),
('The wolves live behind the ___.',['hill'],'"They live behind the hill".',['hall','mill']),
('Visitors can have a hot drink next to the ___.',['lake'],'"There\'s a small café next to the lake".',['gate','cage']),
('The baby kangaroo was born in ___.',['June'],'"She was born in June".',['July','January']),
('People who are cold can take a blanket from the ___.',['box'],'"take a blanket from the box over there".',['shop','bus']),
]),
'L5':dict(ins='Beş kişi ailesiyle yeni taşındığı evi anlatıyor. Her konuşmacının yeni evi için doğru olan cümleyi seç.',speakers=[
('F',"Our new flat is smaller than the old one, and we live on the fifth floor. The lift never works! But on our first evening, a man from the second floor carried our bags, and his wife brought us soup. Last week, nine of us watched the football together. I never want to leave.",
 'The best thing about it is the neighbours.','Daire küçük, asansör bozuk ama çantalarını taşıyan ve çorba getiren komşular var: "nine of us watched the football together".'),
('M2',"The new house has got everything: a big kitchen, a garden and a room for each of us. My parents are really happy, and I tell them that I am too. But every night I listen for the trains. They went past my old window, and it's hard to sleep without them.",
 'Someone still thinks about the old home.','Yeni ev güzel ama eski penceresinin önünden geçen trenleri arıyor: "it\'s hard to sleep without them".'),
('F3',"Our windows are beautiful, and we can see the whole town from them. All my friends want to visit us, but I ask them to wait. We cook in the living room, and we wash at my aunt's flat. Dad says that the bathroom will be ready before summer. He said that last year too!",
 'There is still a lot of work to do there.','Mutfak ve banyo hazır değil: "Dad says that the bathroom will be ready before summer".'),
('M',"It's lovely and quiet here, and the rooms are big. In our old street, there was always a car under my window. But I get up at half past five now, because the school bus takes an hour. And last Sunday we forgot to buy milk. Dad drove for forty minutes to get it!",
 'It is a long way from everything.','Okul otobüsü bir saat, süt almak kırk dakika sürüyor: "Dad drove for forty minutes to get it".'),
('F2',"When Mum showed me the photos, I cried. The walls were brown, and the windows were tiny. I said, \"I'm going to live with Grandma!\" Then we painted my room yellow. The sun comes in every morning, right onto my bed. Now my friends always want to meet at my place, and so do I.",
 'It is better than someone expected.','Fotoğrafları görünce ağlamış, şimdi odasını seviyor: "my friends always want to meet at my place, and so do I".'),
]),
'R1':[
q(None,'It is midnight, and the door is closed. Who can get help here?','a man with a letter from his doctor',['a man who would like to see a doctor','a woman who needs to buy shampoo'],'inference','Gece zil çalınır ama yalnızca doktor kağıdıyla ilaç verilir: "only with a doctor\'s letter".',x='PARK ROAD PHARMACY\nMonday to Saturday, 9 am – 7 pm\nAt night: please ring the bell.\nNight medicine only with a doctor\'s letter',xi='xa25-t1',xk='door',xc="L('M34 2 h12 v10 h10 v12 h-10 v10 h-12 v-10 h-10 v-12 h10z')"),
q(None,'The Rahmani family arrive at the aquarium at ten on Monday. What is true?','They can see this in the afternoon.',['They have to buy one more ticket.','They have to wait for one hour.'],'inference','Pazartesi 11.00 yok, yalnızca 15.00 var; ayrı bilet gerekmiyor.',x='WATCH THE SHARKS EAT!\nEvery day at 11.00 and 3.00\nMondays: 3.00 only\nFree with your aquarium ticket\nPlease do not hit the glass.',xi='xa25-t2',xk='board',xc="L('M4 34 q9 -7 18 0 t18 0 t18 0 t18 0 M26 29 Q30 8 52 4 Q44 16 52 29')"),
q(None,'Gizem gets here at quarter to eight. What must she do?','stay outside until there is a break',['leave her bottle of water outside','buy a ticket for another evening'],'inference','Müzik 19.30\'da başlıyor, geç kalan ilk arayı bekler; su serbest.',x='CONCERT TONIGHT\nDoors open at 7.00.\nThe music starts at 7.30.\nLate? Please wait for the first break.\nYou can only take water inside.',xi='xa25-t3',xk='stand'),
q(None,'A man buys two pairs of shoes for himself. What is true?','He pays for only one of the pairs.',['He can bring them back after three weeks.','He pays less if he buys three pairs.'],'inference','İki çift alana ucuz olan bedava, yani yalnızca pahalı çiftin parasını verir.',x='BIG SHOE SALE\nTake two pairs. The cheaper pair is free!\nChildren\'s shoes are not in the sale.\nWrong size? Bring them back in 14 days.',xi='xa25-t4',xk='door',xc="L('M14 14 q8 6 18 2 q8 12 26 14 q10 2 10 10 h-54z M14 34 h54 M36 20 l-4 5 M42 24 l-4 5')"),
q(None,'It is raining on Wednesday morning. What should parents do?','pack a lunch for their child on Thursday',['give their child an umbrella for the park','bring their child to school a little later'],'inference','Yağmurda gezi perşembeye kalıyor, öğle yemeği o gün gerekli: "Rain? We will go on Thursday".',x='SUNFLOWER NURSERY\nTrip to the park this Wednesday\nChildren need a hat and a packed lunch.\nBe here before 9.15.\nRain? We will go on Thursday.',xi='xa25-t5',xk='paper',xc="L('M12 26 q28 -34 56 0 q-7 -6 -14 0 q-7 -6 -14 0 q-7 -6 -14 0 q-7 -6 -14 0 M40 26 v12 q0 5 -6 4')"),
q(None,'What can visitors do at the pond in May?','buy something for the ducks to eat',['give their old bread to the ducks','let their dogs run near the water'],'inference','Ekmek yasak ama kafede yem satılıyor; marttan temmuza kadar köpek yanında tutulmalı.',x='DUCK POND\nNo bread for the ducks, please.\nDuck food: 50p at the café\nMarch to July: keep your dog close.\nWe close the gate when it gets dark.',xi='xa25-t6',xk='post',xc="L('M14 30 q4 -12 18 -10 q12 4 16 -4 q-4 -12 8 -12 q10 2 6 12 q6 20 -18 22 q-26 2 -30 -8z M62 10 l9 3 l-9 3')"),
q(None,'Emil is forty and is travelling alone. What should he do?','sit in another part of the train',['put his bag down next to the doors','play a game at one of the tables'],'inference','Bu bölüm çocuklu aileler için; çocuksuz yetişkin 1-5\'e gitmeli.',x='FAMILY CARRIAGE\nGames tables in the middle\nLeave baby chairs next to the doors.\nNo children with you?\nPlease use carriages 1 to 5.',xi='xa25-t7',xk='train'),
],
'R2':dict(title='From sun to rain: the umbrella',p=[
 'We usually open an umbrella when it rains. But thousands of years ago, the first umbrellas were for the sun. In hot countries like Egypt, they (1) ______ important people cool. The word "umbrella" (2) ______ from an old word for shade.',
 'In China, people put oil on paper umbrellas, so the rain could not go (3) ______ them.',
 'About 270 years ago, a man called Jonas Hanway started to (4) ______ an umbrella in the streets of London. At that time, English men did not do this, and people laughed (5) ______ him. Some drivers were (6) ______ with him too. On wet days, people usually (7) ______ for a ride, but someone with an umbrella could walk! Hanway did not stop, and after some years, other men did the same.',
 'The first umbrellas in England were big and heavy. In 1852, a man called Samuel Fox used thin pieces of metal, so his umbrellas were much (8) ______ than the old ones. Today, an umbrella can be small (9) ______ to go in your bag. The only problem is that we often forget it on the bus!'],
 gaps=[
 dict(right='kept',wrong=['held','stayed','did'],tg=['collocation'],e='Birini serin tutmak: "keep someone cool". "stayed" nesne almaz.'),
 dict(right='comes',wrong=['goes','gets','takes'],tg=['collocation'],e='Kelimenin kökeni "come from" ile anlatılır.'),
 dict(right='through',wrong=['across','behind','along'],tg=['vocab'],e='Suyun içinden geçmesi: "go through them".'),
 dict(right='carry',wrong=['wear','ride','drive'],tg=['vocab'],e='Şemsiye taşınır: "carry an umbrella". "wear" kıyafet içindir.'),
 dict(right='at',wrong=['to','for','by'],tg=['collocation'],e='Birine gülmek: "laugh at someone".'),
 dict(right='angry',wrong=['afraid','tired','worried'],tg=['collocation'],e='"with him" ile uyan "angry". Diğerleri "of" ya da "about" ister.'),
 dict(right='paid',wrong=['bought','cost','spent'],tg=['collocation'],e='Bir şey için para vermek: "pay for a ride".'),
 dict(right='lighter',wrong=['light','lightest','more light'],tg=['comparatives-superlatives'],e='"much" ve "than" ile karşılaştırma: "lighter".'),
 dict(right='enough',wrong=['too','very','so'],tg=['vocab'],e='Sıfattan sonra gelen "enough": "small enough to go in your bag".'),
]),
'R3':dict(title='The question he was waiting for',p=[
 "My grandfather goes fishing every Sunday. He never asked me to come, and I always thought that he wanted to be alone. Then, last month, I asked him. He looked at me for a moment. \"I was waiting for that question,\" he said.",
 "He woke me at four in the morning. It was cold, and my jacket was too thin, so Grandpa gave me his big green coat. It came down to my knees, and it smelled of the river, but it was the warmest thing in the world.",
 "The river was grey and quiet. \"Now we sit and wait,\" said Grandpa. I waited for ten minutes. Then I started talking. I told him about school, my best friend and our new teacher. \"The fish can hear you,\" he said, but he was smiling, and he asked me lots of questions.",
 "At seven o'clock, something pulled hard. I shouted and stood up, and I nearly fell into the water! Grandpa caught me by the coat. Slowly, a beautiful silver fish came out of the river. It was as long as my arm. \"It's yours,\" said Grandpa. \"What do you want to do?\" I was very hungry. But it looked at me with one round eye, and I put it back.",
 "I didn't want to look at Grandpa. Was he angry with me? He said nothing. He just opened his bag and took out bread, cheese and a chocolate cake. \"I never take one home either,\" he said. \"Why do you think I always bring so much food?\"",
 "When we got home, Grandma asked, \"How many fish today?\" \"None,\" said Grandpa. \"It was a perfect day.\""],
 q=[
 dict(q='Why did the writer never go fishing before last month?',right='She thought Grandpa did not want her there.',wrong=['She did not like to get up in the dark.','Grandpa told her that she was too young.','Her grandmother wanted her to stay home.'],tg=['detail'],e='Dedesinin yalnız kalmak istediğini sanmış: "I always thought that he wanted to be alone".'),
 dict(q="What does the writer say about her grandfather's coat?",right='It was too big, but it kept her warm.',wrong=['It was very old, but it looked nice.','It was too thin, but she wore it.','It was wet, so she gave it back.'],tg=['detail'],e='Dizlerine kadar geliyordu ama çok sıcaktı: "the warmest thing in the world".'),
 dict(q='How did Grandpa feel when the writer talked a lot?',right='He enjoyed listening to her.',wrong=['He was angry about the noise.','He was tired of her questions.','He was worried about her school.'],tg=['inference'],e='Balıklar duyar dese de gülümsüyor ve sorular soruyor: "he was smiling".'),
 dict(q='What happened when something pulled hard?',right='Grandpa stopped her from falling in.',wrong=['Grandpa took the fish out for her.','She fell into the cold, grey river.',"She lost her grandfather's coat."],tg=['detail'],e='Neredeyse suya düşüyormuş, dedesi tutmuş: "Grandpa caught me by the coat".'),
 dict(q='How did the writer feel after she put the fish back?',right='worried about what Grandpa was thinking',wrong=['sorry that the fish was hurt','pleased that she was so kind','sad that the day was finished'],tg=['attitude'],e='Dedesine bakmak istememiş: "Was he angry with me?".'),
 dict(q='Why did Grandpa always take a lot of food with him?',right='He knew that he would not eat any fish.',wrong=['He wanted to give some of it to the fish.','He usually stayed there until the evening.','He often met his friends at the river.'],tg=['inference'],e='O da balıkları hep geri bırakıyormuş: "I never take one home either".'),
 dict(q='Why does Grandpa say that it was a perfect day?',right='He was happy to be with the writer.',wrong=['He caught more fish than usual.','The weather was better than before.','Grandma did not ask any questions.'],tg=['inference'],e='Hiç balık yok ama torunuyla birlikteydi; bu soruyu hep beklemişti: "None ... It was a perfect day".'),
]),
'R4':[
 dict(ins='Üç kişi ya da grubun her biri için en uygun dans kursunu bul. Bir kurs fazladır.',people=[
  ('The Kaplan family: The parents and their two teenage children want to learn to dance together. Nobody in the family has danced before. They are all busy during the week and on Saturdays.','Happy Feet','Pazar günü, yeni başlayanlar için ve aileye açık: {X}. Stage Door ilk adımları bilenleri istiyor.'),
  ('Five nurses: These friends finish work at nine in the evening. They want to laugh and move after a long day. Their days change every week, so they do not want to pay for a full course.','Night Moves','21.30\'da başlıyor, istediğin gün gelip kapıda ödüyorsun: {X}. Stage Door\'da bütün kurs ödeniyor.'),
  ('Ivo and Noor: They are getting married next month, and they want to dance to their favourite song at the party. They are both shy, so they do not want other people to watch them while they learn.','Two Left Feet','Yalnızca çift ve öğretmen var, şarkıyı sen getiriyorsun, dört ders yetiyor: {X}.')],
  texts=[
  ('Happy Feet','Learn dances from five countries in our bright hall above the library. The class is for beginners, and everyone from ten to eighty is welcome. Children can dance with their parents, and nobody sits down for long! We meet every Sunday at eleven, and the course takes eight weeks. At the end, we have a big party in the park.'),
  ('Night Moves','Was it a hard day? Come and dance it away! Our teacher puts on some loud music, and you just follow her. There are no tests and no shows, only fun. We start at half past nine every evening and finish at eleven. Come when you like, and pay £5 at the door. You must be over eighteen.'),
  ('Two Left Feet','Does your face go red when you dance? In our small room, there is only you, your partner and your teacher. Bring a song that you love, and we will make a dance for it. Most people learn it in four lessons. You choose the days and the times. You will also get a video, so you can practise at home.'),
  ('Stage Door','Do you want to dance in front of hundreds of people? We are looking for dancers from thirteen to fifty who already know the first steps. We practise on Sundays at two and on Wednesdays at half past nine in the evening. The big show is in four months. The course costs £80, and you pay for all of it on the first day.')]),
 dict(ins='Üç kişi ya da grubun her biri için en uygun piknik yerini bul. Bir yer fazladır.',people=[
  ('The Moreno family: The Morenos have three children under six, and the little ones always want to play in water. They will go there by car. They have no time to make food, so they want to buy some.','Frog Meadow','Su yalnızca diz boyu, otopark ve küçük bir dükkan var: {X}. Blue Lake\'in suyu derin ve soğuk.'),
  ('A photo club: Twelve people from the club want to cook meat on a fire and eat together at a table. Nobody has a car, so they will go by train. They will bring all their food with them.','Smoky Wood','Ateş yeri, yirmi kişilik gruplar ve beş dakikada istasyon: {X}. Blue Lake en çok on kişilik grup alıyor.'),
  ('Lale and her grandfather: Lale\'s grandfather gets tired when he walks, and he likes quiet places. They both love watching birds. They will bring sandwiches from home, and their little dog will come too.','Swan Garden','Sessiz, kısa yollar, banklar, kuşlar ve köpek serbest: {X}. Blue Lake\'e köpek giremiyor.')],
  texts=[
  ('Frog Meadow','A small river runs through this green field. The water is clean, and it only comes up to a child\'s knees. There are toilets and a little shop with sandwiches, fruit and cold drinks. You cannot make a fire here. No trains or buses come this way, but there is a big free car park. On sunny days, it is full before noon.'),
  ('Smoky Wood','Long wooden tables are waiting for you under the trees, and next to each table there is a place for a fire. Please bring your own food, because there is no shop. We have space for groups of up to twenty people. The train station is five minutes away on foot. You can play music here, because nobody lives near the wood.'),
  ('Swan Garden','This is the quietest place in the town. Sit on the grass and watch the swans and many other birds on the water. The paths are short and flat, and there are lots of places to sit. Dogs are welcome if they stay next to you. You cannot make a fire or play ball games. There is no café, so bring your lunch.'),
  ('Blue Lake','Spend a day by the water! The lake is deep and cold, so you must be a good swimmer. Groups of up to ten people can cook on our beach, and we will give you everything for the fire. The café sells hot lunches. The train stops next to the lake, and many birds live here. We are sorry, but dogs cannot come in.')]),
],
'R5':dict(title='Friday evening between two floors',parts=[
 dict(p=["At half past six on a hot Friday evening, five people got into the lift at number 20, Palm Street. They lived in the same building, but they did not really know each other. (1) ______ That evening was just the same. Then there was a loud noise, and the lift stopped between the third floor and the fourth. A tall young man called Emil pushed the red button and asked for help. (2) ______ \"An hour!\" said Mrs Popova. \"But my soup is on the table!\" It was hot, and there was nowhere to sit. An old man closed his eyes. Then a girl called Tuana sat down on the floor and opened her school bag. (3) ______ \"There's one for each of us,\" she said, \"and one for the person who is coming to help.\""],
  gaps=[("Usually they just said hello and looked at their phones.",'"they" beş komşudur; sonraki "That evening was just the same" bu alışkanlığı gösterir.'),
        ("A voice told him that someone would come at half past seven.",'"him" Emil\'dir; Mrs Popova\'nın "An hour!" demesi 18.30\'dan 19.30\'a kalan süreyi gösterir.'),
        ("She took out six biscuits and put them on a clean piece of paper.",'"She" Tuana\'dır; beş kişi ve yardıma gelen için altı bisküvi: "one for each of us".')],
  extra="However, he did not live in that street any more."),
 dict(p=["After the biscuits, people started to talk. Mrs Popova told them about her village. Emil said that he wanted to learn to cook. (1) ______ Everybody laughed, and Mrs Popova promised to give him lessons. The old man, Mr Sato, listened but did not say anything. (2) ______ He smiled at her, opened it and took out a small silver flute. Then he played an old song, and soon they were all singing. They forgot the time. At last the doors opened, and a man in blue work clothes looked in. \"I'm sorry that I'm late. Are you all right?\" he asked. (3) ______ He had to stand there and wait for the end. Then Tuana gave him his biscuit. The lift works very well now. But every Friday, the five neighbours eat together in Mrs Popova's flat. There is always too much soup, and there is always music."],
  gaps=[("At that time, he could only make eggs.",'"he" yemek öğrenmek isteyen Emil\'dir; herkesin gülmesi ve ders sözü buna bağlı.'),
        ("Then Tuana asked him about the long black box in his hand.",'"him" Mr Sato\'dur; sonraki "smiled at her, opened it" Tuana ile kutuyu gösterir.'),
        ("Nobody answered him, because the song was not finished.",'"him" kapıyı açan adamdır; "wait for the end" şarkının sonudur.')],
  extra="For this reason, she never ate soup again in her life.")]),
'S':dict(intro="Hello, my name is Ceren and I come from Trabzon, a green city by the Black Sea in Turkey. I am nineteen years old, and I am studying to be a teacher for small children. I live in a flat with two friends, and we cook dinner together every evening. In my free time, I like walking in the mountains and playing the guitar. I am not very good, but my friends never say anything! In the holidays, I visit my grandparents in their village and help them in the garden. In the future, I want to work in a nursery and make a book of songs for children. I would also like to visit Japan, because I love trains.",
 pics=[('xa25-s-1','İki arkadaş trende pencerenin yanında oturmuş dışarıya bakıyor.','Two friends sitting by the window of a train and looking out.'),
       ('xa25-s-2','Bir aile arabayla yolculuk ediyor, baba kullanıyor, çocuk arkada oturuyor.','A family travelling by car. The father is driving and a child is in the back.')],
 pic_q='Look at the two pictures. Say what you can see. Then say how you would prefer to travel, and why.',
 pic_model="In the first picture, two friends are sitting on a train. They are next to a big window, and they are looking at the hills outside. There are two cups on the table in front of them. In the second picture, a family is travelling by car. The father is driving, the mother is next to him, and a child is sitting in the back. Both pictures show people on a journey, but the friends can both relax, while the father has to look at the road. I would prefer to travel by train because I can read, walk around and talk to my friends. However, a car is better when you have a lot of bags.",
 op_q='Do you think it is better to live in a big city or in a small town? Why?',
 gq=['What can people do in a big city?','What is good about life in a small town?','Where would you like to live in the future?'],
 op_model="In my opinion, both places have good and bad sides. A big city has more jobs, more shops and good hospitals. For example, my cousin found a job in Istanbul in only two weeks. On the other hand, everything is expensive there, and people spend hours in their cars. In a small town, life is slower, and you know your neighbours. When I was ill last year, three neighbours brought me food. To sum up, I would like to work in a city for a few years and then move to a small town. That is why I cannot choose only one."),
}
