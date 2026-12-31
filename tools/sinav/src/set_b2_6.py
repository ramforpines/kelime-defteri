# -*- coding: utf-8 -*-
# B2 Çalışma 6 (dinleme): sosyal medyaya ara / dijital beceriler atölyesi / çevrimiçi gruptan kazanılan
D=lambda s:[tuple(x.split(': ',1)) for x in s.split(' | ')]
E=lambda e:e.replace('{','"').replace('}','"')
def Q(sc,q,right,wrong,tg,e):
    d=dict(q=q,right=right,wrong=wrong,tg=[tg],e=E(e))
    if sc:d['sc']=D(sc)
    return d
S={'lv':'B2','n':6,
'L1':dict(t='Small decisions',q=[
Q("F: Did you get the costume finished for the school play? | M: Just about. I'd meant to sew it, but after an hour I'd produced one sleeve. Buying one would've cost more than the tickets for the whole family. In the end my neighbour, who used to work in a theatre, lent me a cloak, and all I had to do was shorten it with safety pins.",
 'How did the man get the costume?','He borrowed it from a neighbour.',['He sewed it himself at home.','He bought it from a theatre shop.'],'detail','Dikmeyi başaramamış, satın almak pahalı; komşu ödünç vermiş: {lent me a cloak}.'),
Q("M: Good evening, and apologies for the delay. The pianist is here, and so is the piano, which some of you were worried about. What we're still waiting for is the singer, whose train was held outside the station for half an hour. She's now in a taxi. Rather than leave you in silence, we'll start with the two piano pieces that were planned for after the interval.",
 'Why is the concert programme changing?','The singer has not arrived yet.',['The piano has not been delivered.','The pianist was delayed by a train.'],'detail','Piyano ve piyanist hazır, şarkıcı yolda: {What we\'re still waiting for is the singer}.'),
Q("F: Are you still taking the car to the airport? | M: I checked the parking, and a week there costs almost as much as the flight. My brother offered to drive us, which was kind, but his shift doesn't finish until six and we have to check in by five. So we'll get the coach from the square. It takes longer, but it drops us right at the door.",
 'How will the man travel to the airport?','by coach from the town square',['in his own car','with his brother after work'],'detail','Otopark pahalı, kardeşinin vardiyası geç bitiyor: {we\'ll get the coach from the square}.'),
Q("M: You've had your hair cut! | F: Only because the dentist was running late. I had an hour to kill, it was pouring, and the salon next door had a free chair. I'd been putting it off since spring. I went in for a trim and came out with about half of what I had before. I keep reaching for something that isn't there.",
 'Why did the woman have her hair cut today?','She had time to fill while waiting.',['She had booked it back in the spring.','She wanted a new look for the dentist.'],'inference','Dişçi gecikince boş kalmış, yağmur yağıyormuş: {I had an hour to kill}.'),
Q("F: Right, the soil's ready. Are these the bulbs? | M: Those are onions from the kitchen, Mum. The bulbs are in the paper bag, or they were. I left it on the step, and the dog's been taking a great interest. | F: Well, count them. If there are fewer than twenty, we'll plant the front bed and forget about the pots until I can get some more.",
 'What will they do if some bulbs are missing?','fill the front bed and leave the pots',['plant onions in place of the bulbs','go and buy more before they begin'],'detail','Soğanlar yirmiden azsa önce ön tarh, saksılar sonra: {we\'ll plant the front bed}.'),
]),
'L2':dict(t='What is really meant',q=[
Q("M: I've been offered a place on the night course after all. | F: That's brilliant! You don't look very pleased. | M: I am. It's just that I'd got used to the idea of not getting in. I'd made other plans for my Tuesdays and Thursdays, and now I've got to find out whether I'm actually capable of doing the thing I kept saying I wanted.",
 'How does the man feel about the news?','glad but nervous about what comes next',['disappointed that he must go in the evenings','certain that he has made the wrong choice'],'attitude','Memnun ama gerçekten yapabilecek mi diye düşünüyor: {whether I\'m actually capable}.'),
Q("F: Did you tell the builder you don't like the tiles? | M: He's already laid half of them. | F: Which means he hasn't laid the other half. If you say something this morning, it's an awkward five minutes. If you wait, you'll be having that awkward five minutes with yourself every time you take a shower, for years.",
 'What is the woman encouraging the man to do?','speak up before the work goes further',['wait and see how the finished wall looks','find another builder to lay the rest'],'purpose','Yarısı henüz döşenmemiş, bu sabah söylesin: {If you say something this morning}.'),
Q("M: This is a message for Mrs Adeyemi from Northfield Library. The book you asked us to find has arrived from another branch. Unfortunately, someone else has requested it too, so we won't be able to renew it at the end of the three weeks. I mention it now because I noticed it's rather long, and you may want to choose a quieter time to collect it.",
 'Why does the man mention the other request?','so that she can plan when to read it',['to ask her to give up her turn','to explain why the book arrived late'],'purpose','Süre uzatılamayacağı için uygun zamanda alsın diye: {you may want to choose a quieter time}.'),
Q("F: Your son's team lost again, I hear. | M: Seven goals to one. He was in goal. | F: Oh, poor thing. Was he upset? | M: I was all ready with a speech about effort, and he got in the car and asked if I'd seen the one he stopped. He described it from three different angles. He hasn't mentioned the other seven.",
 'What can we understand about the boy?','He is proud of one thing he did well.',['He blames the others for the defeat.','He is thinking of giving up his position.'],'inference','Yenilgiyi değil kurtardığı şutu anlatıyor: {asked if I\'d seen the one he stopped}.'),
Q("M: How was the walking holiday with Priya? | F: Lovely, though we walk at completely different speeds. She stops at every gate to look at something, and I like to get there. The first day I kept waiting and sighing. By the third I'd started seeing what she was looking at, and I'm afraid it was me holding us up at a bridge.",
 'How did the woman\'s attitude change during the holiday?','She began to enjoy going slowly.',['She grew more impatient with her friend.','She decided to walk alone in future.'],'attitude','Üçüncü gün köprüde oyalanan o olmuş: {it was me holding us up}.'),
]),
'L3':dict(t='A month offline',sc=D(
"M: Today I'm talking to Nadia Okafor, a physiotherapist who recently spent a month without any social media. Nadia, what led to that? | "
"F: I'd like to say I'd read something wise, but it was a queue. I was waiting at the chemist's and my phone had died, and I honestly didn't know what to do with my face. I stood there feeling almost anxious, over four minutes. That struck me as ridiculous. I'm a grown woman who treats nervous patients all day and tells them to sit quietly and breathe. | "
"M: So you deleted everything? | "
"F: I removed the apps from my phone and told a few people they'd have to ring or text. I didn't close any accounts. I wasn't trying to make a statement; I wanted to find out what I'd miss. | "
"M: And what was the first week like? | "
"F: Restless. My thumb kept going to the place where the icon used to be. What surprised me was that I wasn't longing for anything in particular. There was no person or page I was dying to check. It was just the movement. It was like reaching for a light switch in a house you've moved out of. | "
"M: Did you get lots of extra time? | "
"F: Less than you'd expect. It didn't arrive in one lump that I could use to write a novel. It came in scraps, two minutes here, five there, and mostly I just looked out of the bus window. But I did start finishing magazine articles. I also noticed that I was less irritated at bedtime, though I can't prove that was the reason. | "
"M: Was there a downside? | "
"F: A real one. My running club arranges everything in an online group, and they changed the meeting place one Saturday. I stood outside the wrong gate for half an hour. Nobody had forgotten me on purpose, but it's easy to drop out of a group's mind when you're not where it talks. | "
"M: Some listeners may feel they ought to do the same. | "
"F: I'd be wary of the word ought. A friend of mine is housebound, and those groups are most of her company. For her a month off would be a punishment. The question isn't whether it's good or bad but whether you're choosing it. | "
"M: And now the month's over? | "
"F: I've put two of the apps back, but only on my laptop. I have to sit down and open it, and that tiny bit of effort turns out to be enough. About half the time I can't be bothered. I'm not claiming to be a new person. I just like deciding, instead of finding I've already opened it."),
q=[
Q(None,'What made Nadia decide to take a break?','feeling lost with nothing to look at',['an article she had read on the subject','the amount of time she spent in queues'],'detail','Eczane kuyruğunda telefonu kapanınca ne yapacağını bilememiş: {I honestly didn\'t know what to do with my face}.'),
Q(None,'What surprised Nadia in the first week?','She missed the habit more than the content.',['Her friends stopped getting in touch.','She longed to know what one person was doing.'],'inference','Belirli bir kişi ya da sayfa değil, yalnızca hareket: {It was just the movement}.'),
Q(None,'What does Nadia say about the time she gained?','It came in small pieces.',['It let her start writing a book.','It was mostly spent with magazines.'],'detail','Zaman iki beş dakikalık parçalar halinde gelmiş: {It came in scraps}.'),
Q(None,'What problem did Nadia experience?','She missed a change to a club arrangement.',['Her club decided to leave her out.','She forgot which day her club was meeting.'],'detail','Buluşma yeri değişmiş, haberi olmamış: {I stood outside the wrong gate}.'),
Q(None,'What is Nadia\'s advice about taking a break?','It depends on the person\'s situation.',['Everyone should try it at least once.','It is unwise for people who join clubs.'],'attitude','Evden çıkamayan arkadaşı için ceza olurdu: {whether you\'re choosing it}.'),
]),
'L4':dict(t='Digital skills workshop',sc=D(
"M: Good afternoon, and welcome. I'm Owen, and I'll be running these workshops with my colleague Beth. There are five sessions, on Tuesday afternoons, and each one stands alone, so don't panic if you have to miss one. Today we're dealing with photographs: how to find them, sort them and, crucially, how not to lose three thousand of them when your phone falls in the sink. Next week is online forms, the sort you need for a doctor's appointment or a parking permit. Week three is video calls. Week four, which is always full, is about passwords, and week five is whatever you've asked for. There's a box on the windowsill for your suggestions. You're welcome to bring your own device, and I'd encourage it, because it's far more useful to learn on the thing you'll be using at home. If you haven't got one, we can lend you a tablet for the session. Please bring your charger, as ours have a habit of walking. Now, one rule. Beth and I will never take the phone out of your hand and do it for you. We'll sit next to you and talk you through it, however long it takes. It's slower, but you'll remember it. There's tea at half past three, and the handouts are in large print. If you want extra help afterwards, we have a drop-in hour on Friday mornings."),
notes=[
('This week\'s topic is ___.','photographs',E('Bugünkü konu fotoğraflar: {Today we\'re dealing with photographs}.'),['paragraphs','phone bills']),
('In week four they learn about ___.','passwords',E('Dördüncü hafta parolalar: {Week four ... is about passwords}.'),['passports','postcards']),
('Put your suggestions in the box on the ___.','windowsill',E('Öneri kutusu pencere pervazında: {a box on the windowsill}.'),['window seat','wheelchair']),
('A ___ can be borrowed for the session.','tablet',E('Cihazı olmayana tablet veriliyor: {we can lend you a tablet}.'),['table','ticket']),
('Extra help is offered on ___ mornings.','Friday',E('Ek yardım cuma sabahı: {on Friday mornings}.'),['Sunday','Thursday']),
]),
'L5':dict(t='What the group gave me',ins='Beş kişi üye oldukları bir çevrimiçi gruptan ne kazandıklarını anlatıyor. Her konuşmacı için en önemli kazancı seç.',speakers=[
('F',"I joined a baking group when my sourdough kept collapsing. They did fix that, within a day. But what I really got was permission to fail in public. People post photos of dreadful loaves and everyone cheers. I'd spent my whole life only showing things once they were right. Last week I put up a loaf as flat as a plate, and laughed.",
 'becoming less afraid of my mistakes being seen',E('Kötü ekmek fotoğraflarını herkes alkışlıyor: {permission to fail in public}.')),
('M',"It's a group for people who fix old radios. I'm seventy-three, and I'd assumed I had nothing left that anyone particularly wanted. Then a lad in another country couldn't trace a fault, and I talked him through it. Now I get two or three questions a week, and I shave before breakfast again. My daughter says I talk about him at dinner.",
 'feeling that I am still useful',E('Kimsenin ona ihtiyacı yok sanıyormuş; şimdi soru geliyor: {nothing left that anyone particularly wanted}.')),
('F2',"We're all parents of children who won't sleep. Nobody's solved it, and I've stopped expecting that. But at three in the morning there's always somebody else awake saying, yes, mine too. It doesn't get my daughter to sleep. It does stop me thinking I'm the only one getting it wrong, which is what I believed for most of last winter.",
 'the relief of knowing others are in my position',E('Sorun çözülmemiş ama yalnız olmadığını biliyor: {yes, mine too}.')),
('M2',"I went in for advice on an allotment, what to plant and when. A woman noticed from my pictures that we were about two streets apart. We met to swap seedlings, and now there are five of us who have lunch on Sundays. I'd lived here six years without knowing a soul. My beans are still a disaster, by the way.",
 'friendships with people who live nearby',E('Yakında oturanlarla tanışmış: {we were about two streets apart}.')),
('F3',"Mine is a group that practises Spanish. My grammar's no better, if I'm honest. But I signed up to lead a discussion once, because nobody else would, and it forced me to prepare. I've done it every month since, and last spring I applied to chair meetings at work, which I'd never have dared. I was always the one at the back, hoping not to be asked.",
 'the confidence to take the lead elsewhere',E('Tartışma yönetmek işte toplantı başkanlığına cesaret vermiş: {I applied to chair meetings at work}.')),
]),
}
