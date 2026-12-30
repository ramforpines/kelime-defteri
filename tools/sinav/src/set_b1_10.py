# -*- coding: utf-8 -*-
# Çalışma 10 (B1) · koşuya başlamak / yeni alışveriş merkezi / yemek yapmayı nasıl öğrendikleri
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':10,
'L1':dict(t='Listen for the detail',q=[
q([('F',"I'd like to sign up for the language exchange, please. When is it?"),('M',"It used to be on Wednesdays, but the hall's taken then by a dance group. Now it's every Friday at six. There's also a children's session on Saturday mornings, if you've got any little ones.")],
  'When is the language exchange for adults?','on Fridays',['on Wednesdays','on Saturdays'],'detail','Eskiden çarşamba, cumartesi çocuklar için; yetişkinlerinki cuma: "Now it\'s every Friday at six".'),
q([('M2',"Gran, Dad says you need something from the chemist's."),('F2',"That's kind, Leo, but your aunt brought my medicine this morning. I've got plenty of bread too. What I can't manage is the step ladder. The light in the hall has gone, and I need a new bulb put in.")],
  'What does the grandmother want Leo to do?','change a light bulb',['collect her medicine','buy a loaf of bread'],'inference','İlaç gelmiş, ekmek var; koridordaki ampul değişecek: "I need a new bulb put in".'),
q([('F3',"Thank you for calling Parkside Cinema. Because of a problem with the roof, screen two is closed this weekend. The children's film will be shown in screen one at the same time. Tickets you've already bought are still good, so there's no need to change them.")],
  'What has changed at the cinema this weekend?','the room where one film is shown',['the time when a film begins','the price of a children\'s ticket'],'inference','İki numaralı salon kapalı, film aynı saatte bir numarada: "will be shown in screen one at the same time".'),
q([('M',"Is that a new coat, Irene?"),('F',"No, it's years old. I've had the buttons changed, that's all. These are wooden ones I found at the market. I nearly gave the coat away, because the old plastic ones kept falling off.")],
  'What is new about the woman\'s coat?','its buttons',['its pockets','its colour'],'detail','Mont eski; yalnız düğmeler değişmiş: "I\'ve had the buttons changed".'),
q([('M3',"Have you decided where to put the piano, love?"),('F2',"Not by the window, because the sun would damage it. I did want it in our daughter's room, but it won't go up the stairs. So it'll have to stand in the dining room, and we'll eat a bit closer together.")],
  'Where is the piano going to be?','in the dining room',['next to the window','in the girl\'s bedroom'],'detail','Pencere güneşli, merdivenden çıkmıyor; yemek odasında duracak: "stand in the dining room".'),
]),
'L2':dict(t='What is the speaker\'s point?',q=[
q([('F',"How was the job fair, Chris? Worth the journey?"),('M',"I didn't find a job, if that's what you mean. Half the tables had run out of leaflets by the time I arrived. But I got talking to a woman who repairs lifts, and now I know what I want to train for.")],
  'What does Chris think about the job fair?','It was useful to him after all.',['It was a complete waste of time.','It was the best organised he has seen.'],'attitude','İş bulamamış ama ne eğitimi istediğini anlamış: "now I know what I want to train for".'),
q([('M2',"Hello, Mrs Lane, it's Owen from the watch shop. I've had a look at your watch. A new part would cost nearly as much as the whole thing is worth. I can do it, of course, but I wanted to check with you before I order anything.")],
  'Why is Owen calling Mrs Lane?','to ask if she still wants the repair',['to say that her watch is now ready','to try to sell her a new strap'],'purpose','Tamir pahalı; sipariş vermeden önce onay istiyor: "I wanted to check with you".'),
q([('F2',"I've got to give a talk to the whole office, and my slides are full of numbers."),('M',"How many of them do people need to remember? Two? Then show two. Put the rest on a sheet they can read afterwards. If they're reading the screen, they aren't listening to you.")],
  'What does the man advise?','showing only the most important figures',['reading all the numbers out very slowly','giving out the sheets before the talk'],'inference','Akılda kalması gereken iki sayıysa yalnız onları göstermesini söylüyor: "Then show two".'),
q([('M3',"Are you going to take the flat on Mill Road, Nina?"),('F3',"I want to. It's light, and it's five minutes from work. But I've added it up three times, and after the rent there'd be hardly anything left. I'm going to look at two more before I say yes to anyone.")],
  'What is Nina\'s problem with the flat?','It costs more than she can easily pay.',['It is too far away from her office.','It does not get enough light inside.'],'inference','Aydınlık ve yakın ama kiradan sonra para kalmıyor: "there\'d be hardly anything left".'),
q([('F',"Grandad, don't you mind that the bus doesn't stop outside any more?"),('M2',"I grumbled for a week. Now I walk to the corner, and on the way I see the man with the dog and the woman at the flower shop. I talk to more people than I have in years.")],
  'How does the grandfather feel about the change now?','He has found something good in it.',['He is still extremely angry about it.','He has not noticed any difference.'],'attitude','Başta söylenmiş ama yürürken insanlarla konuşuyor: "I talk to more people than I have in years".'),
]),
'L3':dict(t='It is never too late to run',sc=[
('M',"I'm joined today by Sandra Kowalski, a bus company clerk who started running at the age of forty-five. Sandra, what got you going?"),
('F',"I wish I could say it was my doctor, or a wish to be healthy. It was a lift. The one in our building broke, we're on the fifth floor, and I had to stop twice on the stairs with the shopping. My daughter, who's twelve, waited at the top looking really worried. That evening I dug out an old pair of trainers."),
('M',"What was the first run like?"),
('F',"Short! I thought I'd go round the park, and I managed about a minute. I sat on a bench and pretended to tie my shoe. So I downloaded a plan that mixes running and walking, and followed it three times a week. You run for one minute, walk for two, and slowly it changes round. By the eighth week I could run for twenty minutes without stopping."),
('M',"Did you ever want to give up?"),
('F',"In November. It was dark when I left work and it rained constantly. What saved me was a woman at number twenty called Bev. We agreed to meet at seven. You can stay in bed with a clear conscience when nobody's waiting, but not when Bev's standing under a street lamp in the rain. We're still going, and we argue about films the whole way."),
('M',"Did you spend a lot on equipment?"),
('F',"Only on shoes, and I'd tell anyone to do that. Go to a proper shop where they watch you walk. They're not cheap, but bad ones will hurt your knees, and then you'll stop. The rest can be any old T-shirt."),
('M',"What's changed since you started?"),
('F',"I haven't lost much weight, if that's what people expect. But I sleep right through the night, which I hadn't done for years. And I don't get so cross on the phone at work."),
('M',"Are you going to run a marathon?"),
('F',"Everyone asks that. No. I've done five kilometres, and in April I'm going to try ten. That's far enough to be proud of and short enough to be home for lunch.")],
q=[
q(None,'What made Sandra decide to start running?','finding it hard to climb the stairs',['being told to by her own doctor','wanting to run with her daughter'],'inference','Asansör bozulunca merdivende iki kez durmak zorunda kalmış: "I had to stop twice on the stairs".'),
q(None,'What happened the first time Sandra went running?','She had to stop very soon.',['She hurt her foot on a bench.','She ran right round the park.'],'inference','Yaklaşık bir dakika koşup banka oturmuş: "I managed about a minute".'),
q(None,'What helped Sandra to continue in November?','having someone expecting her',['moving her runs to the morning','buying clothes for wet weather'],'inference','Bev ile sözleşmiş; biri bekleyince yatakta kalamıyor: "We agreed to meet at seven".'),
q(None,'What does Sandra recommend spending money on?','a good pair of running shoes',['a warm and waterproof jacket','a running plan from a shop'],'detail','Yalnız ayakkabıya para harcamış ve bunu öneriyor: "Only on shoes".'),
q(None,'What change has Sandra noticed since she started?','Her sleep is much better.',['She is a great deal thinner.','Her job is now more interesting.'],'detail','Fazla kilo vermemiş ama gece deliksiz uyuyor: "I sleep right through the night".'),
]),
'L4':dict(t='Opening day at the new shopping centre',sc=[('F2',
"Good morning, and welcome to the Harbour Walk shopping centre. We're delighted to open our doors for the very first time today. My name's Joanna, I'm the manager, and before you go in, here's some information. "
"There are fifty shops on three floors. On the ground floor you'll find the supermarket and the chemist's. Clothes and shoes are on the first floor, and the second floor is where you can eat. "
"If you've come by car, parking is free for the first three hours. If you've come by bus, the number twelve now stops right outside the main entrance. "
"For families, there's a play area next to the bookshop, where children under eight can climb and slide while you watch from a comfortable seat. "
"We've also got something a bit unusual. On the roof there's a small garden with benches and a view of the sea. It's open until sunset, and you don't have to buy anything to sit there. "
"Today only, the first two hundred visitors will get a free cloth bag, and at noon the school band will be playing by the fountain. "
"If you lose anything, or anyone, please go to the information desk, beside the lifts. Enjoy your visit.")],
notes=[
('The new centre has ___ shops.','fifty','Dükkân sayısı: "There are fifty shops".',['fifteen','sixty']),
('Clothes are sold on the ___ floor.','first','Kat planı: "Clothes and shoes are on the first floor".',['third','fourth']),
('Parking costs nothing for the first ___ hours.','three','Ücretsiz otopark süresi: "free for the first three hours".',['thirteen','four']),
('There is a garden on the ___.','roof','Alışılmadık bölüm: "On the roof there\'s a small garden".',['route','hill']),
('Early visitors will receive a free ___.','bag','İlk iki yüz ziyaretçiye: "a free cloth bag".',['badge','back']),
]),
'L5':dict(t='How I learnt to cook',ins='Beş kişi yemek yapmayı nasıl öğrendiğini anlatıyor. Her konuşmacı için nasıl öğrendiğini seç.',speakers=[
('F',"My mother wouldn't let anyone into her kitchen. But every August I was sent to the village, and the old lady there put a spoon in my hand. She never weighed a thing. Flour till it feels right, she said, and after six summers it did.",'from someone of an older generation','Her ağustos gönderildiği köydeki yaşlı kadın öğretmiş; yıllarca yanında pişirmiş: "the old lady there put a spoon in my hand".'),
('M',"I left home knowing how to boil water. For a year I burnt something most evenings, and my flatmates opened windows without saying a word. Nobody showed me anything. I just noticed what had gone wrong and did it differently the next night.",'by making mistakes on my own','Kimse göstermemiş; yanlışı görüp ertesi gün düzeltmiş: "Nobody showed me anything".'),
('M2',"I took a summer job washing plates at a hotel. When it got busy, the chef would shout for someone to chop onions, and I was the nearest. By September I was making the sauces. I hadn't meant to learn anything at all.",'while working in a professional kitchen','Otelde bulaşıkçıyken aşçıya yardım ede ede öğrenmiş: "washing plates at a hotel".'),
('F2',"When my husband gave up work, I signed up for ten Monday evenings at the college. We had proper aprons and a teacher who made us taste everything. I was the oldest there, and I'm ashamed to say I did all my homework.",'by attending organised lessons','Kolejde on pazartesi akşamlık kursa yazılmış: "ten Monday evenings at the college".'),
('F3',"Most nights I prop the tablet against the sugar jar and follow a young man with very clean hands. I stop him, go back, watch the tricky bit and stop him again. My father says it isn't real learning, but he's had two helpings of my fish pie.",'by watching videos at home','Tableti dayayıp videoyu durdura durdura izliyor: "I prop the tablet against the sugar jar".'),
]),
}
