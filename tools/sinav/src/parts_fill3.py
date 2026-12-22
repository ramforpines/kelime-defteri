# A2 takviyesi (3): hocanın Part 1-5 düzeni için ek okuma ve dinleme parçaları (özgün metinler)
import importlib.util,os
_s=importlib.util.spec_from_file_location('pf1',os.path.join(os.path.dirname(os.path.abspath(__file__)),'parts_fill.py'));_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m)
gap,mc,q,lq,lmc,lmatch,rmatch=_m.gap,_m.mc,_m.q,_m.lq,_m.lmc,_m.lmatch,_m.rmatch
IR2='Metni oku ve her boşluk için doğru kelimeyi seç.'
IL1='Beş kısa konuşma dinleyeceksin. Her soru için doğru cevabı seç.'
IL3='İki kişinin ya da bir kişinin konuşmasını dinle ve soruları cevapla.'
IL4='Bir kayıt dinleyeceksin. Her boşluğa bir kelime, sayı ya da tarih yaz.'
def Q(qq,o,a,tg,e):return {'q':qq,'o':o,'a':a,'tg':tg,'e':e}
def cloze(k,id,t,tp,title,p,o,e):
    return {'k':k,'nm':'Okuma · Çoktan seçmeli boşluk','ti':'Reading Part 2','ins':IR2,'id':id,'t':t,'ty':'cloze','tp':tp,'title':title,'p':p,'o':o,'e':e}
def lmc1(k,id,t,tp,qs):
    return {'k':k,'nm':'Dinleme · Kısa kayıtlar','ti':'Listening Part 1','ins':IL1,'id':id,'t':t,'ty':'mc','tp':tp,'q':qs}
def lmcl(k,id,t,tp,sc,qs,ins=IL3):
    return {'k':k,'nm':'Dinleme · Uzun konuşma','ti':'Listening Part 3','ins':ins,'id':id,'t':t,'ty':'mc','tp':tp,'sc':sc,'q':qs}
def lopen(k,id,t,tp,sc,title,p,a,tg,e):
    return {'k':k,'nm':'Dinleme · Not tamamlama','ti':'Listening Part 4','ins':IL4,'id':id,'t':t,'ty':'open','tp':tp,'sc':sc,'title':title,'p':p,'a':a,'tg':tg,'e':e}
FILL={'A2':{'R':[],'L':[]}}

# ================================================= OKUMA
# ---- Part 1: kısa metinler
FILL['A2']['R']+=[
mc('R8','a2r10a','Short Texts (1)',1,[
 q("Hi Lisa,\nI can't come to swimming today. I've got a sore throat. Can you tell Mr Ray?\nTina",'Why can\'t Tina go swimming?',['She is not feeling well.','She is too busy today.','She lost her swimming bag.'],0,['detail'],'Boğazı ağrıyor; yani hasta.'),
 q("SALE\nAll winter coats half price. Today and tomorrow only.\nBuy one pair of shoes and get a pair of socks free.",'What can you get for nothing?',['a winter coat','a pair of socks','a second pair of shoes'],1,['detail'],'Ayakkabı alana çorap bedava.'),
 q("Dear Mr Evans,\nYour new library card is ready. Please come to the desk and bring your passport. The desk is open from 9 to 5, Monday to Saturday.",'What must Mr Evans bring?',['his old card','his passport','a photo of himself'],1,['detail'],'Pasaportunu getirmesi gerekiyor.'),
 q("Mum – I've gone to Jack's house to do homework. I'll be back at 6. There's pasta in the fridge for dinner.\nBen",'What will Ben do before six?',['cook some pasta','wait at home for Mum','study at a friend\'s house'],2,['detail'],'Jack\'in evinde ödev yapacak.'),
 q("NO PARKING\nin front of the school gates between 8 and 9 in the morning and from 3 to 4 in the afternoon.",'When can\'t you leave a car here?',['at school start and end times','at any time of the day','on Saturdays and Sundays'],0,['detail'],'Sadece okul giriş-çıkış saatlerinde park yasak.')]),
mc('R8','a2r10b','Short Texts (2)',1,[
 q("WELCOME TO THE ZOO\nFeeding time for the penguins is at 2 p.m. every day. Please do not feed the other animals.",'What is the notice about?',['where to buy animal food','how to feed all the animals','when to watch the penguins eat'],2,['purpose'],'Penguenlerin yemek saati her gün 14.00.'),
 q("Hi Sara,\nHappy birthday! Sorry I can't come to your party – I'm visiting my grandma. Let's have lunch on Sunday!\nLove, Nora",'What does Nora want to do?',['go to the party late','meet for lunch on Sunday','visit Sara\'s grandma'],1,['purpose'],'Pazar günü öğle yemeği önermiş.'),
 q("Tickets for the school concert cost £3 for students and £5 for adults. Children under six get in free.",'How much does a student aged eight pay?',['£3','£5','nothing'],0,['detail'],'Öğrenci bileti 3 pound.'),
 q("Dad,\nThe washing machine isn't working. The water doesn't go out. Can you look at it tonight?\nEmre",'What does Emre want his father to do?',['buy a new machine','phone a repairer','check it this evening'],2,['detail'],'Babasından bu akşam makineye bakmasını istiyor.'),
 q("BUS 12 will not stop at Park Road this week because of roadworks. Please use the stop in Green Street instead.",'What should passengers do?',['Take bus 12 from Park Road.','Use the stop in Green Street.','Walk to the roadworks.'],1,['detail'],'Bu hafta Green Street durağı kullanılmalı.')]),
mc('R8','a2r10c','Short Texts (3)',1,[
 q("Come and join our cooking club! We meet every Friday at 4 p.m. in room 5. You don't need to bring anything – we give you all the food.",'What do members have to bring?',['some food','an apron','nothing'],2,['detail'],'Yiyecekleri kulüp veriyor; bir şey getirmek gerekmiyor.'),
 q("Hi Omar,\nI've got two tickets for the football match on Saturday. Dad can't go. Do you want to come with me? Call me!\nPeter",'Why is Peter writing?',['to ask for a ticket','to invite Omar to a match','to say the match is cancelled'],1,['purpose'],'Omar\'ı maça davet ediyor.'),
 q("Please do not use mobile phones in the quiet room. If you need to make a call, go to the café downstairs.",'Where can you make a phone call?',['in the room upstairs','at the front desk','in the café below'],2,['detail'],'Telefon görüşmesi için aşağıdaki kafeye gidilmeli.'),
 q("Emily – the dentist phoned. Your appointment is now on Thursday, not Wednesday. It is still at 4.15.\nMum",'What has changed?',['the day of the appointment','the time of the appointment','the name of the dentist'],0,['detail'],'Gün değişti; saat aynı.'),
 q("NEW SHOP OPENS SATURDAY!\nThe first 50 customers get a free bag. Open 9 a.m. – 8 p.m.",'Who will get a free bag?',['everyone who visits on Saturday','the first fifty customers','people who come after eight'],1,['detail'],'İlk 50 müşteriye çanta bedava.')]),
]

# ---- Part 2: çoktan seçmeli boşluk
FILL['A2']['R']+=[
cloze('R9','a2r11a','Çoktan seçmeli boşluk: Kuzenim Ali',2,'My cousin Ali',
 "My cousin Ali lives (1) ______ Ankara. He is fifteen and he (2) ______ a lot of hobbies. He (3) ______ football every Saturday with his friends. Last summer, we (4) ______ to the mountains together. It was (5) ______ than the beach because the weather was cooler. Next year, he is going to visit (6) ______ in Istanbul. I can't wait (7) ______ him again!",
 [(['in','at','on'],0,['prepositions-in-on-at']),(['have','has','is having'],1,['present-simple']),(['play','is playing','plays'],2,['present-simple','frequency-adverbs']),(['go','went','have gone'],1,['past-simple','irregular-verbs']),(['better','best','good'],0,['comparatives-superlatives']),(['we','our','us'],2,['possessives']),(['to see','seeing','see'],0,['gerund-infinitive'])],
 ['Şehir adından önce in: lives in Ankara.','He + has (present simple, 3. tekil).','Her cumartesi: düzenli alışkanlık, plays.','Last summer: past simple, went.','than ile karşılaştırma: better than.','visit + nesne zamiri: visit us.','can\'t wait to + fiil: to see.']),
cloze('R9','a2r11b','Çoktan seçmeli boşluk: Deniz kenarı',2,'A day at the seaside',
 "Last Sunday, my family (1) ______ to the seaside. We left home at six (2) ______ the morning because the road is long. When we arrived, the sun (3) ______ shining and there (4) ______ a lot of people on the beach. I (5) ______ a sandcastle with my sister. In the evening we were tired (6) ______ happy.",
 [(['go','goes','went'],2,['past-simple','irregular-verbs']),(['on','at','in'],2,['prepositions-in-on-at']),(['was','were','is'],0,['past-simple','to-be']),(['was','were','are'],1,['there-is-are','past-simple']),(['built','build','have built'],0,['irregular-verbs','past-simple']),(['but','so','because'],0,['conjunctions-basic'])],
 ['Last Sunday: geçmiş zaman, went.','in the morning kalıbı.','The sun tekil: was shining.','a lot of people çoğul: there were.','Geçmiş zaman, düzensiz fiil: built.','Zıtlık: tired but happy.']),
]

# ---- Part 4: kişi/metin eşleştirme
FILL['A2']['R']+=[
rmatch('R10','a2r12a','Weekend Plans',
 [['A','Lena',"I'm going to visit my grandparents this weekend. They live in a village by the sea. I'll help my grandfather with his boat, and we'll catch some fish for dinner."],
  ['B','Murat',"I've got a big exam on Monday, so I'm staying at home to study. I'll take a short break on Sunday afternoon to play some computer games with my brother."],
  ['C','Kate',"My friends and I are going to a concert on Saturday night. We're taking the train to the next town, and we'll stay in a hotel because the last train home is at ten."]],
 [{'q':'Who is going to sleep away from home?','a':'C','tg':['detail'],'e':'Kate otelde kalacak.'},
  {'q':'Who will be at home most of the weekend?','a':'B','tg':['detail'],'e':'Murat sınav için evde çalışacak.'},
  {'q':'Who is going to see some relatives?','a':'A','tg':['detail'],'e':'Lena büyükanne ve büyükbabasını ziyaret edecek.'},
  {'q':'Who will play a game on Sunday?','a':'B','tg':['detail'],'e':'Murat pazar günü bilgisayar oyunu oynayacak.'},
  {'q':'Who will travel by train?','a':'C','tg':['detail'],'e':'Kate ve arkadaşları trenle gidecek.'}]),
rmatch('R10','a2r12b','Places to Eat',
 [['A','Pizza Corner','Open every day from 12 noon to 11 p.m. Our pizzas are cooked in a wood oven. Children under ten eat free on Sundays.'],
  ['B','Sunrise Café','Come for breakfast! We open at 6.30 a.m. and close at 3 p.m. Try our fresh orange juice and eggs. Closed on Mondays.'],
  ['C','The Green Plate','All our food is vegetarian. We use vegetables from our own garden. You can also buy a cooking book written by our chef.'],
  ['D','Fish & Chips Express',"You can't sit down here, but you can take your food to the park near the shop. We have a special price for students on Wednesdays."]],
 [{'q':'Which place is shut one day a week?','a':'B','tg':['detail'],'e':'Sunrise Café pazartesi kapalı.'},
  {'q':'Which place gives free food to young children?','a':'A','tg':['detail'],'e':'Pizza Corner pazar günleri 10 yaş altı bedava.'},
  {'q':'Which place sells something to read?','a':'C','tg':['detail'],'e':'The Green Plate\'de yemek kitabı satılıyor.'},
  {'q':'Which place has a cheaper price for students?','a':'D','tg':['detail'],'e':'Çarşamba günleri öğrencilere özel fiyat.'},
  {'q':'Where can you still have dinner at ten o\'clock at night?','a':'A','tg':['detail','inference'],'e':'Pizza Corner 23.00\'e kadar açık.'}]),
]

# ---- Part 5: cümle yerleştirme
FILL['A2']['R']+=[
gap('R11','a2r13a','My First Day at a New School',5,'My first day at a new school',
 "Last week, I started at a new school. (1) ______ My mother took me there by car, and we arrived early.\nA teacher called Mr Hill met us at the door. (2) ______ He took me to my classroom and showed me my desk.\nAt first, I didn't know anyone. (3) ______ Her name is Mina, and she lives near my house.\nAfter school, I told my parents everything. (4) ______ I think I'm going to like it here.",
 [['A','I was very nervous that morning.'],['B','He was tall and very friendly.'],['C','Then a girl came and said hello to me.'],['D','There are about thirty students in each class.'],['E','They were happy to hear that.'],['F','My old school was much smaller.']],
 ['A','B','C','E'],[['coherence'],['coherence','reference'],['coherence','reference'],['coherence','reference']],
 ['Heyecanlı olmak, annesinin onu arabayla götürmesinden önce gelen duygu (A).','\"He\" = Mr Hill; sonraki cümle onun yaptıklarını anlatıyor (B).','\"Her name is Mina\": önceki cümlede bir kızdan söz edilmeli (C).','\"They\" = parents; anlattıklarına sevindiler (E).'],'A2'),
gap('R11','a2r13b','Making Pizza at Home',5,'Making pizza at home',
 "Last Saturday, I made pizza for my family. (1) ______ I found a simple recipe on the internet.\nFirst, I made the dough with flour, water and a little salt. (2) ______ It was soft and easy to work with.\nThen I put tomatoes and cheese on top. My sister added some mushrooms. (3) ______ We put the pizza in the oven for fifteen minutes.\nEveryone said it was delicious. (4) ______ Next time, I want to try a different recipe.",
 [['A','I had never cooked a pizza before.'],['B','I left it to rest for an hour.'],['C','The oven was already hot.'],['D','My dad ate three pieces!'],['E','Pizza first came from Italy.'],['F','The dough was too hard to cut.']],
 ['A','B','C','D'],[['coherence'],['coherence','reference'],['coherence'],['coherence']],
 ['Daha önce hiç yapmamıştı; bu yüzden tarif aradı (A).','\"it\" = hamur; dinlendirme, sonraki cümle \"It was soft\" (B).','Fırın önceden ısınmıştı; sonra pizza fırına kondu (C).','Herkes lezzetli buldu: babası üç dilim yedi (D).'],'A2'),
]

# ================================================= DİNLEME
# ---- Part 1: 5 kısa kayıt
FILL['A2']['L']+=[
lmc1('L7','a2l10a','Short Recordings (1)',1,[
 lq('a2l10a1',[['F','Excuse me, what time does the next train to Bursa leave?'],['M',"There's one at ten past two, but it's full. The next one is at three."],['F',"Oh. Three is fine, thanks."]],'Which train will the woman take?',['the one at 2.10','the one at 3.00','the one at 3.10'],1,['detail'],'İkincisi 3.00\'te; kadın onu seçiyor.'),
 lq('a2l10a2',[['M2',"Dad, can I borrow some money? I want to buy a book for school."],['M',"How much is it?"],['M2',"It's twelve pounds, but I've already got four."],['M',"So you need eight more. Here you are."]],'How much does the boy get from his father?',['£4','£8','£12'],1,['detail'],'12 - 4 = 8 pound.'),
 lq('a2l10a3',[['F',"What would you like to drink?"],['M',"Do you have orange juice?"],['F',"Sorry, we've only got apple juice today."],['M',"Then I'll have a tea, please. No sugar."]],'What does the man order?',['apple juice','a cup of tea','orange juice'],1,['detail'],'Çay istiyor.'),
 lq('a2l10a4',[['M',"Is Sue at home?"],['F2',"No, she's at the gym. She'll be back around five. Shall I give her a message?"],['M',"Yes, please. Tell her Mark called about tomorrow's hockey match."]],'What is Mark\'s message about?',['a sports game','a school test','a birthday party'],0,['detail'],'Yarınki hokey maçı.'),
 lq('a2l10a5',[['F',"How was your weekend?"],['M2',"Good, but the weather was bad. It rained on Saturday, so we stayed in and watched films."],['F',"And Sunday?"],['M2',"Sunny! We went to the park."]],'What did the man do on Saturday?',['went to the park','watched films at home','went to the cinema'],1,['detail'],'Cumartesi yağmur yüzünden evde film izlemiş.')]),
lmc1('L7','a2l10b','Short Recordings (2)',1,[
 lq('a2l10b1',[['F',"Can I help you?"],['M',"I'm looking for a blue shirt, size medium."],['F',"We have a dark blue one, but only in large. The light blue one comes in medium."],['M',"I'll take the light blue one."]],'Which shirt does the man buy?',['a large dark blue shirt','a medium light blue shirt','a medium dark blue shirt'],1,['detail'],'Açık mavi, medium beden.'),
 lq('a2l10b2',[['M2',"Mum, what's for dinner? I'm starving."],['F',"Chicken and rice. It'll be ready in twenty minutes."],['M2',"Can I have a sandwich now?"],['F',"No, just wait. Go and lay the table."]],'What does the mother tell the boy to do?',['make a sandwich','get the table ready','help cook the rice'],1,['detail'],'Sofrayı hazırlamasını söylüyor.'),
 lq('a2l10b3',[['F2',"Hello, Greenfield Cinema."],['M',"Hi. What time is the film about dolphins?"],['F2',"There are two shows today: at four thirty and at seven fifteen."],['M',"Seven fifteen, then. Two tickets, please."]],'What time will the man see the film?',['4.30','7.15','7.50'],1,['detail','spelling'],'Yedi on beş: 7.15.'),
 lq('a2l10b4',[['F',"I can't find my phone anywhere!"],['M',"Did you look in your bag?"],['F',"Yes, twice."],['M',"Look – it's under your jacket, on the sofa."]],'Where is the phone?',['in the bag','under a jacket','under a cushion'],1,['detail'],'Ceketin altında, kanepede.'),
 lq('a2l10b5',[['M',"Are you coming to the party on Friday?"],['F',"I'd love to, but I have to look after my little brother."],['M',"What a pity! Maybe next time."]],'Why can\'t the girl go to the party?',['She must go to a family dinner.','She must stay and finish homework.','She must take care of her brother.'],2,['detail'],'Küçük kardeşine bakmak zorunda.')]),
lmc1('L7','a2l10c','Short Recordings (3)',1,[
 lq('a2l10c1',[['F',"Is this the bus to the airport?"],['M',"No, that's number fourteen. This is number forty-one. It goes to the city centre."],['F',"Thanks. Where can I get the fourteen?"],['M',"Across the road, next to the bank."]],'Where can the woman catch the right bus?',['at this stop','opposite this stop','at the airport'],1,['detail'],'Yolun karşısında, bankanın yanında.'),
 lq('a2l10c2',[['M',"What's the weather going to be like tomorrow?"],['F',"Cloudy in the morning, but then it'll be sunny and warm."],['M',"Great. Let's go to the beach in the afternoon."]],'What will the weather be like in the afternoon?',['rainy and cool','windy and cold','sunny and warm'],2,['detail'],'Öğleden sonra güneşli ve sıcak.'),
 lq('a2l10c3',[['M2',"How much is a ticket to London?"],['F',"A single is fifteen pounds. A return is twenty-four."],['M2',"I'm coming back on Sunday, so a return, please."]],'How much will the man pay?',['£15','£24','£39'],1,['detail'],'Gidiş-dönüş bilet 24 pound.'),
 lq('a2l10c4',[['F',"Did you do your homework?"],['M2',"Not yet. I was practising the guitar."],['F',"You always say that! Do it now, then you can play."]],'What was the boy doing?',['playing music','watching TV','doing homework'],0,['detail'],'Gitar çalışıyordu.'),
 lq('a2l10c5',[['F2',"Is your sister married?"],['M',"No, but she's getting engaged next month."],['F2',"Wow! Has she got a job?"],['M',"Yes, she's a vet in a small town."]],'What is the man\'s sister\'s job?',['a children\'s doctor','an animal doctor','a school nurse'],1,['vocab','detail'],'Vet = hayvan doktoru.')]),
]

# ---- Part 2: kısa diyaloglar
FILL['A2']['L']+=[
lmc('L8','a2l11a','Short Dialogues (1)',2,[
 lq('a2l11a1',[['F',"Hi Jake, are you going to Sam's party?"],['M',"I'd like to, but I've got a football match at four."],['F',"The party starts at six, so you'll have time."],['M',"Oh, you're right. I'll go then."]],'Why did Jake first say no?',['He has a sports game.','He has to go shopping.','He doesn\'t like parties.'],0,['detail'],'Saat dörtte futbol maçı var.'),
 lq('a2l11a2',[['M',"This jacket is nice. How much is it?"],['F',"It was sixty pounds, but it's thirty per cent off."],['M',"That's still a lot. Do you have anything cheaper?"],['F',"These ones here are forty pounds."]],'What does the man want?',['a bigger jacket','a different colour','a cheaper jacket'],2,['detail'],'Daha ucuz bir şey soruyor.'),
 lq('a2l11a3',[['F',"Where did you go on holiday?"],['M2',"We went to Antalya by plane. It was only an hour."],['F',"Did you swim every day?"],['M2',"No, it was too cold for the sea. We visited old places instead."]],'What did the family do in Antalya?',['swam in the sea','saw old places','played on the beach'],1,['detail'],'Deniz soğuktu; tarihi yerleri gezdiler.'),
 lq('a2l11a4',[['M',"I'm sorry I'm late."],['F',"What happened? The lesson started twenty minutes ago."],['M',"My bike had a flat tyre, so I had to walk."],['F',"Okay, sit down and open your book on page twenty."]],'Why was the boy late?',['He missed his bus.','His bike had a problem.','He got up too late.'],1,['detail'],'Bisikletinin lastiği patlamış.')]),
lmc('L8','a2l11b','Short Dialogues (2)',2,[
 lq('a2l11b1',[['F',"Good morning. What's the problem?"],['M',"I've had a headache and a high temperature since yesterday."],['F',"Take these tablets twice a day and stay in bed for two days."],['M',"Can I go to school on Wednesday?"],['F',"Let's see how you feel on Tuesday."]],'What does the doctor say about school?',['He can go on Wednesday.','He should wait and see.','He mustn\'t go for a week.'],1,['detail'],'Salı günü nasıl hissettiğine bakacaklar.'),
 lq('a2l11b2',[['M',"Let's have lunch at the new Italian restaurant."],['F2',"I heard it's expensive."],['M',"Not really. Pasta is only seven pounds."],['F2',"OK, but I'll pay for my own food."]],'What does the woman think about the restaurant?',['It is too far away.','It might cost a lot.','It is too noisy.'],1,['attitude','detail'],'Pahalı olduğunu duymuş.'),
 lq('a2l11b3',[['F2',"Can you help me with my English homework?"],['M2',"Sure. What do you have to do?"],['F2',"Write ten sentences about my family."],['M2',"That's easy. Start with your mum. What does she do?"]],'What does the boy offer to do?',['write the sentences for her','check her answers later','help her with the sentences'],2,['detail'],'Ona yardım etmeyi kabul ediyor.'),
 lq('a2l11b4',[['M',"Excuse me, is there a post office near here?"],['F',"Yes, go straight on and turn left at the traffic lights."],['M',"Is it far?"],['F',"No, about five minutes on foot. It's next to the supermarket."]],'Where is the post office?',['next to a supermarket','opposite the traffic lights','behind a bank'],0,['detail'],'Süpermarketin yanında.')]),
lmc('L8','a2l11c','Short Dialogues (3)',2,[
 lq('a2l11c1',[['F',"What are you doing this evening?"],['M',"Nothing special. Maybe I'll watch a film."],['F',"Do you want to come to my house? We're making pizza."],['M',"Great idea! What time?"],['F',"Seven o'clock."]],'What will the man do this evening?',['watch a film alone','go to a restaurant','go to a friend\'s home'],2,['detail'],'Arkadaşının evine pizza yapmaya gidecek.'),
 lq('a2l11c2',[['M2',"I want to join the school choir."],['F',"Can you sing?"],['M2',"Not really, but I love music."],['F',"Then come on Tuesday. Mrs Ward needs more boys."]],'When can the boy start?',['next week','on Tuesday','on Friday'],1,['detail'],'Salı günü gelebilir.'),
 lq('a2l11c3',[['F2',"Is that your new bag?"],['F',"Yes, my aunt gave it to me for my birthday."],['F2',"It's lovely. I like the pockets."],['F',"Me too. I can put all my pens in them."]],'Who gave the girl the bag?',['her mother','her aunt','her friend'],1,['detail'],'Teyzesi doğum günü için vermiş.'),
 lq('a2l11c4',[['M',"What's wrong with your computer?"],['F',"It's very slow, and sometimes it turns off."],['M',"Maybe it's too old. How long have you had it?"],['F',"Seven years."]],'What does the man think?',['The screen may be broken.','The battery may be empty.','The computer may be too old.'],2,['inference','detail'],'Bilgisayar çok eski olabilir diyor.')]),
]

# ---- Part 3: uzun diyalog / monolog
FILL['A2']['L']+=[
lmcl('L9','a2l12a','A School Trip',3,
 [['F',"Ben, did you see the notice about the school trip?"],['M',"Yes! We're going to a farm next Friday, aren't we?"],['F',"That's right. The bus leaves at half past eight, so don't be late."],['M',"I won't. What do we need to bring?"],['F',"A packed lunch and a water bottle. Oh, and wear old shoes. It can be muddy."],['M',"Do we have to pay?"],['F',"Only five pounds, for the bus. The visit to the farm is free."],['M',"Good. What are we going to do there?"],['F',"We'll feed the animals and learn how to make cheese. Then we can play in the garden."],['M',"I'm not good at making things, but I love animals!"],['F',"Me too. Last year my cousin went there and took a photo with a baby cow."],['M',"Wow, I want to do that. I'll bring my camera."]],
 [Q('When does the bus leave?',['at 8.00','at 8.30','at 9.30'],1,['detail'],'Sekiz buçuk.'),
  Q('What should the students wear?',['warm gloves','school clothes','old shoes'],2,['detail'],'Çamurlu olabilir; eski ayakkabı.'),
  Q('What do the students have to pay for?',['the bus','the farm visit','their lunch'],0,['detail'],'Otobüs için 5 pound.'),
  Q('What will they learn at the farm?',['how to ride a horse','how to make cheese','how to grow vegetables'],1,['detail'],'Peynir yapmayı öğrenecekler.'),
  Q('What will Ben bring?',['his phone','a football','his camera'],2,['detail'],'Kamerasını getirecek.')]),
lmcl('L9','a2l12b','My New Flat',3,
 [['F',"Hi everyone, and welcome to my video about my new flat. I moved here two weeks ago from my parents' house in the village. The flat is on the third floor, and there's no lift, so carrying the boxes was hard work! There are two bedrooms, but I only use one. The other room is my office, because I work from home three days a week. My favourite room is the kitchen. It's small, but it has a big window, and I can see the park from there. I'm not very good at cooking, so my friend Hana comes on Sundays and we cook together. The flat is near the metro, so it takes me only fifteen minutes to get to my other job at a bookshop. The only problem is the neighbours upstairs. They play loud music in the evening. But they're quite nice, so I haven't said anything yet."]],
 [Q('Where did she live before?',['near the sea','in a village','in the city centre'],1,['detail'],'Ailesinin köydeki evinde.'),
  Q('Why was moving hard work?',['The street was very narrow.','The weather was bad.','The building had no lift.'],2,['detail'],'Asansör yok, üçüncü kat.'),
  Q('What does she use the second bedroom for?',['as a guest room','as an office','as a store room'],1,['detail'],'Evden çalıştığı için ofis.'),
  Q('What does she like about the kitchen?',['the view of the park','the big table','the modern cooker'],0,['detail'],'Büyük pencereden park görünüyor.'),
  Q('What is the problem with the flat?',['The rent is too high.','The metro is far away.','The neighbours make noise.'],2,['detail'],'Üst kat komşular akşam yüksek sesle müzik dinliyor.')]),
lmcl('L9','a2l12c','Planning a Birthday',3,
 [['M',"Hello, Grandma! It's Tom."],['F2',"Tom, how lovely! How are you, dear?"],['M',"I'm fine. I'm calling about my birthday. Mum says you want to make a cake."],['F2',"Of course! What kind do you like? Chocolate?"],['M',"Actually, I prefer lemon now. Chocolate makes me feel sick."],['F2',"Lemon, then. How many friends are coming to the party?"],['M',"Ten. It's on Saturday at two o'clock in our garden."],['F2',"Lovely. I'll come at twelve to help your mother. Shall I bring the cake on the bus?"],['M',"It's a long way. Dad can pick you up in the car."],['F2',"That's kind. What would you like for your present?"],['M',"I'd love a new football, please. My old one is flat."],['F2',"A football it is. See you on Saturday."]],
 [Q('What kind of cake will Grandma make?',['chocolate','lemon','vanilla'],1,['detail'],'Limonlu; çikolata midesini bulandırıyor.'),
  Q('How many friends are coming?',['six','eight','ten'],2,['detail'],'On arkadaş.'),
  Q('What time does the party start?',['1.00','2.00','3.00'],1,['detail'],'Saat iki.'),
  Q('How will Grandma get to the party?',['by bus','by taxi','by car'],2,['detail'],'Babası arabayla alacak.'),
  Q('What does Tom want as a present?',['a book','a football','a bicycle'],1,['detail'],'Yeni bir futbol topu.')]),
]

# ---- Part 4: not tamamlama
FILL['A2']['L']+=[
lopen('L10','a2l13a','Notes: Library Summer Club',4,
 [['F',"Hello and welcome to Maple Library. I'd like to tell you about our new summer club for children. The club starts on the fifth of July and runs for six weeks. Every Thursday there's a story hour at half past ten. After that, the children can do some art. The club is for children between seven and eleven. It costs nothing, but you need to register with Mrs Hughes – that's H, U, G, H, E, S. Please bring a notebook and a pencil. Thank you for listening."]],
 'Notlar',"Maple Library – Summer Club\nStarts on: (1) ______ July\nStory hour: every (2) ______ at 10.30\nAge: seven to (3) ______ years old\nTo register, ask for Mrs (4) ______\nBring a pencil and a (5) ______",
 [['5','5th','fifth','the fifth'],['Thursday','Thursdays'],['11','eleven'],['Hughes'],['notebook','note book']],
 [['detail'],['detail'],['detail'],['spelling'],['detail']],
 ['"starts on the fifth of July".','"Every Thursday there\'s a story hour".','"between seven and eleven".','H-U-G-H-E-S.','"a notebook and a pencil".']),
lopen('L10','a2l13b','Notes: Lakeside Campsite',4,
 [['M',"Hello, this is Greg from Lakeside Campsite. You asked about our prices. A place for a tent costs twelve pounds a night. We're open from April to October. Hot showers are free, but there's a small charge of two pounds for the washing machine. Our shop sells bread, milk and eggs. The nearest town is Dunbar – that's D, U, N, B, A, R – about ten minutes away by car. Please remember to bring a torch because it gets very dark at night. Thank you!"]],
 'Notlar',"Lakeside Campsite\nPrice of a tent place: £(1) ______ a night\nOpen from April to (2) ______\nWashing machine costs: £(3) ______\nNearest town: (4) ______\nBring a (5) ______",
 [['12','twelve'],['October'],['2','two'],['Dunbar'],['torch','flashlight']],
 [['detail'],['detail'],['detail'],['spelling'],['detail']],
 ['"twelve pounds a night".','"from April to October".','"two pounds for the washing machine".','D-U-N-B-A-R.','"bring a torch".']),
lopen('L10','a2l13c','Notes: English Course',4,
 [['F2',"Hi, this is Kate from Brightside English School. Your English course starts on Monday the ninth, in room twelve. The classes are in the evening, from half past six until eight. Your teacher's name is Mr Owen – that's O, W, E, N. Please bring a dictionary. The course book costs eighteen pounds, and you can pay for it at the office. There are only twelve students in the class, so you'll have a lot of speaking practice. See you soon!"]],
 'Notlar',"Brightside English School\nCourse starts on: Monday (1) ______\nRoom number: (2) ______\nLesson ends at: (3) ______ p.m.\nTeacher: Mr (4) ______\nCourse book costs: £(5) ______",
 [['9','9th','ninth','the ninth'],['12','twelve'],['8','8.00','8:00','eight','eight o\'clock'],['Owen'],['18','eighteen']],
 [['detail'],['detail'],['detail'],['spelling'],['detail']],
 ['"Monday the ninth".','"in room twelve".','"until eight".','O-W-E-N.','"eighteen pounds".']),
]

# ---- Part 5: eşleştirme
FILL['A2']['L']+=[
lmatch('L11','a2l14a','Picnic Plans',
 [['F',"OK, let's decide who brings what for Saturday's picnic. Dan, what can you bring?"],['M',"I'll make some sandwiches. Cheese ones."],['F',"Great. Ella?"],['F2',"I can bring a cake. My mum is making her chocolate one."],['F',"Lovely. Sam?"],['M2',"My family has a big garden with an apple tree, so I'll bring some fruit."],['F',"Perfect. What about Jo?"],['M',"Jo said he'll bring drinks. Lemonade, I think."],['F',"And Amy?"],['F2',"I've got two big blankets to sit on, so I'll bring those."]],
 [['A','fruit'],['B','sandwiches'],['C','lemonade'],['D','a cake'],['E','crisps'],['F','a ball'],['G','blankets'],['H','plates']],
 [{'q':'Dan','a':'B','tg':['detail'],'e':'Peynirli sandviç.'},{'q':'Ella','a':'D','tg':['detail'],'e':'Annesinin çikolatalı pastası.'},{'q':'Sam','a':'A','tg':['detail'],'e':'Bahçedeki elma ağacından meyve.'},{'q':'Jo','a':'C','tg':['detail'],'e':'İçecek: limonata.'},{'q':'Amy','a':'G','tg':['detail'],'e':'Oturmak için iki büyük battaniye.'}]),
lmatch('L11','a2l14b','Summer Camp Week',
 [['F',"Let me tell you about our week at the camp. On Monday morning we'll go swimming in the lake."],['M',"Great. And Tuesday?"],['F',"Tuesday is painting day. Don't wear your best clothes!"],['M',"Ha ha. What about Wednesday?"],['F',"On Wednesday we're going on a long bike ride through the forest."],['M',"And Thursday?"],['F',"Cooking. Each group will make a different dish."],['M',"And on Friday?"],['F',"Friday evening is a film night, with popcorn."]],
 [['A','hiking'],['B','a film night'],['C','swimming'],['D','painting'],['E','cooking'],['F','a bike ride'],['G','football'],['H','table tennis']],
 [{'q':'Monday','a':'C','tg':['detail'],'e':'Pazartesi gölde yüzme.'},{'q':'Tuesday','a':'D','tg':['detail'],'e':'Salı resim günü.'},{'q':'Wednesday','a':'F','tg':['detail'],'e':'Çarşamba ormanda bisiklet turu.'},{'q':'Thursday','a':'E','tg':['detail'],'e':'Perşembe yemek yapma.'},{'q':'Friday','a':'B','tg':['detail'],'e':'Cuma akşamı film gecesi.'}]),
]
