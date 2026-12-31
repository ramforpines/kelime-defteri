# -*- coding: utf-8 -*-
# Çalışma 9 (B1) · aile işletmesi / öğrenci yurdu / okul anısı
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':9,
'L1':dict(t='Small arrangements',q=[
q([('M',"Hello, I've booked a table for this evening, under the name of Novak. I said four people, but my parents have decided to come too, and my son's staying with a friend. So it's one child fewer and two adults more."),('F',"No problem, sir.")],
  'How many people will come to the restaurant?','five',['four','six'],'inference','Dört kişiydi; bir çocuk eksik, iki yetişkin fazla: "it\'s one child fewer and two adults more".'),
q([('F',"What happened to your hand, Victor?"),('M2',"People think I did it cooking, because I'm always in the kitchen. Actually, I was cutting back the roses for my neighbour, and I didn't bother with gloves. Her cat watched the whole thing and didn't look at all sorry.")],
  'How did Victor hurt his hand?','while working in a garden',['while preparing a meal','while playing with a cat'],'inference','Yemek yaparken değil; komşunun güllerini budarken: "I was cutting back the roses".'),
q([('F2',"Right, class. The museum visit is still on Thursday, but the coach will leave at quarter to nine, not nine o'clock. You've already paid, so you don't need any money. Do remember a packed lunch, though, because the museum café is being repaired.")],
  'What must the students bring on Thursday?','something to eat',['some money for tickets','a drawing of the museum'],'inference','Ücret ödenmiş, kafe tamirde; öğle yemeği getirilmeli: "Do remember a packed lunch".'),
q([('M',"Shall we paint the bathroom white again?"),('F3',"I'm tired of white. I liked that dark blue in the magazine, but the room's so small, with only one little window. What about a pale yellow? It'd feel sunny even in January."),('M',"Yellow it is.")],
  'Which colour will they paint the bathroom?','yellow',['white','dark blue'],'detail','Beyazdan sıkılmış, lacivert küçük odaya uymaz; açık sarıda karar kılıyorlar: "Yellow it is".'),
q([('F',"Excuse me, does this bus go to the hospital?"),('M3',"It does, but it goes all round the houses first, and that takes nearly an hour. You want the number seven. It stops across the road, by the baker's. There's one due in five minutes.")],
  'What does the man advise the woman to do?','catch a different bus',['stay on this bus','walk to the hospital'],'inference','Bu otobüs çok dolanıyor; yedi numaraya binmesini söylüyor: "You want the number seven".'),
]),
'L2':dict(t='Feelings and reasons',q=[
q([('F',"Your mum tells me you've sold your motorbike, Aaron."),('M',"Last week. I loved it, but with the baby coming, we need the money and the space. I did stand in the garage for a while after the man drove it away. Still, it was my idea, and I'd do it again.")],
  'How does Aaron feel about selling his motorbike?','He misses it but thinks he was right.',['He is angry that he was made to sell it.','He is sorry and hopes to buy it back.'],'attitude','Motoru sevmiş ama kararın arkasında: "I\'d do it again".'),
q([('F2',"This is the sports centre with a message for members of the Monday dance class. Our teacher has hurt her ankle, so there will be no class for two weeks. You won't lose your money. We'll add two extra lessons in June.")],
  'Why is the sports centre calling?','to say some lessons will be later',['to ask members to pay for June','to look for a new dance teacher'],'purpose','İki hafta ders yok, yerine haziranda iki ek ders: "We\'ll add two extra lessons in June".'),
q([('M2',"I keep forgetting people's names at work, Sara. It's embarrassing."),('F',"When somebody tells you, use it straight away. Say, nice to meet you, Tom. And there's no harm in asking again. Most people would much rather you asked than called them mate for a year.")],
  'What does Sara think the man should do if he forgets a name?','simply ask the person once more',['avoid using any names at all','write all the names on his hand'],'inference','Tekrar sormanın sakıncası yok: "there\'s no harm in asking again".'),
q([('M',"Did you watch that programme about penguins?"),('F3',"I did. The pictures were amazing, and I can't imagine how they filmed them in that cold. But the man talked all the time. Sometimes I just wanted to hear the wind and look at the birds.")],
  'What did the woman not like about the programme?','There was too much talking.',['The pictures were not clear.','It was filmed in a cold place.'],'inference','Görüntüler harika ama sunucu hiç susmamış: "the man talked all the time".'),
q([('F',"You're early! I thought your football didn't finish until six."),('M3',"It doesn't, Mum. The coach said the field was too wet, so we ran for twenty minutes and then he sent us home. I don't mind. I've got that French test tomorrow, and I haven't opened the book.")],
  'What does the boy think about finishing early?','He is glad to have time to study.',['He is upset to miss the practice.','He is worried about getting wet.'],'attitude','Umursamıyor; yarınki Fransızca sınavına çalışacak: "I haven\'t opened the book".'),
]),
'L3':dict(t='Three generations in one shop',sc=[
('M',"Today I've come to a garden centre that has belonged to the same family for over fifty years. Hannah Becker runs it now. Hannah, did you always expect to take over?"),
('F',"Not for a moment. My grandfather started it, then my mother had it, and as a teenager I couldn't wait to get away. I studied accounting and worked in a bank. I came back to help for one summer when Mum broke her leg, and I'm still here."),
('M',"What's it like working with your family?"),
('F',"Lovely and terrible. My mum says she's retired. She arrives at eight every morning to check that I've watered things. We argue about where to put the pots. But when something goes wrong, she doesn't need it explained. She's already got her coat off."),
('M',"Have you changed much?"),
('F',"I wanted to change everything. In the end it was mainly the little café. Mum said nobody would drink coffee next to bags of soil. On Saturdays now there's a queue, and in winter it pays for the heating."),
('M',"What's the busiest time of year?"),
('F',"People think it must be Christmas, because we sell trees. But it's the first warm weekend in spring. Suddenly the whole town remembers that it has a garden, and we don't sit down from morning till night."),
('M',"What's the hardest thing about a family business?"),
('F',"You never leave it. At Sunday lunch someone says, did you order those bulbs? My husband made a rule: no talking about the shop until the plates are washed. We're not very good at it."),
('M',"Would you like your children to take over?"),
('F',"My son's ten and he likes the till, and my daughter only likes the rabbits. I'd be happy if one of them wanted it, but I shan't push. I'd like them to see something else first, as I did.")],
q=[
q(None,'Why did Hannah first come back to the garden centre?','Her mother had been injured.',['She had lost her job at a bank.','Her grandfather asked her to.'],'detail','Annesi bacağını kırınca bir yazlığına yardıma gelmiş: "when Mum broke her leg".'),
q(None,'What does Hannah say about working with her mother?','Her mother is quick to help in a crisis.',['Her mother has stopped coming to the shop.','They agree about how things should be done.'],'inference','Tartışsalar da sorun çıkınca annesi hemen kolları sıvıyor: "She\'s already got her coat off".'),
q(None,'What does Hannah say about the café?','It has been a greater success than expected.',['It was her mother who first suggested it.','It is only open during the winter months.'],'inference','Annesi kimsenin kahve içmeyeceğini söylemiş; şimdi kuyruk var: "there\'s a queue".'),
q(None,'When is the garden centre busiest?','when spring weather arrives',['in the week before Christmas','on Sundays at lunchtime'],'detail','Noel sanılsa da en yoğun zaman baharın ilk sıcak hafta sonu: "the first warm weekend in spring".'),
q(None,'What does Hannah feel about her children\'s future?','They should be free to choose.',['Her son must take over the shop.','Her daughter ought to study accounting.'],'attitude','Biri isterse sevinir ama zorlamayacak: "I shan\'t push".'),
]),
'L4':dict(t='Welcome to your student house',sc=[('M2',
"Hi, everyone, and welcome to Maple House. My name's Adam. I'm a third-year student, and I live in the small flat on the ground floor, so knock if you need me. "
"Let me explain a few things before you unpack. You each have a key card. It opens the front door and your own room. If you lose it, a new one costs eight pounds, so look after it. "
"The kitchens are on every floor, and you share yours with six people. Please write your name on your food. You'll be surprised how often milk walks away. Rubbish goes out on Monday nights, and there's a list on the fridge to show whose turn it is. "
"The washing machines are in the basement. They don't take coins, so you'll have to put money on your card first. "
"We like the house to be quiet after eleven, especially during exams. If you want to play music, there's a practice room behind the laundry. "
"Bikes mustn't be left in the corridors. There's a shed in the back garden with plenty of space. "
"And finally, on Friday we're having a pizza evening in the common room, so that you can all meet. It's free. Just bring your own cup.")],
notes=[
('Replacing a lost key card costs ___ pounds.','eight','Yeni kart ücreti: "a new one costs eight pounds".',['eighty','nine']),
('Residents should write their ___ on their food.','name','Mutfak kuralı: "write your name on your food".',['number','night']),
('The washing machines are in the ___.','basement','Çamaşır makinelerinin yeri: "in the basement".',['bathroom','garage']),
('Bikes should be kept in the ___.','shed','Arka bahçede: "a shed in the back garden".',['shade','shop']),
('For Friday evening, students need to bring a ___.','cup','Pizza gecesi: "Just bring your own cup".',['cap','cake']),
]),
'L5':dict(t='Something I remember from school',ins='Beş kişi okulla ilgili bir anısını anlatıyor. Her konuşmacı için anının ne hakkında olduğunu seç.',speakers=[
('F',"I was ten, and I had exactly one line in the play. I'd said it a hundred times at home. Then the curtain opened, I saw all those faces, and nothing came out. A boy dressed as a tree whispered it to me.",'forgetting something in front of an audience','Sahnede seyircileri görünce tek repliğini unutmuş: "nothing came out".'),
('M',"Mr Haddad taught us science. My marks were awful and I'd stopped trying. One afternoon he kept me behind, and I expected trouble. He said the question I'd asked that morning was the best one he'd heard all year. I've never forgotten it.",'being praised when it was not expected','Azar beklerken sorusu övülmüş: "the best one he\'d heard all year".'),
('M2',"We went to stay by a lake for three nights. I'd never slept away from my parents. The first evening I cried quietly into my sleeping bag, and by the third I didn't want to get on the coach to go home.",'being away from home for the first time','Anne babasından ilk kez ayrı kalmış: "I\'d never slept away from my parents".'),
('F2',"On my first morning at the new school, I didn't know a soul. At lunch a girl with a plaster on her nose sat down and offered me half an orange. We're both forty now, and she still takes the bigger half.",'meeting a lifelong friend','İlk gün portakalını paylaşan kız hâlâ arkadaşı: "We\'re both forty now".'),
('F3',"Somebody had drawn a moustache on the picture in the hall, and the head teacher was sure it was me, because I had ink on my fingers. I stayed in every break for a week. It was my cousin. He admitted it last Christmas.",'being punished for another person\'s action','Bıyığı kuzeni çizmiş, cezayı o çekmiş: "It was my cousin".'),
]),
}
