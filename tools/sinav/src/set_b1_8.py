# -*- coding: utf-8 -*-
# Çalışma 8 (B1) · büyük şehre taşınmak / fotoğraf kursu / telefonu neye kullandıkları
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':8,
'L1':dict(t='Details of the day',q=[
q([('F',"Good morning. I'd like to send this parcel to my son. How long will it take?"),('M',"If you send it the ordinary way, about five days. There's a faster service that gets there tomorrow, but it's three times the price."),('F',"His birthday's on Saturday and today's Monday, so ordinary will do.")],
  'When should the parcel arrive by ordinary post?','in about five days',['by the next morning','in about three days'],'detail','Normal gönderim beş gün; yarın ulaşan hızlı servis seçilmiyor: "about five days".'),
q([('M',"Zoe, where have you put the scissors? They're not in the kitchen drawer."),('F2',"I had them for my art homework. I thought I'd left them on the desk in my room, but I've looked. Oh, I know! I cut some flowers for Mum. They're next to the vase in the hall.")],
  'Where are the scissors?','beside the vase in the hall',['in the drawer in the kitchen','on the desk in the girl\'s room'],'detail','Çekmecede ve masada yok; çiçek kestikten sonra vazonun yanında kalmış: "next to the vase in the hall".'),
q([('F3',"This is a message for Mr Patel. Your washing machine has arrived at our shop. Our driver can bring it on Wednesday or Friday, any time between nine and one. We can't come in the afternoons. Please ring us back and tell us which day suits you.")],
  'What does Mr Patel need to do?','choose a day for the delivery',['collect the machine himself','stay at home in the afternoon'],'inference','Dükkân getirecek, öğleden sonra gelemiyorlar; günü bildirmesi isteniyor: "tell us which day suits you".'),
q([('M2',"Was the match good last night?"),('M',"I didn't see it. My train stopped outside the station for nearly an hour, and by the time I got home it had finished. My wife was watching a cooking programme when I got in, but the match was over anyway.")],
  'Why did the man miss the match?','His train was delayed.',['He was busy cooking a meal.','His wife watched something else.'],'inference','Tren istasyon dışında bir saat beklemiş; eve geldiğinde maç bitmişti: "My train stopped outside the station".'),
q([('F',"Are you ready for the party? What are you wearing?"),('F2',"I was going to wear my green dress, but there's a mark on the front. My black trousers are too warm for a garden party. So it's the blue skirt, with my sister's white shirt, if she'll let me.")],
  'What is the second speaker going to wear to the party?','a blue skirt',['a green dress','black trousers'],'detail','Elbisede leke var, pantolon sıcak tutuyor; mavi etek giyecek: "it\'s the blue skirt".'),
]),
'L2':dict(t='Reading between the lines',q=[
q([('M',"Would you mind if I opened the window, or are you cold?"),('F',"Go ahead. Actually, I was going to ask you the same thing ten minutes ago, but you had your coat on, so I thought you must be freezing. I can hardly keep my eyes open in here.")],
  'What does the woman mean?','She would also like some fresh air.',['She would rather keep the room warm.','She wants the man to take off his coat.'],'inference','O da pencereyi açmayı soracakmış ve havasızlıktan uykusu geliyor: "I was going to ask you the same thing".'),
q([('F2',"Hi Kemal, it's Laura. Thanks so much for watering my plants while I was away. They've never looked better. I've brought you back a jar of honey from the village. Are you in this evening, so I can drop it round?")],
  'Why is Laura phoning Kemal?','to thank him and arrange a short visit',['to ask him to look after her plants','to invite him to stay in a village'],'purpose','Bitkiler için teşekkür ediyor ve bal getirmek istiyor: "Are you in this evening".'),
q([('M2',"I've been offered a weekend job at the cinema, Mum."),('F3',"Have you? Well, you'd meet people, and I know you want to save for a bike. Just remember your exams are in May. Why not ask if you can do Saturdays only until then?")],
  'What is the mother\'s opinion about the job?','It is fine if he still has time to study.',['He should refuse it because of his exams.','He ought to work there on both days.'],'attitude','İşe karşı değil ama sınavlar için yalnız cumartesi öneriyor: "ask if you can do Saturdays only".'),
q([('F',"How's your knee, Peter? Are you playing on Sunday?"),('M3',"The doctor says it's much better. I can walk on it without any trouble. But I've promised not to run until the end of the month, and for once I'm going to do what I'm told.")],
  'What is Peter saying about Sunday?','He is not going to play.',['He will play for a short time.','He has not decided what to do.'],'inference','Ay sonuna kadar koşmayacağına söz vermiş: "I\'ve promised not to run".'),
q([('M',"So, did you finish that thick book I lent you?"),('F',"I did, at two o'clock this morning. I nearly gave up after the first fifty pages, because there were so many names. But then I couldn't put it down. Has the writer done any others?")],
  'How does the woman feel about the book now?','She enjoyed it and would like to read more.',['She found it too long and hard to follow.','She is sorry that she did not finish it.'],'attitude','Başta zorlanmış ama sonra elinden bırakamamış ve yazarın başka kitabını soruyor: "I couldn\'t put it down".'),
]),
'L3':dict(t='From a village to the city',sc=[
('F',"My guest is Luis Ferreira, a young electrician who moved from a small village to the capital two years ago. Luis, why did you make the move?"),
('M',"Everyone expects me to say money. The pay is better, that's true, but the rent eats most of it. The real reason was that at home I'd done the same kind of job a hundred times. I wanted to work on big buildings and learn something new."),
('F',"What did you notice first when you arrived?"),
('M',"I'd visited before, so the tall buildings and the traffic didn't surprise me. What I couldn't get used to was that nobody said good morning. I greeted a man on the stairs, and he looked behind him to see who I was talking to."),
('F',"Was it difficult to find somewhere to live?"),
('M',"Very. I saw eleven rooms. One had no window, and another was two hours from my work. In the end a man I was doing a job for said his aunt had a room free. I'd never have found it on the internet."),
('F',"And how did you make friends?"),
('M',"Slowly. The people at work were friendly, but they went straight home to their families. I spent a lot of evenings alone. Then I joined a volleyball team. I'm not very good! But they needed a sixth player, and now I have dinner with four of them every week."),
('F',"What do you miss?"),
('M',"My mother's cooking, she'd want me to say. Honestly, it's the dark. In the village you can see thousands of stars. Here there's a street lamp right outside my window."),
('F',"Do you think you'll stay?"),
('M',"For five years or so. I'd like to go back one day and start my own business, because there's nobody in our area who can repair solar panels. But I'm not packing yet."),
('F',"Any advice for someone thinking of moving?"),
('M',"Save three months' rent before you go. And explore on foot at weekends, because that's how the city becomes yours.")],
q=[
q(None,'What was Luis\'s main reason for moving?','He wanted more varied experience.',['He needed to earn much more money.','He wanted to start his own business.'],'inference','Para değil; hep aynı işi yapmaktan sıkılmış, yeni şeyler öğrenmek istemiş: "I wanted to work on big buildings".'),
q(None,'What surprised Luis when he arrived in the capital?','People did not greet each other.',['The buildings were extremely tall.','The streets were full of traffic.'],'detail','Binalar ve trafik şaşırtmamış; alışamadığı şey kimsenin günaydın dememesi: "nobody said good morning".'),
q(None,'How did Luis find his room?','through someone he was working for',['by looking at pages on the internet','with the help of his own aunt'],'detail','İş yaptığı bir adamın teyzesinde boş oda varmış: "a man I was doing a job for".'),
q(None,'What does Luis say about making friends?','Joining a sports team helped him.',['His workmates often asked him to dinner.','He made friends easily from the start.'],'detail','İş arkadaşları eve gidiyormuş; voleybol takımına katılınca arkadaş edinmiş: "Then I joined a volleyball team".'),
q(None,'What are Luis\'s plans for the future?','to return home after some years',['to go back to the village this month','to live in the capital all his life'],'inference','Beş yıl kadar kalıp bir gün dönmek istiyor: "I\'d like to go back one day".'),
]),
'L4':dict(t='An evening photography course',sc=[('F2',
"Good evening, everyone, and welcome to Photography for Beginners. My name's Natalie. I worked for a local newspaper for twelve years, and now I teach. "
"We'll meet here in room four every Thursday, from half past six to half past eight. The course lasts for ten weeks. "
"First of all, please don't worry if you haven't got an expensive camera. A phone is perfectly good for the first few lessons. We're going to learn to look before we learn about buttons. The one thing I'd ask you to bring is a notebook, so you can write down what worked and what didn't. "
"In week one we'll study light, and in week two we'll photograph faces. You'll work in pairs, so be ready to sit still while your partner practises. "
"In week five we're going to the harbour early on a Saturday morning. It's usually windy there, so bring gloves. "
"Each week I'll set you a small task. This week it's doors. Take five pictures of five different doors, and send me your favourite by Monday. "
"At the end of the course we'll have an exhibition in the café downstairs. Everybody chooses one photograph, and the club pays for the frame. You only pay for the printing. Any questions?")],
notes=[
('The class meets in room ___.','four','Ders odası: "here in room four".',['nine','three']),
('Students should bring a ___.','notebook','Getirilmesi istenen tek şey: "bring is a notebook".',['textbook','cookbook']),
('In week two students will photograph ___.','faces','İkinci hafta konusu: "we\'ll photograph faces".',['places','vases']),
('For the trip to the harbour, bring ___.','gloves','Liman rüzgârlı: "so bring gloves".',['glasses','glue']),
('The subject of the first task is ___.','doors','İlk ödev: "This week it\'s doors".',['dogs','dolls']),
]),
'L5':dict(t='What I use my phone for',ins='Beş kişi telefonunu en çok neye kullandığını anlatıyor. Her konuşmacı için telefonun en çok ne işe yaradığını seç.',speakers=[
('M',"I hardly make calls, and I've got no patience for games. But I drive a van, and every day it's somewhere I've never been. The little voice tells me to turn left, and I turn left. Without it I'd spend half the morning asking people in the street.",'finding the way','Her gün bilmediği yerlere sürüyor, sesli yönlendirmeyle gidiyor: "The little voice tells me to turn left".'),
('F',"My daughter lives in Canada with her two boys. I used to wait for letters and look at the same photo for months. Now, on Sunday evenings, I prop the phone against the teapot and watch them eat their breakfast and argue.",'keeping in touch with family','Kanada\'daki kızı ve torunlarıyla görüntülü konuşuyor: "watch them eat their breakfast".'),
('M2',"I take the bus for forty minutes each way. I used to look at the news and get cross. These days I do my Italian. It gives me ten new words and makes me say them, very quietly, because the woman next to me stares.",'learning a language','Otobüste İtalyanca çalışıyor: "These days I do my Italian".'),
('F2',"If it isn't written down, it doesn't exist. Milk, the dentist, my nephew's birthday, the thing I promised my boss. I type it all in, and the phone buzzes at the right moment. I can't think how I managed with bits of paper in my pockets.",'remembering things','Her şeyi yazıyor, telefon zamanında uyarıyor: "I type it all in".'),
('F3',"I run a small flower stall, and people rarely carry coins now. They hold their card against my phone, it makes a happy noise, and that's that. In the evening I can see what I've sold. It's probably the best helper I've ever had.",'taking money from customers','Müşteriler kartlarını telefonuna tutarak ödüyor: "They hold their card against my phone".'),
]),
}
