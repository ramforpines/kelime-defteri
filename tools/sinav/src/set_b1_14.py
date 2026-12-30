# -*- coding: utf-8 -*-
# B1 Çalışma 14 · dinleme: çocuklarla tatil, spor salonu, sınav stresi
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':14,
'L1':dict(t='Listen for details',q=[
 q([('M',"How many chairs do we need for Sunday? Ten?"),('F',"Let me think. I invited eight people, plus you and me. But Carlos can't come now, and his wife's staying at home with him. So that makes eight altogether, and we've already got six.")],
   'How many people will be there on Sunday?','eight',['six','ten'],'detail','On kişiden iki kişi düşüyor: "that makes eight altogether".'),
 q([('F2',"Excuse me, I'm looking for the post office. Is it next to the bank?"),('M2',"It used to be, but it moved last spring. Go past the bank and turn left at the chemist's. You'll see it opposite the cinema. If you reach the petrol station, you've gone too far.")],
   'Where is the post office now?','opposite the cinema',['next to the bank','by the petrol station'],'detail','Geçen bahar taşınmış: "You\'ll see it opposite the cinema".'),
 q([('F3',"Before you go, class, listen. Your history projects were due this Friday, but the printer in the library is broken, so you can hand them in on Monday. The test on Wednesday hasn't changed, so please don't forget to revise.")],
   'When must the students give in their projects?','on Monday',['on Wednesday','on Friday'],'detail','Yazıcı bozuk olduğu için: "you can hand them in on Monday".'),
 q([('M',"Did you have the fish? It's what this restaurant's famous for."),('F',"I wanted to, but there was none left by the time we ordered. Ben had the steak and said it was a bit tough. I chose the mushroom pasta, and I'd happily eat it again tomorrow.")],
   'What did the woman eat?','pasta',['fish','steak'],'detail','Balık bitmiş, bifteği Ben yemiş: "I chose the mushroom pasta".'),
 q([('M3',"Hi, it's Dad. I'm at the supermarket. You asked for shampoo, and I've got it. I couldn't find your batteries, so I'll try the shop by the station. And you don't need to buy milk, because I've already put two bottles in the trolley.")],
   'What does Dad still need to find?','batteries',['shampoo','milk'],'inference','Şampuan ve süt tamam: "I couldn\'t find your batteries".'),
]),
'L2':dict(t='Opinions and aims',q=[
 q([('F',"You've changed your phone!"),('M',"My daughter made me. She was tired of my old one dying in the middle of our calls. The camera's amazing, I admit, but I still can't find half the things I want. I spent ten minutes yesterday looking for the alarm.")],
   'How does the man feel about using the new phone?','a bit confused',['very confident','completely bored'],'attitude','Kamerayı beğeniyor ama aradığını bulamıyor: "I still can\'t find half the things I want".'),
 q([('M2',"Good afternoon. This is Green Lane Library. The book you asked for has arrived, and we'll keep it for you until the twentieth. Please bring your library card. There's nothing to pay, but if you can't come, do let us know.")],
   'Why is the library calling?','to say a book is ready',['to ask for a late payment','to report a lost card'],'purpose','İstenen kitap gelmiş: "The book you asked for has arrived".'),
 q([('F2',"I'm going to paint the whole kitchen dark green this weekend."),('M3',"It could look lovely. But you've only got that one small window. Why don't you paint a piece of card first and leave it on the wall for a few days?")],
   'What does the man think the woman should do?','test the colour first',['choose a bigger kitchen','paint it next year'],'inference','Önce bir karton boyayıp duvarda denemesini öneriyor: "paint a piece of card first".'),
 q([('M',"How did your son get on at swimming today?"),('F3',"He swam a whole length without stopping! Last month he wouldn't even put his face in the water. I had to hide behind my towel, because I didn't want him to see me crying.")],
   'How does the woman feel about her son?','proud',['worried','sorry'],'attitude','Oğlunun ilerlemesine duygulanmış: "He swam a whole length without stopping".'),
 q([('F',"Are you coming camping with us again this year, Luis?"),('M2',"Last year my tent filled with water, something bit my ankle and I slept in the car. I had a wonderful time watching you all cook breakfast, but I think I'll just join you for the day.")],
   'What does Luis mean?',"He won't stay the night.",["He won't go there at all.",'He will bring a new tent.'],'inference','Sadece gündüz katılacak: "I\'ll just join you for the day".'),
]),
'L3':dict(t='Holidays with children',sc=[
 ('F',"On today's programme we have Marek Novak, a father of three who writes about family travel. Marek, are holidays with children really relaxing?"),
 ('M',"If by relaxing you mean reading on a beach all afternoon, then no. My youngest is four. But they can be very happy times, as long as you stop expecting the holiday you had before you had children."),
 ('F',"What mistake did you make at the beginning?"),
 ('M',"Planning too much. On our first trip abroad I had a list of churches, markets and museums for every day. By the third morning the children were lying on the pavement, and my wife wasn't speaking to me. Now we choose one thing a day, and the rest just happens."),
 ('F',"How do you cope with long car journeys?"),
 ('M',"People always recommend films on a tablet, and we do use them at the end. But what works best for us is stopping every two hours at a playground, not at a petrol station. Ten minutes of running around saves an hour of crying."),
 ('F',"Do the children help to decide where you go?"),
 ('M',"They don't choose the country, because that depends on money. But each of them picks one activity. Last year our daughter chose a lighthouse. I'd never have thought of it, and it was the best day of the week."),
 ('F',"Is it necessary to go far?"),
 ('M',"Not at all. My son's favourite holiday was three nights in a wooden hut, forty minutes from our house. There was no television, and it rained. He still talks about it, mainly because we played cards in our pyjamas."),
 ('F',"Any final advice?"),
 ('M',"Take more socks than you think you need. And don't take hundreds of photos. Put the camera away and join in, or your children will only remember the back of your phone."),
],q=[
 q(None,'What does Marek think about family holidays?','They can be happy but different.',['They are always very tiring.','They should be quiet and restful.'],'attitude','Eskisi gibi olmasını beklemezsen güzel: "they can be very happy times".'),
 q(None,'What was wrong with the first trip abroad?','The plans were too full.',['The museums were closed.','The children became ill.'],'detail','Her güne uzun liste yapmış: "Planning too much".'),
 q(None,'What helps most on long drives?','stopping so they can play',['watching films on a tablet','eating at petrol stations'],'inference','İki saatte bir oyun parkında durmak: "stopping every two hours at a playground".'),
 q(None,'How do Marek\'s children take part in planning?','Each one chooses something to do.',['They decide which country to visit.','They work out how much to spend.'],'detail','Ülkeyi seçmiyorlar ama her biri bir etkinlik seçiyor: "each of them picks one activity".'),
 q(None,'Why does Marek talk about the wooden hut?','to show a short trip can be fun',['to complain about the rainy weather','to suggest bringing a television along'],'purpose','Uzağa gitmek şart değil: "My son\'s favourite holiday was three nights in a wooden hut".'),
]),
'L4':dict(t='A tour of the sports centre',sc=[('M',"Hi there, and welcome to Parkside Gym. I'm Jamal, and before you start I'd like to tell you a few things. We're open from six in the morning until ten at night on weekdays, and we close at eight at weekends. The changing rooms are downstairs. You can use any empty locker, but you'll need your own lock, because we don't provide them. If you forget one, you can buy one at reception for four pounds. The running machines are by the windows, and there's a thirty-minute limit when people are waiting. Our swimming pool is closed until June while the roof is repaired. In the meantime, members can use the sauna for free. There are classes every evening. Yoga is on Tuesdays, and the dancing class, which is very popular, is on Thursdays. Please book those online, because places go quickly. Finally, always wipe the machines after you've used them. You'll find paper and spray next to the door. One more thing: please wear clean indoor shoes, not the ones you've walked here in. If anything feels too heavy or a machine isn't working, just ask one of us.")],
 notes=[
 ('At weekends the gym closes at ___','eight','Hafta sonu kapanış: "we close at eight at weekends".',['nine','five']),
 ('Members need their own ___','lock','Dolap için: "you\'ll need your own lock".',['sock','cloth']),
 ('The pool is closed until ___','June','Havuzun açılış zamanı: "closed until June".',['July','January']),
 ('Members can use the ___ for free','sauna','Ücretsiz olan: "members can use the sauna for free".',['solarium','studio']),
 ('The dancing class is on ___','Thursdays','Dans dersi günü: "is on Thursdays".',['Wednesdays','Saturdays']),
]),
'L5':dict(t='Exam stress',ins='Beş kişi sınav stresiyle nasıl başa çıktığını anlatıyor. Her konuşmacının yöntemini seç.',speakers=[
 ('F',"The night before, I don't open a single book. I used to, and I'd find something I didn't know and panic until three in the morning. Now I have a warm bath, turn off my phone and I'm asleep by ten. You can't think with a tired head.",
  'I make sure I rest well.','Kitap açmıyor, erken uyuyor: "I\'m asleep by ten".'),
 ('M',"At the start of the month I draw a big calendar and put one small topic in each box. When I cross one off, I can see that I'm getting somewhere. It's the huge, shapeless pile of work that frightens me, not the exam itself.",
  'I divide the work into small parts.','Konuları takvim kutularına bölüyor: "put one small topic in each box".'),
 ('F2',"Three of us meet at Ana's house on Saturdays. We ask each other questions and explain things we've understood. Half the time somebody else is worried about exactly the same thing, and then it doesn't seem so bad. We usually order a pizza afterwards.",
  'I study together with friends.','Cumartesileri arkadaşlarıyla çalışıyor: "Three of us meet at Ana\'s house".'),
 ('M2',"When my head feels full, I put my trainers on and run round the park for half an hour. I don't think about chemistry at all while I'm out there. Afterwards I have a shower, sit down and find I can concentrate again.",
  'I do some physical exercise.','Parkta koşuyor: "run round the park for half an hour".'),
 ('M3',"I talk to my mum. She doesn't know anything about engineering, and she doesn't try to give advice. She just makes tea and listens while I complain. By the time the cup's empty, I usually feel much lighter and I'm ready to go back upstairs.",
  'I tell someone how I feel.','Annesine içini döküyor: "She just makes tea and listens".'),
]),
}
