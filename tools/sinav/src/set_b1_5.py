# -*- coding: utf-8 -*-
# Çalışma 5 (B1) · evden çalışmak / sinema kulübü / ilk iş günü
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':5,
'L1':dict(t='Everyday moments',q=[
q([('F',"Hello, it's Nora from the dentist's. I'm ringing about your appointment on Thursday. You're booked for half past two, but the dentist has a meeting then. We could offer you four o'clock, or ten in the morning."),('M',"I'm at work in the morning, so the later one, please.")],
  'What time is the man\'s appointment now?','four o\'clock',['half past two','ten o\'clock'],'detail','Sabah işte olduğu için sonraki saati seçiyor: "so the later one, please".'),
q([('M',"Is your bike still broken, Leyla? I thought you'd got a new tyre."),('F',"I did, last week, so the wheels are fine now. The brakes are all right too. It's the chain. It keeps coming off when I go uphill, and I arrive with black hands.")],
  'What is wrong with Leyla\'s bike at the moment?','the chain',['one of the tyres','the brakes'],'detail','Lastik değişmiş, frenler iyi; sorun zincirde: "It\'s the chain".'),
q([('F2',"Jamie, have you found your glasses yet?"),('M2',"Not yet, Mum. I've looked in my school bag and under my bed. Wait a minute. I had them when I was feeding the rabbit, and I took them off because they were dirty. They must be out in the garden.")],
  'Where does Jamie think his glasses are?','in the garden',['in his school bag','under his bed'],'inference','Çanta ve yatak altına bakmış; tavşanı beslerken çıkarmış: "They must be out in the garden".'),
q([('F',"Good afternoon, shoppers. Our bakery closes in half an hour, so all bread is now half price. The strawberries near the entrance are fresh today, at the usual price. And please remember that our cheese counter will be closed tomorrow.")],
  'What is cheaper this afternoon?','bread',['strawberries','cheese'],'detail','Çilek normal fiyatta, peynir reyonu yarın kapalı; ekmek yarı fiyatına: "all bread is now half price".'),
q([('M',"How are we getting to the airport on Friday? Shall I drive?"),('F',"Parking there costs a fortune for a whole week. There's a bus, but it doesn't start until seven, and that's too late for us. My brother's offered to take us, and I've said yes.")],
  'How will they travel to the airport?','with her brother',['on an early bus','in their own car'],'inference','Otopark pahalı, otobüs geç; kardeş götürecek: "My brother\'s offered to take us".'),
]),
'L2':dict(t='How do they feel?',q=[
q([('M',"So, how's the new flat, Ana?"),('F',"Well, the kitchen's tiny and there's no lift, so I carry everything up four floors. But I wake up, open the window and see the whole park. Honestly, I wouldn't change it for anything.")],
  'How does Ana feel about her new flat?','happy with it in spite of its problems',['sorry that she decided to move there','worried that it costs too much money'],'attitude','Mutfak küçük, asansör yok ama manzara harika: "I wouldn\'t change it for anything".'),
q([('M2',"Hi Sofia, it's Ben. You know I borrowed your camera for my cousin's wedding. I'm seeing you on Monday, but my cousin would like to keep it until the end of next week, to photograph the baby. Would that be all right?")],
  'Why is Ben calling Sofia?','to ask if the camera can stay longer',['to invite her to a family wedding next week','to thank her for some photos of a baby'],'purpose','Kuzeni makineyi bir süre daha tutmak istiyor, Ben izin soruyor: "Would that be all right?".'),
q([('F',"I just can't get to sleep these days, Dad."),('M',"You've tried warm milk, I suppose? When I was studying, I had the same trouble. In the end I left my phone in the kitchen at night. It sounds too simple, but you could give it a week.")],
  'What does the father advise his daughter to do?','keep her phone out of the bedroom',['drink something warm before bed','study less in the late evening'],'inference','Kendisi telefonu gece mutfakta bırakmış ve bunu denemesini söylüyor: "I left my phone in the kitchen at night".'),
q([('F3',"How did the driving test go, Emre?"),('M3',"I passed! I was sure I'd failed, because I stopped the engine at the first traffic light, and after that I expected the worst. When the man said well done, I asked him to say it again.")],
  'How did Emre feel when he heard his result?','very surprised',['a bit disappointed','rather bored'],'attitude','Kaldığından emindi; sonucu tekrar söylemesini istemiş: "I was sure I\'d failed".'),
q([('F',"Did you try that new restaurant by the station?"),('M',"We went on Saturday. The soup was excellent, and the prices are fair. But we waited nearly an hour for the main course, and nobody came to explain. I'd go back for lunch, perhaps, but not for an evening out.")],
  'What is the man\'s main complaint about the restaurant?','The service was very slow.',['The food was not very good.','The meal was too expensive.'],'inference','Çorba iyi, fiyatlar makul; ana yemek için bir saat beklemişler: "we waited nearly an hour".'),
]),
'L3':dict(t='Working from home',sc=[
('M',"Today I'm talking to Helen Marsh, who works for an insurance company and has done her job from home for three years. Helen, was it your idea?"),
('F',"Not at all. The company gave up one floor of our building to save money, and somebody had to stay at home. I didn't volunteer. I was actually rather upset, because I enjoyed having lunch with the others."),
('M',"What was the first month like?"),
('F',"Strange. I thought the children or the television would be the problem, but the children were at school and I never switched the television on. The difficulty was stopping. My laptop was on the kitchen table, so I'd answer one more message while the dinner was cooking, and then another one at ten o'clock."),
('M',"How did you solve that?"),
('F',"People told me to set an alarm, and I did, but I just turned it off. What works for me is a walk. At half past five I shut the laptop in a cupboard, put my coat on and go round the block. When I come back through the door, I've arrived home."),
('M',"Do you miss the office?"),
('F',"Parts of it. I certainly don't miss the train, which was crowded and usually late. What I miss is hearing other people. In the office you learn things by accident, because someone at the next desk is talking to a customer. New staff can't do that from their bedrooms, and I feel sorry for them."),
('M',"Has anything changed for your family?"),
('F',"My husband thinks I can take in every parcel for the whole street! But the good thing is breakfast. We used to eat standing up. Now I sit down with my daughters and we actually talk before school."),
('M',"Would you go back to the office full time?"),
('F',"No. Two days a week would suit me nicely, if they offered it. Five days, never again. I've got used to choosing when I put the washing on.")],
q=[
q(None,'Why did Helen start working from home?','Her company needed to use less office space.',['She asked her manager if she could do it.','She wanted more time to look after her children.'],'inference','Şirket para için bir katı boşaltmış, kendisi gönüllü olmamış: "The company gave up one floor".'),
q(None,'What did Helen find difficult during the first month?','finishing work at the end of the day',['keeping the children quiet while she worked','not watching television during work hours'],'detail','Çocuklar okulda, televizyon kapalı; zor olan bırakmaktı: "The difficulty was stopping".'),
q(None,'What helps Helen to separate work from home life now?','going out for a short walk',['setting an alarm on her phone','working in a different room'],'detail','Alarm işe yaramamış; yürüyüş işe yarıyor: "What works for me is a walk".'),
q(None,'What does Helen miss about the office?','picking up information from the people around her',['travelling to work by train with her colleagues','having her own desk where she can talk to customers'],'inference','Treni özlemiyor; yan masadakini duyarak öğrenmeyi özlüyor: "you learn things by accident".'),
q(None,'How does Helen feel about returning to the office?','She would be happy to go for part of the week.',['She would like to work there every day again.','She does not want to go there at all any more.'],'attitude','Haftada iki gün uyar, beş gün asla: "Two days a week would suit me nicely".'),
]),
'L4':dict(t='Welcome to the film club',sc=[('F2',
"Good evening, and welcome to the Riverside Film Club. My name's Carla, and I've been running the club since it began. It's lovely to see so many new faces. "
"We meet every Wednesday, upstairs in the old library. The doors open at seven, and the film starts at half past, so please don't be late. If you come in after it's begun, use the back door, which is quieter. "
"Joining costs twenty pounds for the year, and students pay half. That money pays for the films and the heating. You don't need to buy tickets on the night. "
"We can seat sixty people. The chairs are not very soft, I'm afraid, so a lot of members bring a cushion. You're welcome to bring your own snacks as well, but please choose something that isn't noisy. "
"After the film, those who want to can stay and talk about it for half an hour. Nobody has to speak. Some of our members just listen and drink their tea. "
"Finally, you choose what we watch. There's a green box by the entrance, so write the title of a film on a piece of paper and drop it in. At the end of each month we count them, and the most popular one is shown.")],
notes=[
('The club meets every ___ evening.','Wednesday','Toplantı günü: "We meet every Wednesday".',['Monday','Sunday']),
('Come in late through the ___ door.','back','Film başladıysa arka kapı: "use the back door".',['black','side']),
('A year\'s membership costs ___ pounds.','twenty','Yıllık ücret: "Joining costs twenty pounds".',['twelve','thirty']),
('Many members bring a ___ to sit on.','cushion','Sandalyeler sert olduğu için: "a lot of members bring a cushion".',['kitchen','curtain']),
('Put film ideas in the ___ box.','green','Girişteki kutu: "There\'s a green box by the entrance".',['grey','clean']),
]),
'L5':dict(t='My first day at work',ins='Beş kişi ilk iş gününü anlatıyor. Her konuşmacı için o gün başına ne geldiğini seç.',speakers=[
('M',"I was so afraid of being late that I caught the first bus of the morning. The office didn't open until nine, so I walked round the car park again and again. When the manager finally came with the keys, my feet were frozen.",'got there long before it was necessary','Ofis açılmadan çok önce gitmiş ve dışarıda beklemiş: "The office didn\'t open until nine".'),
('F',"Everyone was kind, and they'd put my name on a desk. The trouble was the coffee machine and the printer. I pressed every button on that printer, and it just made sad little noises. By lunchtime I'd produced one page, and it was upside down.",'had trouble using some equipment','Yazıcının her tuşuna basmış ama doğru dürüst çıktı alamamış: "I pressed every button on that printer".'),
('M2',"I'd expected to sit alone at lunch. Then the woman from the accounts office stared at me and asked if I'd grown up in Hill Street. She used to live next door to us! She remembered me in short trousers, and she told the whole table.",'met a person from the past','Muhasebedeki kadın eski komşusu çıkmış: "She used to live next door to us".'),
('F2',"The email said the shop was a relaxed place, so I wore jeans and my old trainers. I got there right on time and found everybody in smart black clothes. A big company was visiting that day. I spent most of it standing behind a shelf.",'felt badly dressed for the day','Herkes şık giyinmişken o kot ve eski ayakkabıyla: "found everybody in smart black clothes".'),
('F3',"I thought I'd just watch for a week. At about ten, the man who was training me went home with a headache, and the phone rang. There wasn't anyone else. So I answered it, took three orders and hoped I was writing them down correctly.",'had to manage without any help','Eğiten kişi eve gitmiş, telefonlara tek başına bakmış: "There wasn\'t anyone else".'),
]),
}
