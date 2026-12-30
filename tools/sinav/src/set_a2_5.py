# -*- coding: utf-8 -*-
# A2 Çalışma 5 (dinleme): okul günüm / okul gezisi / en sevilen ders
D=lambda s:[tuple(x.split(': ',1)) for x in s.split(' | ')]
E=lambda e:e.replace('{','"').replace('}','"')
def Q(sc,q,right,wrong,tg,e):
    d=dict(q=q,right=right,wrong=wrong,tg=[tg],e=E(e))
    if sc:d['sc']=D(sc)
    return d
S={'lv':'A2','n':5,
'L1':dict(t='Everyday moments',q=[
Q("F: Is your bus number twelve, Sam? | M: It was, but the twelve doesn't stop at our street now. I take the twenty today. The seven is faster, but it only goes to the station.",
 'Which bus does the man take now?','number 20',['number 12','number 7'],'detail','On iki artık sokakta durmuyor, yedi ise yalnız istasyona gidiyor: {I take the twenty today}.'),
Q("M: Mum, I can't find my gloves. Are they in my school bag? | F: No, I looked there. They aren't on the chair by the door. Oh, here they are, in your coat pocket!",
 'Where are the gloves?','in the coat pocket',['in the school bag','on the chair'],'detail','Çantada ve sandalyede yoklar: {here they are, in your coat pocket}.'),
Q("F: Hi Ben, it's Lucy. Please don't buy bread on your way home, because Dad got some this morning. We've got eggs too. But we haven't got any milk, so can you get some?",
 'What does Lucy want Ben to buy?','milk',['bread','eggs'],'detail','Ekmek alınmış, yumurta var; eksik olan süt: {we haven\'t got any milk}.'),
Q("M: Did you go to the dentist on Monday? | F: I wanted to, but the dentist was ill. They asked me to come on Thursday, but I work then. So I'm going on Friday morning.",
 'When is the woman going to the dentist?','on Friday',['on Monday','on Thursday'],'detail','Pazartesi doktor hastaydı, perşembe kadın çalışıyor: {I\'m going on Friday morning}.'),
Q("M: What did you do at the park, Nina? Did you ride your bike? | F: No, it's got a flat tyre. I wanted to play tennis, but my friend forgot the balls. So we just flew my kite.",
 'What did Nina do at the park?','She flew a kite.',['She rode her bike.','She played tennis.'],'detail','Bisikletin lastiği patlak, tenis topları unutulmuş: {we just flew my kite}.'),
]),
'L2':dict(t='What do they mean?',q=[
Q("F: How was the film last night? | M: Well, my brother loved it. I slept for half an hour in the middle, and when I woke up, the same two men were still talking!",
 'What does the man think about the film?','It was boring.',['It was very funny.','It was too short.'],'attitude','Ortasında uyumuş, uyanınca aynı konuşma sürüyormuş: {I slept for half an hour}. Seven kardeşi.'),
Q("M: I've got a big test tomorrow and I'm so tired. I'm going to study all night. | F: Don't do that. Go to bed now, and read your notes again at breakfast.",
 'What does the woman tell the man to do?','sleep now and study in the morning',['study all night for the test','ask the teacher for another day'],'purpose','Şimdi yatıp kahvaltıda tekrar bakmasını söylüyor: {Go to bed now}.'),
Q("F: Hello, Mr Grant. It's Kate from next door. My cat is in your garden again. I'm really sorry. Can I come and get her this evening? I hope she didn't eat your flowers.",
 'Why is Kate calling?','to ask about getting her cat',['to invite Mr Grant to dinner','to sell some flowers for his garden'],'purpose','Kedisi komşunun bahçesinde, almaya gelmek istiyor: {Can I come and get her this evening?}'),
Q("M: You've got the job at the cafe! Are you happy? | F: Yes, but I've never made coffee for other people. What if I drop the cups? My first day is tomorrow.",
 'How does the woman feel about tomorrow?','worried',['bored','angry'],'attitude','Daha önce hiç yapmamış, fincan düşürmekten korkuyor: {What if I drop the cups?}'),
Q("M: Look, this shirt is only five pounds! | F: It's nice, but it's a small one, Dad. You couldn't wear it now. You couldn't even wear it when you were twenty!",
 'What does the girl mean?','The shirt is too small for her father.',['The shirt costs too much money.','Her father wore it when he was young.'],'inference','Küçük beden, babasına olmaz: {it\'s a small one, Dad}.'),
]),
'L3':dict(t='My school day',sc=D(
"F: Today on Kids' Radio I'm talking to Oliver. He is twelve years old. Oliver, when do you get up on school days? | "
"M: At half past six. My school is in the town, and we live on a farm, so it's a long way. | "
"F: How do you get there? | "
"M: My mum drives me to the village, and then I take the school bus with my friend Jack. It takes forty minutes. | "
"F: What do you do on the bus? | "
"M: Jack likes to sleep. I sometimes do my homework, but usually I listen to stories on my phone. | "
"F: When do lessons start? | "
"M: At nine o'clock. We have three lessons, then lunch, then two more. | "
"F: Do you eat at school? | "
"M: Yes. Some children have the hot lunch, but I take sandwiches. My dad makes them every morning, because I'm too slow! | "
"F: What's the best part of the day? | "
"M: Lunch break. I like maths, but at lunch our class can use the big field, and we all play football. | "
"F: Is there anything you don't like? | "
"M: The bags are heavy, but we can leave our books in the classroom. The bad thing is that the bus home is very late on Fridays. | "
"F: And what do you do when you get home? | "
"M: First I give the chickens their food. After that, I have dinner and do my homework."),
q=[
Q(None,'Why does Oliver get up early?','His home is far from his school.',['He has to make his own lunch.','His lessons start at half past six.'],'detail','Çiftlikte oturuyorlar, okul kasabada: {it\'s a long way}.'),
Q(None,'What does Oliver usually do on the bus?','He listens to stories.',['He sleeps next to Jack.','He does his homework.'],'detail','Uyuyan Jack; ödev ara sıra: {usually I listen to stories on my phone}.'),
Q(None,'Who makes Oliver\'s sandwiches?','his father',['his mother','Oliver himself'],'detail','Yavaş olduğu için babası yapıyor: {My dad makes them every morning}.'),
Q(None,'What is the best part of the day for Oliver?','playing football at lunch',['having a maths lesson','eating a hot lunch at school'],'gist','Matematiği seviyor ama en güzeli öğle arası: {we all play football}.'),
Q(None,'What does Oliver do first when he gets home?','He feeds the chickens.',['He has his dinner.','He does his homework.'],'detail','Yemek ve ödev sonra: {First I give the chickens their food}.'),
]),
'L4':dict(t='Our trip to the science museum',sc=D(
"F: Listen, please, everyone. Next Wednesday our class is going to the science museum. The bus leaves at eight fifteen, so please be at school at eight. Don't wait at the front door. We're meeting in the car park. The museum is in Bradley, and the journey takes about an hour. In the morning we'll see the space room, where you can touch a real rock from space. Then we'll have lunch in the museum garden. Bring your own food and a bottle of water. You don't need money, because the shop is closed that day. In the afternoon there's a short film about the sea. We'll be back at school at four. Please wear comfortable shoes, and don't forget a pencil. You're going to draw your favourite thing."),
notes=[
('The bus leaves at eight ___.','fifteen',E('Otobüs sekizi çeyrek geçe: {leaves at eight fifteen}.'),['fifty','thirteen']),
('Meet in the car ___.','park',E('Buluşma yeri otopark: {We\'re meeting in the car park}.'),['path','port']),
('In the morning, see the ___ room.','space',E('Sabah uzay odası: {we\'ll see the space room}.'),['spice','speech']),
('Eat lunch in the museum ___.','garden',E('Öğle yemeği bahçede: {lunch in the museum garden}.'),['gallery','kitchen']),
('Watch a film about the ___.','sea',E('Film denizle ilgili: {a short film about the sea}.'),['tree','bee']),
]),
'L5':dict(t='My favourite lesson',ins='Beş öğrenci en sevdikleri dersi anlatıyor. Her konuşmacı için o dersi neden sevdiğini seç.',speakers=[
('M',"My favourite is science. I'm not very good at tests, but we don't only read. Last week we made a small volcano, and yesterday we grew beans. My hands were dirty all afternoon. Great!",
 'doing things with your own hands',E('Yalnız okumuyorlar; yanardağ yapıp fasulye yetiştiriyorlar: {we don\'t only read}.')),
('F',"I love history. The old stories are nice, but the best thing is Mr Cole. He does funny voices, he waits when we don't understand, and he never shouts. Everybody listens to him.",
 'a kind and funny teacher',E('Asıl neden öğretmen: {the best thing is Mr Cole}.')),
('M2',"For me it's music. I'm very shy, and I don't talk much in other lessons. But in music we all sing together, and nobody looks only at me. It's the one place where I'm not afraid.",
 'feeling less shy than usual',E('Birlikte söylerken utanmıyor: {the one place where I\'m not afraid}.')),
('F2',"English is my favourite. My aunt lives in Canada with my two cousins. I couldn't talk to them before, because they don't speak my language. Now we chat on the computer every Sunday!",
 'being able to talk to family',E('Kanada\'daki kuzenleriyle artık konuşabiliyor: {Now we chat on the computer every Sunday}.')),
('M3',"I like maths best. Some people say it's difficult, but I enjoy that. When I find the answer to a really hard question, I feel fantastic. Easy questions are boring for me, so I always try the last one first.",
 'enjoying a difficult problem',E('Zor soruyu çözünce harika hissediyor: {a really hard question}.')),
]),
}
