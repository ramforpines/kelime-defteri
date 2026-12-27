# A2 Key (KET): sınav ve çalışma bölümü
# Biçim: Reading & Writing (okuma 5 bölüm + yazma 2 görev), Listening 5 bölüm, Speaking 2 bölüm
I_R1='Her kısa metni oku ve metnin ne söylediğini en iyi anlatan seçeneği bul.'
I_R2='Üç metni oku. Her soru için doğru kişiyi (A, B ya da C) seç. Bir kişi birden fazla kez seçilebilir.'
I_R3='Metni oku ve soruları cevapla.'
I_R4='Metni oku ve her boşluk için doğru kelimeyi seç.'
I_R5='Metni oku ve her boşluğa TEK kelime yaz.'
I_L1='Beş kısa konuşma dinleyeceksin. Her soru için doğru cevabı seç.'
I_L2='Bir kayıt dinleyeceksin. Her boşluğa bir kelime, sayı ya da tarih yaz.'
I_L3='İki kişinin konuşmasını dinle ve soruları cevapla.'
I_L4='Beş kısa kayıt dinleyeceksin. Her soru için doğru cevabı seç.'
I_L5='Bir konuşma dinleyeceksin. Her kişiyi doğru seçenekle (A–H) eşleştir. Üç seçenek fazladır.'
N={'R1':'Okuma 1 · Kısa metinler','R2':'Okuma 2 · Kişi eşleştirme','R3':'Okuma 3 · Uzun metin','R4':'Okuma 4 · Çoktan seçmeli boşluk','R5':'Okuma 5 · Açık boşluk',
   'L1':'Dinleme 1 · Kısa konuşmalar','L2':'Dinleme 2 · Not tamamlama','L3':'Dinleme 3 · Uzun konuşma','L4':'Dinleme 4 · Kısa kayıtlar','L5':'Dinleme 5 · Eşleştirme'}
def P(k,**o):
    d={'k':k,'nm':N[k],'ti':('Reading' if k[0]=='R' else 'Listening')+' Part '+k[1],'ins':{'R1':I_R1,'R2':I_R2,'R3':I_R3,'R4':I_R4,'R5':I_R5,'L1':I_L1,'L2':I_L2,'L3':I_L3,'L4':I_L4,'L5':I_L5}[k]}
    d.update(o);return d
def q(x,qq,o,a,tg,e,**k):
    d={'q':qq,'o':o,'a':a,'tg':tg,'e':e}
    if x:d['x']=x
    d.update(k);return d
def lq(i,sc,qq,o,a,tg,e):return {'id':i,'sc':sc,'q':qq,'o':o,'a':a,'tg':tg,'e':e}
W_PTS=lambda *a:[(x,y) for x,y in a]

# ---------------- SINAV ----------------
R=[
P('R1',ty='mc',q=[
 q('LIBRARY\nPlease return books by Friday.\nLate books cost 20p a day.','What does the notice say?',['You must pay if you bring books back late.','The library is closed every Friday afternoon.','You have to pay 20p a day to borrow a book.'],0,['detail'],'Geç getirilen kitaplar için günde 20 peni ödenir.'),
 q('Mum,\nI\'m at Sara\'s house. Her dad will drive me home at 8. Don\'t cook for me – we\'re having pizza!\nElla','What is Ella telling her mum?',['She wants her mum to collect her at 8.','She will eat dinner at Sara\'s house.','She is going to cook pizza tonight.'],1,['purpose','will-going-to'],'"Don\'t cook for me – we\'re having pizza" = akşam yemeğini Sara\'larda yiyecek. Onu Sara\'nın babası getirecek.'),
 q('CAFÉ\nClosed for holidays 1st – 14th August.\nOpen again on Monday 15th.','What does the sign say?',['The café closes every Monday in August.','You can go to the café on 15th August.','The café is closed for the whole of August.'],1,['detail'],'Kafe 1–14 Ağustos kapalı; 15 Ağustos pazartesi yeniden açık.'),
 q('Hi Tom,\nThe football match is now on Sunday, not Saturday, because the pitch is too wet. Same time – 10 o\'clock.\nCoach Ben','What has changed?',['the time of the match','the day of the match','the place of the match'],1,['detail'],'Maç cumartesiden pazara alındı; saat aynı.'),
 q('SCHOOL TRIP TO THE ZOO\nStudents must bring a packed lunch.\nDrinks will be provided.','What does the notice say?',['Students don\'t need to take a drink.','Students will be given a free lunch at the zoo.','Students can buy food at the zoo.'],0,['inference','must-have-to-should'],'"Drinks will be provided" = içecek verilecek, getirmeye gerek yok. Öğle yemeğini öğrenciler kendisi getirmeli.'),
 q('FOR SALE\nBoy\'s bike, 2 years old, good condition. Too small for my son now. £40.\nCall 07700 900123 after 6 p.m.','Why is the person selling the bike?',['It has some problems and needs repairs.','It is too small for their child.','Their son has already got a new one.'],1,['detail'],'"Too small for my son now" = oğluna küçük geliyor.'),
]),
P('R2',ty='match',pl='Tatil yazıları',opts=[
 ['A','Lucy','Every summer my family goes camping by a lake in the mountains. We sleep in a tent, and I share it with my older sister. In the mornings we go swimming, even though the water is really cold! There\'s no internet there, which I didn\'t like at first, but now I enjoy reading books instead. My favourite part is cooking dinner on a fire in the evening.'],
 ['B','Mark','Last year we went to Rome for a week. We stayed in a hotel in the city centre, so we walked everywhere. I loved the old buildings and the food – I ate ice cream every day! It was very hot, so in the afternoons we went back to the hotel and slept. I\'d like to go back one day, but first I want to learn some Italian.'],
 ['C','Ana','My grandparents live on a farm, and I spend every August with them. I help my grandfather with the animals – we\'ve got cows, chickens and two horses. I learned to ride a horse this year. My friends think it\'s boring, but I love it because it\'s so quiet. The only thing I don\'t like is getting up at six o\'clock every morning!']],
 q=[{'q':'Who shares a tent with a family member?','a':'A','tg':['detail'],'e':'Lucy çadırı ablasıyla paylaşıyor.'},
    {'q':'Who learned to do something new this year?','a':'C','tg':['detail','past-simple'],'e':'Ana bu yıl ata binmeyi öğrendi.'},
    {'q':'Who couldn\'t use the internet on holiday?','a':'A','tg':['detail'],'e':'Lucy: "There\'s no internet there".'},
    {'q':'Who wants to study a language?','a':'B','tg':['detail'],'e':'Mark önce biraz İtalyanca öğrenmek istiyor.'},
    {'q':'Who has to get up very early?','a':'C','tg':['detail'],'e':'Ana her sabah 6\'da kalkıyor.'},
    {'q':'Who went everywhere on foot?','a':'B','tg':['inference'],'e':'Mark otel şehir merkezinde olduğu için her yere yürüdü.'},
    {'q':'Who says that other people don\'t like this kind of holiday?','a':'C','tg':['attitude'],'e':'Ana: "My friends think it\'s boring".'}]),
P('R3',ty='mc',title='My brother the chef',p=[
 'My brother Daniel is twenty-two and he works as a chef in a busy restaurant in Manchester. When he was at school, he wasn\'t very interested in cooking. He wanted to be a footballer, and he played for the school team every weekend.',
 'Everything changed when he was sixteen. He broke his leg in a match and had to stay at home for two months. He was bored, so he started watching cooking programmes on TV. Then he began making dinner for the family. At first his food wasn\'t very good, but he got better quickly.',
 'After school, Daniel went to college and studied cooking for two years. It was hard work, and he often had to start at seven in the morning. But he loved it, and his teachers said he was one of the best students in his class.',
 'Now Daniel works five days a week, usually in the evenings. He doesn\'t have much free time, but he says he\'s never been happier. His dream is to open his own small restaurant by the sea. I hope he does – then I can eat there for free!'],
 q=[q(None,'What did Daniel want to be when he was at school?',['a famous chef','a footballer','a PE teacher'],1,['detail'],'"He wanted to be a footballer".'),
    q(None,'Why did Daniel start cooking?',['He had nothing to do at home.','His mother asked him to help.','He wanted to be on TV.'],0,['inference'],'Bacağı kırıldı, evde canı sıkıldı; yemek programları izleyip yemek yapmaya başladı.'),
    q(None,'What does the writer say about Daniel\'s first meals?',['They were excellent.','Nobody wanted to eat them.','They weren\'t very good.'],2,['detail'],'"At first his food wasn\'t very good".'),
    q(None,'What was Daniel\'s college course like?',['It was difficult, but he enjoyed it.','It finished at seven every evening.','It was easy for him because he could already cook.'],0,['detail'],'"hard work ... But he loved it". Saat 7 başlama saati, bitiş değil.'),
    q(None,'What would Daniel like to do in the future?',['work fewer days','open a restaurant','cook for his brother'],1,['detail'],'"His dream is to open his own small restaurant by the sea".')]),
P('R4',ty='cloze',title='The giant panda',p='Giant pandas live in the mountains of China. They (1) ______ most of the day eating bamboo – up to 14 hours! A baby panda is very small when it is born, about the (2) ______ size as a mouse. Pandas usually live (3) ______ their own, but mothers stay with their babies for about two years. There (4) ______ only about 1,800 pandas in the wild today, but the number is growing. Scientists (5) ______ hard to protect them, and many people visit zoos (6) ______ see these beautiful animals.',
 o=[(['use','spend','take'],1,['collocation']),(['like','equal','same'],2,['vocab']),(['on','by','in'],0,['vocab']),(['is','are','has'],1,['there-is-are']),(['are working','works','is work'],0,['present-continuous']),(['for','so','to'],2,['gerund-infinitive'])],
 e=['spend time doing: zaman geçirmek.','the same size as: ile aynı boyda.','live on their own: kendi başlarına yaşamak.','There are + çoğul (pandas).','Şu sıralar süren eylem: are working.','Amaç: to + fiil (to see).']),
P('R5',ty='open',one=True,title='Hi Sam',p='Hi Sam,\nThanks (1) ______ your message. I\'m sorry I didn\'t reply yesterday – I was very busy. My cousins came to stay with us (2) ______ the weekend. We went to the beach on Saturday and it (3) ______ really sunny. On Sunday we visited a museum. It was (4) ______ interesting than I thought! Are you free next week? (5) ______ you like to come to the cinema with me? There\'s a new film that I really want (6) ______ see.\nLove,\nMia',
 a=[['for'],['for','at','over'],['was'],['more'],['would'],['to']],
 tg=[['vocab'],['prepositions-in-on-at'],['past-simple'],['comparatives-superlatives'],['question-words'],['gerund-infinitive']],
 e=['Thanks for: ... için teşekkürler.','for / at / over the weekend: hafta sonu için / boyunca.','Geçmiş zaman: it was sunny.','Uzun sıfat karşılaştırma: more interesting than.','Kibar davet: Would you like to ...?','want to + fiil.'])]

L=[
P('L1',ty='mc',q=[
 lq('l1a',[('F','Shall we go to the cinema tonight? The film starts at seven fifteen.'),('M','Seven fifteen? I don\'t finish work until seven. Is there a later one?'),('F','Yes, there\'s one at eight forty-five.'),('M','OK, let\'s go to that one.')],'What time will they see the film?',['7.15','7.00','8.45'],2,['spelling','detail'],'7.15 erken; 8.45\'teki seansa gidecekler.'),
 lq('l1b',[('F','I need a present for my brother. He likes music, but he\'s got lots of CDs.'),('M','What about a T-shirt?'),('F','He\'s got lots of those too. Oh, I know – headphones! His old ones are broken.')],'What will the girl buy for her brother?',['headphones','some new CDs','a T-shirt'],0,['detail'],'CD ve tişörtü çok var; kulaklık alacak.'),
 lq('l1c',[('M','Sorry I\'m late. My car wouldn\'t start this morning.'),('F','Oh no. Did you take the bus?'),('M','No, it was too crowded, so I walked. It took forty minutes!')],'How did the man get to work today?',['on foot','in his car','by bus'],0,['detail'],'Araba çalışmadı, otobüs kalabalıktı; yürüdü.'),
 lq('l1d',[('M','Mum, have you seen my phone? It\'s not in my bag.'),('F','Did you look on the kitchen table?'),('M','Yes, it\'s not there.'),('F','Oh, here it is. It\'s on the sofa, under your jacket.')],'Where is the boy\'s phone?',['in his bag','on the sofa','on the kitchen table'],1,['detail'],'Telefon kanepede, ceketin altında.'),
 lq('l1e',[('F','It\'s raining again today. What about tomorrow?'),('M','The forecast says it\'ll be cloudy in the morning, but sunny in the afternoon.'),('F','Good, we can play tennis after lunch then.')],'What will the weather be like tomorrow afternoon?',['rainy','sunny','cloudy'],1,['detail','will-going-to'],'Sabah bulutlu, öğleden sonra güneşli.')]),
P('L2',ty='open',id='l2',title='Notlar',sc=[('F','Hello, this is Riverside Sports Centre. Thank you for asking about our children\'s swimming lessons. The lessons are on Wednesdays. We used to have them on Mondays, but not any more. They start at half past four and finish at a quarter past five. The teacher is Mrs Barker – that\'s B, A, R, K, E, R. She\'s very friendly and she has taught swimming for twenty years. Ten lessons cost forty-five pounds. Please remember that children must bring a towel and a swimming hat. Thank you for calling.')],
 p='Riverside Sports Centre – children\'s swimming lessons\nDay: (1) ______\nTime: 4.30 to (2) ______ p.m.\nTeacher\'s name: Mrs (3) ______\nPrice for 10 lessons: £(4) ______\nBring: a towel and a swimming (5) ______',
 a=[['Wednesday','Wednesdays'],['5.15','5:15','quarter past five','a quarter past five'],['Barker'],['45','forty-five','forty five'],['hat']],
 tg=[['detail'],['spelling'],['spelling'],['spelling'],['detail']],
 e=['Dersler çarşamba; pazartesi eskiden yapılıyordu.','"finish at a quarter past five" = 5.15.','Harf harf söylendi: B-A-R-K-E-R.','"Ten lessons cost forty-five pounds".','Havlu ve yüzme bonesi (swimming hat).']),
P('L3',ty='mc',id='l3',sc=[('F','Tom, it\'s Dad\'s fiftieth birthday next Saturday. Shall we plan a surprise party for him?'),('M','Great idea, Kate. Where shall we have it? At home?'),('F','Our house is too small for everyone. What about the Italian restaurant in town? Dad loves it.'),('M','Hmm, it\'s very expensive. Grandma\'s garden is big, and it\'s free.'),('F','You\'re right. Let\'s ask Grandma. How many people shall we invite?'),('M','Well, there\'s the family – that\'s about fifteen people – and some of Dad\'s friends from work. Maybe thirty altogether.'),('F','OK. And what about food? I can make a cake.'),('M','You always make chocolate cake. Dad prefers lemon.'),('F','Fine, I\'ll make a lemon cake. You can buy the drinks.'),('M','OK. And Mum can bring some sandwiches. What present shall we get him?'),('F','He wants a new watch, but they cost too much. How about a book about fishing? He\'s just started going fishing.'),('M','Perfect. I\'ll buy it tomorrow.')],
 q=[q(None,'Where will the party be?',['at their house','at the Italian restaurant in town','in their grandmother\'s garden'],2,['detail'],'Ev küçük, restoran pahalı; büyükannenin bahçesi.'),
    q(None,'How many people will come to the party?',['about fifteen','about thirty','about fifty'],1,['detail'],'Aile yaklaşık 15 kişi, iş arkadaşlarıyla toplam 30. Elli, babanın yaşı.'),
    q(None,'What kind of cake will Kate make?',['lemon','chocolate','strawberry'],0,['detail'],'Babaları limonlu pastayı tercih ediyor.'),
    q(None,'What will Tom bring to the party?',['sandwiches','the drinks','the cake'],1,['detail','will-going-to'],'"You can buy the drinks" – içecekleri Tom alacak. Sandviçleri anne getirecek.'),
    q(None,'What present will they buy?',['a book about fishing','an expensive new watch','a fishing rod'],0,['detail'],'Saat çok pahalı; balıkçılık kitabı alacaklar.')]),
P('L4',ty='mc',q=[
 lq('l4a',[('F','Hello, this is Anna Cole. I bought a lamp from your shop on Saturday, but when I got home, I found it didn\'t work. Can I bring it back and change it for a new one?')],'Why is the woman calling?',['to buy a lamp','to change something she bought','to ask when the shop opens on Saturday'],1,['purpose'],'Aldığı lamba çalışmıyor; yenisiyle değiştirmek istiyor.'),
 lq('l4b',[('M','Everyone said the trip to the castle would be boring, but I thought it was brilliant. The guide told us lots of funny stories, and we dressed up in old clothes.')],'How did the boy feel about the school trip?',['He thought it was boring.','He enjoyed it a lot.','He thought it was too long.'],1,['attitude'],'"I thought it was brilliant" – çok beğendi. Sıkıcı diyenler başkaları.'),
 lq('l4c',[('F','OK, everyone, before you go home, please remember that the history homework is due on Thursday, not Friday. And don\'t forget to bring your sports clothes tomorrow.')],'What is the teacher mainly talking about?',['when to give in homework','a history test on Friday','a new sports club'],0,['gist'],'Tarih ödevinin perşembe teslim edileceğini hatırlatıyor.'),
 lq('l4d',[('M','My new flat isn\'t very big, and the kitchen is quite old. But from the living room window, I can see the whole city and the river. That\'s the best thing about it.')],'What does the man like most about his new flat?',['the size','the kitchen','the view'],2,['detail'],'"That\'s the best thing about it" = manzara.'),
 lq('l4e',[('M','Can you see the screen OK?'),('F','Yes, but the people in front are talking. And this popcorn is too salty!'),('M','Shh, it\'s starting.')],'Where are the speakers?',['at a cinema','in a classroom','at a restaurant'],0,['inference'],'Perde (screen), patlamış mısır, "it\'s starting": sinema.')]),
P('L5',ty='match',id='l5',sc=[('F','So, Ben, what are your friends doing in the holidays?'),('M','Well, Sam\'s going to work in his uncle\'s shop. He wants to save money for a new bike.'),('F','Good for him. What about Lily? Is she going camping again?'),('M','No, not this year. She\'s going to stay with her grandparents in Scotland.'),('F','That\'s nice. And Josh?'),('M','Josh is doing a cooking course. He wants to be a chef one day.'),('F','Really? And Emma? She loves the beach, doesn\'t she?'),('M','Yes, but she\'s broken her arm, so she can\'t swim. She\'s going to paint her bedroom instead. Her mum said she can choose the colours!'),('F','With one arm? And Ryan?'),('M','Ryan\'s having tennis lessons every morning. He\'s really good already.')],
 opts=[['A','going camping'],['B','doing a cooking course'],['C','visiting family'],['D','working in a shop'],['E','learning to swim'],['F','painting'],['G','playing tennis'],['H','going to the beach']],
 q=[{'q':'Sam','a':'D','tg':['detail'],'e':'Amcasının dükkânında çalışacak.'},{'q':'Lily','a':'C','tg':['detail'],'e':'Bu yıl kamp yok; İskoçya\'da büyükanne ve büyükbabasında kalacak.'},
    {'q':'Josh','a':'B','tg':['detail'],'e':'Aşçılık kursuna gidiyor.'},{'q':'Emma','a':'F','tg':['detail','inference'],'e':'Kolu kırık, yüzemiyor; odasını boyayacak.'},{'q':'Ryan','a':'G','tg':['detail'],'e':'Her sabah tenis dersi alıyor.'}])]

W=[{'id':'a2x-w1','part':6,'t':'Part 6 · E-posta: Parka gitmek',
  'in':'You want to go to the park with your English friend Alex on Saturday. Write an email to Alex. In your email:\n• suggest going to the park\n• say what time to meet\n• say what you can do there.\nWrite 25 words or more.',
  'mail':'To: Alex\nSubject: Saturday',
  'pts':W_PTS(('Parka gitmeyi öner',['park','shall we','let\'s','would you like','do you want']),('Buluşma saati söyle',['o\'clock','at 1','at 2','at 3','at 4','at 9','at 10','at 11','half past','meet at','a.m','p.m']),('Orada ne yapabileceğinizi söyle',['play','football','picnic','ride','walk','frisbee','swim','tennis','basketball'])),
  'min':25,'max':60,
  'model':'Hi Alex,\nWould you like to go to the park with me on Saturday? Let\'s meet at the park gate at 11 o\'clock. We can play football and then have a picnic by the lake.\nSee you,\nEmre'},
 {'id':'a2x-w2','part':7,'kind':'story','t':'Part 7 · Resimli hikâye: Kırık cam',
  'in':'Look at the three pictures. Write the story shown in the pictures.\nWrite 35 words or more.',
  'mail':'Picture 1: 👦⚽🌳  (Bir çocuk parkta futbol oynuyor.)\nPicture 2: ⚽💥🪟  (Top bir evin camına çarpıp kırıyor.)\nPicture 3: 👦🙇👵🍪  (Çocuk özür diliyor; yaşlı kadın gülümseyip ona kurabiye veriyor.)',
  'pts':W_PTS(('Çocuğun futbol oynadığını anlat',['football','ball','played','playing','kicked']),('Camın kırıldığını anlat',['window','broke','broken','smashed']),('Özrü ve sonucu anlat',['sorry','apologised','cookie','biscuit','smiled','gave']),('Geçmiş zaman kullan',['was','went','played','kicked','broke','said','gave'])),
  'min':35,'max':80,
  'model':'Last Saturday, Leo was playing football in the park near his house. He kicked the ball very hard and it flew over the fence. It broke the window of an old woman\'s house! Leo felt terrible, so he knocked on her door and said sorry. The woman smiled and gave him a cookie.'}]

S=[{'id':'a2x-s1','p':1,'t':'Part 1 · Tanışma','ins':'Sınav görevlisi seninle ilgili sorular soruyor. Kısa ama tam cümlelerle cevap ver; son sorularda biraz daha uzun konuş.','q':[
  ["What's your name? How old are you?",15,['my name is','I\'m','years old'],"My name is Elif and I'm fifteen years old."],
  ['Where do you live?',15,['I live in','it\'s'],"I live in Bursa. It's a big city in the north-west of Turkey."],
  ['Tell me about your family.',30,['there are','I have','I\'ve got','my mother','my father','brother','sister'],"There are four people in my family: my mother, my father, my little brother and me. My mother is a nurse and my father works in a bank. My brother is eight and he loves football."],
  ['What do you like doing at the weekend?',30,['I like','I usually','with my friends','because'],"At the weekend I usually meet my friends. We go to the shopping centre or watch films. I also like playing basketball because it's fun and good for my health."],
  ['Please tell me about your favourite place in your town.',30,['my favourite','because','there is','you can'],"My favourite place is the big park near my house. There is a lake and lots of trees. I go there with my dog every evening because it's quiet and beautiful."]]},
 {'id':'a2x-s2','p':2,'t':'Part 2 · Resimlerle konuşma','ins':'Gerçek sınavda bu bölüm bir partnerle yapılır. Burada resimlerdeki etkinlikler hakkında kendi görüşünü söyle.',
  'opts':['🏊 swimming','🎮 video games','📚 reading','🚲 cycling','🎸 playing music'],
  'q':[['Here are some pictures of different things to do in your free time. Do you like these different things? Say why or why not.',60,['I like','I don\'t like','because','I think','it\'s'],"I really like swimming because it's good exercise and I feel relaxed after it. Video games are fun, but I don't play them very often because my eyes get tired. I don't like reading very much – it's a bit boring for me. Cycling is great! I go cycling with my dad on Sundays. Playing music is interesting, but I can't play any instruments."],
   ['Which of these things do you like best? Why?',30,['I like ... best','my favourite','because'],"I like cycling best, because I can do it outside with my friends and see lots of different places."],
   ['Do you prefer doing things alone or with friends? Why?',30,['I prefer','because','with my friends','alone'],"I prefer doing things with my friends, because it's more fun and we can talk and laugh together."],
   ['Do you think it\'s important to do sport? Why?',30,['I think','yes','because','healthy'],"Yes, I think it's very important, because sport keeps you healthy and you feel happier. It's also a good way to make friends."]]}]

EXAMS=[{'id':'a2-1','t':'Sınav 1','sec':{'R':{'min':40,'parts':R},'L':{'min':30,'parts':L},'W':{'min':20,'tasks':W},'S':{'parts':S}}}]

# ---------------- ÇALIŞMA ----------------
PR=[
P('R1',id='a2r1',t='Kısa metinler: dükkân ve okul duyuruları',ty='mc',q=[
 q('SWIMMING POOL\nChildren under 8 must swim with an adult.','What does the sign say?',['Young children cannot swim here alone.','Adults can only swim with children.','Children under 8 are not allowed in the pool.'],0,['must-have-to-should'],'8 yaşından küçükler bir yetişkinle yüzmeli: tek başına yüzemez.'),
 q('Jack,\nYour guitar lesson is at 5 today, not 4. Mr Green phoned. Don\'t be late!\nDad','What does Dad tell Jack?',['Mr Green will be late.','The lesson starts later than usual.','Mr Green can\'t teach the lesson today.'],1,['detail'],'Ders 4 yerine 5\'te: her zamankinden geç.'),
 q('SALE\nAll shoes 30% off this weekend.\nT-shirts: buy two, get one free!','What does the shop say?',['T-shirts are cheaper this weekend only.','You get a free T-shirt if you buy two.','Shoes are half price this weekend.'],1,['detail'],'"buy two, get one free": iki alana bir bedava.'),
 q('To all students:\nThe school library will close at 3 p.m. on Friday because of a teachers\' meeting.','Why will the library close early on Friday?',['The teachers have a meeting.','The library is getting new books.','Students have a holiday.'],0,['detail'],'"because of a teachers\' meeting".'),
 q('Hi Mia,\nCan you bring your camera to the party tomorrow? Mine is broken.\nZoe','What does Zoe want Mia to do?',['take a camera to the party','help Zoe to fix her broken camera','buy a new camera'],0,['purpose'],'"Can you bring your camera" = partiye fotoğraf makinesini getirmesini istiyor.')]),
P('R2',id='a2r2',t='Kişi eşleştirme: yeni okullar',ty='match',pl='Yazılar',opts=[
 ['A','Can','I moved to a new school in September. It\'s much bigger than my old one – there are 1,200 students! At first I got lost every day. Now I know my way around, and I\'ve joined the photography club. The lessons are harder here, but my teachers are very helpful.'],
 ['B','Sophie','My new school is in a small village, so I take the bus for forty minutes every morning. There are only twelve students in my class, and we all know each other well. I miss my old friends, but we talk online every evening. The best thing here is the school garden – we grow our own vegetables.'],
 ['C','Leo','I started at my new school last month. I was nervous on the first day, but a boy called Sam showed me around and now he\'s my best friend. The school has a great sports hall, and I play basketball there after school. The only problem is lunch – the food isn\'t very good!']],
 q=[{'q':'Who travels a long way to school?','a':'B','tg':['detail'],'e':'Sophie her sabah 40 dakika otobüsle gidiyor.'},
    {'q':'Who doesn\'t like the school food?','a':'C','tg':['detail'],'e':'Leo: "the food isn\'t very good".'},
    {'q':'Who finds the lessons more difficult now?','a':'A','tg':['comparatives-superlatives'],'e':'Can: "The lessons are harder here".'},
    {'q':'Who stays in contact with old friends?','a':'B','tg':['detail'],'e':'Sophie eski arkadaşlarıyla her akşam internetten konuşuyor.'},
    {'q':'Who made a friend on the first day?','a':'C','tg':['detail'],'e':'Sam, Leo\'ya okulu gezdirdi ve en iyi arkadaşı oldu.'},
    {'q':'Who had problems finding places in the school?','a':'A','tg':['inference'],'e':'Can: "At first I got lost every day".'}]),
P('R3',id='a2r3',t='Uzun metin: Genç bir yüzücü',ty='mc',title='A young swimmer',p=[
 'Maya Lee is fourteen and she is one of the best young swimmers in the country. She started swimming when she was five, because her parents wanted her to be safe in the water. She wasn\'t very good at first, and she was afraid of putting her face in the water.',
 'Now Maya trains six days a week. She gets up at half past five and swims for two hours before school. After school she goes to the gym. "It\'s difficult," she says, "but I love the feeling when I win a race."',
 'Maya doesn\'t have much time to see her friends, but they often come to watch her races. Her best friend Hana makes big signs with Maya\'s name on them. Last year Maya won a silver medal at the national championships. Next year she hopes to swim for her country.'],
 q=[q(None,'Why did Maya start swimming?',['Her friends were in a swimming club.','Her parents wanted her to be safe.','She wanted to win medals.'],1,['detail'],'"because her parents wanted her to be safe in the water".'),
    q(None,'What was Maya\'s problem when she started?',['She was afraid of the water.','She didn\'t like her teacher.','She was too young for lessons.'],0,['detail'],'Yüzünü suya sokmaktan korkuyordu.'),
    q(None,'What does Maya do before school?',['She goes to the gym.','She sleeps until half past seven.','She swims for two hours.'],2,['detail','present-simple'],'5.30\'da kalkıp okuldan önce iki saat yüzüyor. Spor salonu okuldan sonra.'),
    q(None,'How does Hana help Maya?',['She trains with her.','She makes signs at her races.','She drives her to races at the weekend.'],1,['detail'],'Hana üzerinde Maya\'nın adı olan büyük pankartlar yapıyor.'),
    q(None,'What does Maya want to do next year?',['win a silver medal','spend more time with friends','swim for her country'],2,['will-going-to'],'"Next year she hopes to swim for her country".')]),
P('R4',id='a2r4',t='Çoktan seçmeli boşluk: Kahve',ty='cloze',title='Coffee',p='People (1) ______ coffee for hundreds of years. Today it is one of the (2) ______ popular drinks in the world. Coffee comes from a plant that grows in hot countries, (3) ______ as Brazil and Ethiopia. Brazil produces more coffee (4) ______ any other country. Many people drink coffee in the morning because it helps them (5) ______ awake. But doctors say you (6) ______ drink too much of it.',
 o=[(['have drunk','drink','are drinking'],0,['present-perfect']),(['more','most','much'],1,['comparatives-superlatives']),(['like','such','so'],1,['vocab']),(['then','that','than'],2,['comparatives-superlatives']),(['stay','be staying','staying'],0,['vocab']),(['mustn\'t','shouldn\'t','don\'t have to'],1,['must-have-to-should'])],
 e=['for hundreds of years: geçmişten bugüne süren durum → present perfect.','the most popular: en popüler.','such as: örneğin, gibi.','more ... than: -den daha çok.','help someone (to) do: birine bir şeyi yapmada yardım etmek; stay awake.','Tavsiye: shouldn\'t (doktorlar söylüyor; yasak değil).']),
P('R5',id='a2r5',t='Açık boşluk: Kamp mesajı',ty='open',one=True,title='Hi Dan',p='Hi Dan,\nI\'m writing this message (1) ______ the campsite! We arrived (2) ______ Tuesday. The weather is great and the lake is beautiful. Yesterday we went canoeing and I fell (3) ______ the water! It was very cold. Tomorrow we (4) ______ going to climb the mountain. I hope I won\'t be too tired. What are you doing this week? Write (5) ______ me soon!\nSee you,\n(6) ______ friend Alex',
 a=[['from','at'],['on','last'],['into','in'],['are'],['to'],['your']],
 tg=[['prepositions-in-on-at'],['prepositions-in-on-at'],['vocab'],['will-going-to'],['vocab'],['possessives']],
 e=['from/at the campsite: kamp yerinden / kamp yerinde.','Günlerle on: on Tuesday.','fall into the water: suya düşmek.','we are going to: plan.','Write to me: bana yaz.','your friend: arkadaşın.'])]

PL=[
P('L1',id='a2l1',t='Kısa konuşmalar: günlük durumlar',ty='mc',q=[
 lq('a2l1a',[('M','How much are these apples?'),('F','They\'re two pounds a kilo. But the green ones are cheaper – one pound fifty.'),('M','I\'ll have a kilo of the green ones, please.')],'How much will the man pay?',['£2.00','£1.50','£3.50'],1,['spelling'],'Yeşil elmalar kilosu 1,50.'),
 lq('a2l1b',[('F','What did you do on Saturday?'),('M','I wanted to go to the beach, but it was raining. So I stayed at home and cleaned my room.')],'What did the boy do on Saturday?',['He went to the beach.','He cleaned his room.','He went shopping.'],1,['past-simple'],'Yağmur yüzünden evde kalıp odasını temizledi.'),
 lq('a2l1c',[('M','Excuse me, where\'s the post office?'),('F','Go straight on, then turn left at the bank. It\'s next to the supermarket.')],'Where is the post office?',['next to the bank','opposite the supermarket','next to the supermarket'],2,['detail'],'"It\'s next to the supermarket".'),
 lq('a2l1d',[('F','Is your sister older than you?'),('M','No, she\'s younger. I\'m twelve and she\'s nine. My brother is the oldest – he\'s sixteen.')],'How old is the boy\'s sister?',['nine','twelve','sixteen'],0,['comparatives-superlatives'],'Kız kardeşi 9 yaşında.'),
 lq('a2l1e',[('M','What would you like to drink?'),('F','I usually have coffee, but it\'s so hot today. Can I have some orange juice with ice, please?')],'What will the woman drink?',['a cup of coffee','tea','orange juice'],2,['detail'],'Sıcak olduğu için buzlu portakal suyu istiyor.')]),
P('L2',id='a2l2',t='Not tamamlama: Bisiklet turu',ty='open',title='Notlar',sc=[('M','Good morning, and welcome to City Bike Tours. Our tour today starts at ten o\'clock from the front of the railway station. The tour takes three hours, and we\'ll stop for lunch at a café by the river. The price is eighteen pounds, and that includes your bike and a helmet. Our guide today is called Jenny – that\'s J, E, double N, Y. Please wear comfortable shoes and bring a bottle of water. Enjoy your tour!')],
 p='City Bike Tours\nMeeting place: in front of the (1) ______ station\nLength of tour: (2) ______ hours\nLunch: at a café by the (3) ______\nPrice: £(4) ______\nGuide\'s name: (5) ______',
 a=[['railway','train'],['3','three'],['river'],['18','eighteen'],['Jenny']],tg=[['detail'],['spelling'],['detail'],['spelling'],['spelling']],
 e=['"from the front of the railway station".','"The tour takes three hours".','"a café by the river".','"eighteen pounds".','J-E-N-N-Y.']),
P('L3',id='a2l3',t='Uzun konuşma: Yeni spor kulübü',ty='mc',sc=[('M','Hi Lucy. I heard you joined the new sports club.'),('F','Yes, I joined last week. It\'s great. It\'s near the school, so I can walk there.'),('M','What sports can you do?'),('F','There\'s tennis, basketball and swimming. I wanted to try tennis, but the classes were full, so I\'m doing basketball.'),('M','Is it expensive?'),('F','It\'s twenty-five pounds a month for students. Adults pay forty.'),('M','When do you go?'),('F','On Tuesdays and Thursdays after school. Why don\'t you come with me on Thursday?'),('M','I can\'t on Thursday, I have a piano lesson. But I could come on Tuesday.')],
 q=[q(None,'How does Lucy get to the sports club?',['by bus','on foot','by bike'],1,['detail'],'Okula yakın, yürüyerek gidiyor.'),
    q(None,'Which sport is Lucy doing?',['tennis','swimming','basketball'],2,['detail'],'Tenis dolu olduğu için basketbol yapıyor.'),
    q(None,'How much does Lucy pay each month?',['£25','£40','£15'],0,['spelling'],'Öğrenciler ayda 25 sterlin.'),
    q(None,'Why can\'t the boy go on Thursday?',['He has a piano lesson.','He has basketball practice.','He has to study.'],0,['detail'],'Perşembe piyano dersi var.'),
    q(None,'When might the boy go to the club?',['on Monday','on Tuesday','on Thursday'],1,['may-might'],'"I could come on Tuesday".')]),
P('L4',id='a2l4',t='Kısa kayıtlar: amaç ve konu',ty='mc',q=[
 lq('a2l4a',[('F','Hi Mark, it\'s Sally. I\'m at the shops. Do you want me to buy anything for dinner tonight? Call me back.')],'Why is Sally calling?',['to invite Mark to dinner','to offer to buy something','to ask for directions to the shops'],1,['purpose'],'Akşam yemeği için bir şey almasını isteyip istemediğini soruyor.'),
 lq('a2l4b',[('M','I went to the new Chinese restaurant last night. The food was delicious, but it was very expensive, and we waited forty minutes for a table.')],'What did the man like about the restaurant?',['the prices','the food','the service'],1,['attitude'],'Yemek lezzetliydi; fiyat ve bekleme olumsuz.'),
 lq('a2l4c',[('F','Attention please. The museum will close in fifteen minutes. Please make your way to the main exit. The gift shop is open until six.')],'Where is the woman speaking?',['in a museum','in a shop','at a station'],0,['inference'],'"The museum will close in fifteen minutes".'),
 lq('a2l4d',[('M','I usually get up at seven, but today I got up at six because I had to finish my homework before school.')],'Why did the boy get up early today?',['He had a test.','He had homework to do.','He wanted to go running.'],1,['detail','past-simple'],'Ödevini bitirmesi gerekiyordu.'),
 lq('a2l4e',[('F','You\'ll love this film. It\'s about a family who travel around the world in a small boat. It\'s funny, but it\'s also quite sad at the end.')],'What is the film about?',['a family\'s journey','a sad love story','a funny school story'],0,['gist'],'Küçük bir teknede dünyayı dolaşan bir aile.')]),
P('L5',id='a2l5',t='Eşleştirme: Doğum günü hediyeleri',ty='match',sc=[('F','Dad, it\'s Grandma\'s birthday on Sunday. What is everyone giving her?'),('M','Well, your uncle Peter is giving her some flowers from his garden.'),('F','And Aunt Rose? She usually gives her a book.'),('M','Not this year. She\'s bought her a scarf, a red one.'),('F','What about Tom?'),('M','Tom\'s made a cake. He\'s been practising for weeks!'),('F','And Mum?'),('M','Mum\'s giving her some theatre tickets. They\'re going together next month.'),('F','I want to give her something special too. Maybe I\'ll paint a picture of her garden.'),('M','She\'ll love that.')],
 opts=[['A','a book'],['B','a cake'],['C','flowers'],['D','a painting'],['E','a scarf'],['F','theatre tickets'],['G','chocolates'],['H','a photo album']],
 q=[{'q':'Uncle Peter','a':'C','tg':['detail'],'e':'Bahçesinden çiçek.'},{'q':'Aunt Rose','a':'E','tg':['detail'],'e':'Bu yıl kitap değil, kırmızı bir atkı.'},{'q':'Tom','a':'B','tg':['detail','present-perfect'],'e':'Tom pasta yaptı.'},{'q':'Mum','a':'F','tg':['detail'],'e':'Tiyatro biletleri.'},{'q':'The girl','a':'D','tg':['detail','will-going-to'],'e':'Büyükannesinin bahçesinin resmini yapacak.'}])]

PW=[
 {'id':'a2w1','part':6,'t':'E-posta: Doğum günü partisi','in':'You are having a birthday party next Saturday. Write an email to your English friend Sam. In your email:\n• invite Sam to the party\n• say where the party is\n• say what Sam should bring.\nWrite 25 words or more.','mail':'To: Sam\nSubject: My party',
  'pts':W_PTS(('Partiye davet et',['party','come','would you like','invite']),('Partinin yerini söyle',['at my house','at the','in the','park','café','restaurant','home']),('Ne getirmesi gerektiğini söyle',['bring','please bring','can you bring'])),'min':25,'max':60,
  'model':'Hi Sam,\nI\'m having a birthday party next Saturday and I\'d love you to come! It\'s at my house at 4 o\'clock. Please bring your favourite music, and some snacks if you can.\nSee you,\nAyşe'},
 {'id':'a2w2','part':6,'t':'E-posta: Kitap ödünç istemek','in':'Your English friend Jo has a book you want to read. Write an email to Jo. In your email:\n• ask to borrow the book\n• say why you want to read it\n• say when you will give it back.\nWrite 25 words or more.','mail':'To: Jo\nSubject: Your book',
  'pts':W_PTS(('Kitabı ödünç iste',['borrow','can i','could i','lend']),('Neden okumak istediğini söyle',['because','i want','i love','interested']),('Ne zaman geri vereceğini söyle',['give it back','return','next week','on monday','on friday','in two weeks','bring it back'])),'min':25,'max':60,
  'model':'Hi Jo,\nCould I borrow your book about space, please? I want to read it because we\'re studying the planets at school and it looks really interesting. I\'ll give it back next Friday.\nThanks,\nMert'},
 {'id':'a2w3','part':6,'t':'E-posta: Yeni telefon','in':'You have just bought a new phone. Write an email to your English friend Chris. In your email:\n• say where you bought it\n• say what colour it is\n• say what you like about it.\nWrite 25 words or more.','mail':'To: Chris\nSubject: My new phone',
  'pts':W_PTS(('Nereden aldığını söyle',['bought it','from','at the','shop','online','centre']),('Rengini söyle',['black','white','blue','red','green','silver','gold','pink','purple','grey']),('Neyini sevdiğini söyle',['like','love','camera','screen','battery','fast','because'])),'min':25,'max':60,
  'model':'Hi Chris,\nGuess what? I\'ve got a new phone! I bought it at the shopping centre last weekend. It\'s dark blue. I really like it because the camera is excellent and the battery lasts all day.\nBye,\nSelin'},
 {'id':'a2w4','part':7,'kind':'story','t':'Resimli hikâye: Kayıp köpek','in':'Look at the three pictures. Write the story shown in the pictures.\nWrite 35 words or more.','mail':'Picture 1: 👧🐕🌳  (Bir kız parkta köpeğini gezdiriyor.)\nPicture 2: 🐕💨🐿️  (Köpek bir sincabın peşinden koşup kayboluyor.)\nPicture 3: 👧👮🐕  (Bir polis memuru köpeği kıza geri getiriyor.)',
  'pts':W_PTS(('Kızı ve köpeği anlat',['dog','walk','walking','park']),('Köpeğin kaçtığını anlat',['ran','run','squirrel','lost','away']),('Sonucu anlat',['police','found','brought','back','happy']),('Geçmiş zaman kullan',['was','went','ran','found','brought','looked'])),'min':35,'max':80,
  'model':'One afternoon, Zeynep was walking her dog, Max, in the park. Suddenly Max saw a squirrel and ran after it. Zeynep looked everywhere, but she couldn\'t find him. She was very worried. An hour later, a police officer brought Max back to her. Zeynep was really happy.'},
 {'id':'a2w5','part':7,'kind':'story','t':'Resimli hikâye: Plajda bir gün','in':'Look at the three pictures. Write the story shown in the pictures.\nWrite 35 words or more.','mail':'Picture 1: 👨‍👩‍👦🚗🏖️  (Bir aile arabayla plaja gidiyor.)\nPicture 2: 🌧️☔😮  (Plajda birden yağmur başlıyor.)\nPicture 3: 🍕🏠😄  (Aile evde pizza yiyip oyun oynuyor.)',
  'pts':W_PTS(('Plaja gidişi anlat',['beach','car','drove','went']),('Yağmuru anlat',['rain','rained','raining','suddenly']),('Sonucu anlat',['home','pizza','game','played','happy','fun']),('Geçmiş zaman kullan',['was','went','drove','started','ate','played'])),'min':35,'max':80,
  'model':'Last summer, Can and his parents drove to the beach. They wanted to swim and play volleyball. But after ten minutes, it suddenly started to rain! They ran back to the car and went home. In the evening they ate pizza and played board games. It was a fun day after all.'}]

PS=[
 {'id':'a2s1','p':1,'t':'Part 1 · Tanışma: okul ve ev','ins':'Kısa sorulara tam cümlelerle cevap ver.','q':[
  ['What\'s your favourite subject at school? Why?',25,['my favourite','because','I like'],"My favourite subject is science, because we do lots of experiments and I like learning how things work."],
  ['How do you get to school?',20,['I go','by bus','on foot','I walk','it takes'],"I usually go to school by bus. It takes about twenty minutes."],
  ['What do you usually have for breakfast?',20,['I usually have','I eat','I drink'],"I usually have bread, cheese, olives and a glass of tea."],
  ['Tell me about your bedroom.',30,['there is','there are','my bedroom','I have'],"My bedroom is quite small, but I love it. There is a bed, a desk and a big window. I have lots of posters of my favourite football players on the wall."]]},
 {'id':'a2s2','p':1,'t':'Part 1 · Tanışma: hafta sonu ve tatil','ins':'Kısa sorulara tam cümlelerle cevap ver.','q':[
  ['What did you do last weekend?',25,['last weekend','I went','I visited','I watched'],"Last weekend I visited my grandparents in their village. We had a big lunch and I played with my cousins."],
  ['Where did you go on your last holiday?',25,['I went to','we stayed','it was'],"Last summer I went to Antalya with my family. We stayed in a hotel near the sea. It was really hot."],
  ['What are you going to do next summer?',25,['I\'m going to','I want to','I hope'],"Next summer I'm going to work in my uncle's shop, and I hope to go camping with my friends."],
  ['Tell me about your best friend.',30,['my best friend','he is','she is','we','because'],"My best friend is called Arda. We've known each other since primary school. He's funny and kind, and we play computer games together every weekend."]]},
 {'id':'a2s3','p':2,'t':'Part 2 · Resimler: tatil türleri','ins':'Resimlerdeki tatil türleri hakkında kendi görüşünü söyle.','opts':['⛺ camping','🏙️ city holiday','🏖️ beach holiday','⛷️ skiing','🚢 boat trip'],'q':[
  ['Here are some pictures of different holidays. Do you like these different holidays? Say why or why not.',60,['I like','I don\'t like','because','I think'],"I like camping because you can sleep outside and see the stars. City holidays are interesting, but they can be expensive. I love beach holidays – swimming in the sea is my favourite thing. Skiing looks exciting, but I've never tried it. A boat trip would be fun, but I sometimes feel sick on boats."],
  ['Which of these holidays would you like best? Why?',30,['I\'d like','best','because'],"I'd like a beach holiday best, because I love swimming and relaxing in the sun."],
  ['Do you prefer holidays with your family or with friends?',30,['I prefer','because'],"I prefer holidays with my family, because my parents plan everything and we have a lot of fun together."]]},
 {'id':'a2s4','p':2,'t':'Part 2 · Resimler: yemek ve içecek','ins':'Resimlerdeki yiyecekler hakkında kendi görüşünü söyle.','opts':['🍕 pizza','🥗 salad','🍣 sushi','🍲 soup','🍰 cake'],'q':[
  ['Here are some pictures of different food. Do you like these different kinds of food? Say why or why not.',60,['I like','I don\'t like','because','delicious','healthy'],"I love pizza – it's my favourite food! Salad is healthy, but I don't eat it very often. I've never tried sushi, but my sister likes it. Soup is nice in winter when it's cold. And cake is delicious, but I only eat it on special days."],
  ['Which of these do you like best? Why?',30,['I like ... best','because','my favourite'],"I like pizza best, because there are so many different kinds and I can eat it with my friends."],
  ['Do you like cooking? Why or why not?',30,['I like','I don\'t','because','sometimes'],"Yes, I like cooking a little. I sometimes help my mother in the kitchen. I can make pasta and eggs."]]},
 {'id':'a2s5','p':2,'t':'Part 2 · Resimler: şehirde yaşam','ins':'Resimlerdeki yerler hakkında kendi görüşünü söyle.','opts':['🏬 shopping centre','🏞️ park','🏛️ museum','🎬 cinema','🏟️ stadium'],'q':[
  ['Here are some pictures of places in a town. Do you like going to these places? Say why or why not.',60,['I like','I don\'t like','because','sometimes'],"I like going to the shopping centre with my friends, but it's often very crowded. Parks are great because they're quiet and green. Museums can be interesting, but some are boring. I love the cinema – I go every month. I've been to the stadium twice to watch football, and it was very exciting."],
  ['Which place do you go to most often? Why?',30,['most often','because','usually'],"I go to the park most often, because it's near my house and I can play basketball there."],
  ['Is it better to live in a city or in the countryside? Why?',30,['I think','better','because'],"I think it's better to live in a city, because there are more things to do. But the countryside is cleaner and quieter."]]}]

PRAC={'R':PR,'L':PL,'W':PW,'S':PS}

import fmt_a2_1
fmt_a2_1.apply(EXAMS[0])
import os as _os,importlib.util as _iu,fx as _fx   # Sınav 2-3: doğrudan final formatında (src/fx.py)
for _n in range(2,10):   # çizimi ya da fotoğrafı eksik olan yeni sınav (4 ve sonrası) atlanır
    _f=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'x_a2_%d.py'%_n)
    if _os.path.exists(_f):_s=_iu.spec_from_file_location('x_a2_%d'%_n,_f);_m=_iu.module_from_spec(_s);_s.loader.exec_module(_m);_fx.ekle(EXAMS,_m.X,_n)
