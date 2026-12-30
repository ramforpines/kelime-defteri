# -*- coding: utf-8 -*-
# Çalışma 7 (B1) · öğretmenlik / yürüyüş grubu / alınan hediye
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':7,
'L1':dict(t='Plans and problems',q=[
q([('F',"Have you got the list for the picnic, Marco? What are you making?"),('M',"I offered to do sandwiches, but Julia's already bought bread and cheese for those. And Ahmed's bringing fruit. So I've been asked to make a big potato salad. I'd better find a bowl with a lid.")],
  'What is Marco going to take to the picnic?','a potato salad',['some sandwiches','some fresh fruit'],'detail','Sandviçi Julia, meyveyi Ahmed hallediyor: "I\'ve been asked to make a big potato salad".'),
q([('F2',"Excuse me, I think I left something here this morning. I was sitting at the table by the window."),('M2',"We've found a few things today. There's a black wallet and a child's hat."),('F2',"No, mine's an umbrella. No, wait, I've got that. It's my scarf, a long yellow one.")],
  'What is the woman looking for?','her scarf',['her wallet','her umbrella'],'detail','Şemsiyesi yanında, cüzdan onun değil; aradığı atkı: "It\'s my scarf, a long yellow one".'),
q([('M',"Hi, it's Uncle Rob. I was going to pick you up from football at five, but the car won't start. Don't walk home, it's getting dark. Your mum will collect you on her way from work, at about half past. Wait inside, by the changing rooms.")],
  'Who is going to take the child home?','the child\'s mum',['the child\'s uncle','a football coach'],'inference','Amcanın arabası çalışmıyor; anne işten dönerken alacak: "Your mum will collect you".'),
q([('F',"Is the library open on Monday? I need to print my history project."),('M3',"Not Monday, it's closed all day for painting. It's open tomorrow, but only until one, and you've got swimming. Why don't you go on Tuesday after school? It stays open until eight then."),('F',"All right, I will.")],
  'When will the girl go to the library?','on Tuesday',['on Monday','tomorrow morning'],'inference','Pazartesi kapalı, yarın yüzme var; salı okuldan sonra gidecek: "Why don\'t you go on Tuesday after school?".'),
q([('F2',"How was your camping weekend? Did the tent stay up this time?"),('M',"The tent was fine, and we had sunshine both days, which I didn't expect. It was the frogs. There's a pond just behind the field, and they sang all night. I don't think I slept for more than an hour.")],
  'What stopped the man sleeping?','the noise of some frogs',['the wind shaking the tent','heavy rain in the night'],'inference','Çadır sağlam, hava güneşli; arkadaki göletten kurbağalar bütün gece ötmüş: "they sang all night".'),
]),
'L2':dict(t='Why do they say it?',q=[
q([('F',"Good morning, this is a message for all parents. Because the heating in the main building isn't working, children should come to school tomorrow in warm clothes. Lessons will start at the usual time, and hot soup will be served at lunch.")],
  'What is the purpose of this message?','to say children should dress warmly',['to say that lessons will begin later','to ask parents to repair the heating'],'purpose','Kalorifer bozuk, çocuklar kalın giyinmeli: "should come to school tomorrow in warm clothes".'),
q([('M',"Are you coming to the dance on Saturday, Lucy?"),('F',"I've been standing up in the shop all week, and my feet hurt just thinking about it. You go, and take lots of pictures. I've got a date with my sofa and a good book.")],
  'What is Lucy doing?','refusing an invitation politely',['asking for help with her work','complaining about her friend'],'purpose','Ayakları ağrıyor, evde kalacak ama arkadaşına iyi eğlenceler diliyor: "You go, and take lots of pictures".'),
q([('M2',"Mum, I've broken the blue cup, the one Gran gave you. I was drying it and it slipped."),('F2',"Oh. Are your hands all right? That's what matters. It was a lovely cup, but it's had forty years. Get the brush, and don't walk about in your socks.")],
  'How does the mother react?','She is sad but not angry.',['She is very cross with him.','She does not care about it at all.'],'attitude','Fincanı seviyordu ama önce elini soruyor: "That\'s what matters".'),
q([('F3',"I never know what to do with my old school books."),('M3',"You could try the charity shop on King Street. Mind you, they can't sell ones that have been written in. My neighbour gave hers to the primary school, and they were delighted. I'd ring them first.")],
  'What does the man suggest the woman should do?','contact the school before taking the books',['take all the books straight to a charity shop','write her name in the books and sell them'],'inference','İlkokulu örnek veriyor ve önce aramasını söylüyor: "I\'d ring them first".'),
q([('F',"You've been playing that song for an hour, Josh."),('M',"Sorry. The concert's on Friday, and there's one part in the middle where my fingers just stop. I can play it slowly. It's when everyone's watching that I'm frightened of.")],
  'How does Josh feel about the concert?','nervous about one difficult part',['bored with playing the same song','sure that it will go very well'],'attitude','Ortadaki bölümde parmakları duruyor ve izlenmekten korkuyor: "there\'s one part in the middle".'),
]),
'L3':dict(t='A life in the classroom',sc=[
('M',"This week I'm talking to Miriam Castle, who has taught at the same primary school for eighteen years. Miriam, did you always want to teach?"),
('F',"No. I was going to be a vet. But the summer I was twenty, I needed money and took a job looking after children at a holiday club. A boy of seven taught me the names of all the planets, and then I showed him how to tie his shoes. I enjoyed it so much that I changed my course."),
('M',"What's the hardest part of the job?"),
('F',"People imagine it's the noise, or thirty children all wanting something at once. You get used to that. For me it's the paper. Reports, lists, forms about other forms. I often sit at home until nine writing things that I'm not sure anyone reads."),
('M',"And how has the school changed?"),
('F',"We've got screens on the walls now, and the children use tablets. They're useful. But the biggest difference is outside. We had a car park behind the hall, and two years ago the parents helped us turn it into a garden. Children who can't sit still for five minutes will happily dig for an hour."),
('M',"Do you have a favourite moment in the day?"),
('F',"The last quarter of an hour, when I read to them. Nobody has to answer questions or write anything down. Even the big boys, who say stories are for babies, ask me not to stop."),
('M',"What advice would you give to a new teacher?"),
('F',"Don't try to be funny or strict all the time, because they'll notice you're pretending. Learn their names on the first day, and find out one thing each child likes. It's much easier to teach somebody who feels you know them."),
('M',"Have any of your pupils come back to see you?"),
('F',"Last month a young woman stopped me in the chemist's. She's a nurse now. She didn't remember any of the maths, she said, but she remembered that I let her stay indoors when she was upset. That was worth more to me than any prize.")],
q=[
q(None,'What made Miriam decide to become a teacher?','a summer job that she enjoyed',['advice from a vet that she knew','a teacher she had at school'],'detail','Tatil kulübünde çocuk bakarken çok sevmiş ve bölüm değiştirmiş: "I enjoyed it so much that I changed my course".'),
q(None,'What does Miriam find most difficult about her work?','the large amount of writing she has to do',['the noise that thirty children can make','the fact that everyone wants help at once'],'detail','Gürültüye alışılıyor; zor olan evrak işi: "For me it\'s the paper".'),
q(None,'What does Miriam say is the biggest change at the school?','There is now a place where children can garden.',['Every child is now given a tablet to take home.','Parents can now park their cars behind the hall.'],'inference','Otopark bahçeye çevrilmiş: "turn it into a garden".'),
q(None,'What does Miriam say about reading to her class?','Even children who seem uninterested enjoy it.',['The children have to answer questions afterwards.','Only the youngest children want to listen to her.'],'inference','Hikâye bebek işi diyen büyük çocuklar bile durmamasını istiyor: "ask me not to stop".'),
q(None,'What was the young woman grateful for?','the kindness Miriam showed her',['a prize that Miriam gave her','the help she had with maths'],'inference','Matematiği hatırlamıyor, üzgünken içeride kalmasına izin verilmesini hatırlıyor: "I let her stay indoors when she was upset".'),
]),
'L4':dict(t='Joining the walking group',sc=[('M2',
"Hello, and thanks for coming. I'm Graham, and I look after the Hillfield Walking Group. We've got about forty members, from students to people in their seventies, so don't worry if you haven't walked much before. "
"We go out every Sunday, and we meet in the station car park at nine. We share cars from there to wherever we're starting. If you travel with another member, it's polite to give the driver something towards the petrol. "
"Most walks are about eight miles, and we go at a gentle speed. We never leave anyone behind. One person always walks at the back, and this month that's my wife, Jean. "
"What should you bring? Good boots are the most important thing. Trainers get wet and slippery very quickly. Bring a bottle of water and a sandwich too, because we have our lunch outdoors, and there's rarely a shop. "
"Dogs are welcome if they're kept on a lead, as we often cross fields with sheep in them. "
"Your first three walks are free, so you can see whether you like us. After that it's fifteen pounds a year. If the weather's really bad, I'll send everyone a text by seven in the morning. "
"Next week we're going round the lake, where we usually see swans.")],
notes=[
('Meet in the ___ car park.','station','Buluşma yeri: "we meet in the station car park".',['stadium','stable']),
('It is polite to help pay for the ___.','petrol','Sürücüye katkı: "something towards the petrol".',['pencil','parcel']),
('The most important thing to wear is good ___.','boots','En önemli eşya: "Good boots are the most important thing".',['boats','books']),
('Dogs must be on a lead because of the ___.','sheep','Tarlalarda koyun var: "cross fields with sheep in them".',['ships','sheds']),
('Next week the group will walk round the ___.','lake','Gelecek haftanın rotası: "we\'re going round the lake".',['lane','cake']),
]),
'L5':dict(t='A present I was given',ins='Beş kişi aldıkları bir hediyeden söz ediyor. Her konuşmacı için hediyeyle ilgili ne olduğunu seç.',speakers=[
('F',"My brother gave me a cooking pot for my birthday, and I thought it was the dullest thing in the world. I left it in its box for a month. Then I made soup in it, and now I wouldn't swap it for jewellery.",'did not like it at first','Önce sıkıcı bulmuş, kullanınca vazgeçemez olmuş: "I thought it was the dullest thing".'),
('M',"Gran knitted me a jumper, dark green with a very high neck. It's warm, and I know it took her all winter. The thing is, I already had one that's almost the same, from a shop. I wear hers when I visit and mine the rest of the time.",'already had something very similar','Neredeyse aynısı zaten varmış: "I already had one that\'s almost the same".'),
('M2',"My friends bought me a painting set when I retired. It's beautiful, all those little tubes in a wooden case. I open it and look at it now and then. But between the garden and my grandchildren, I haven't even taken the lid off the red.",'has not had time to use it yet','Bahçe ve torunlar yüzünden boyaları henüz kullanmamış: "I haven\'t even taken the lid off the red".'),
('F2',"It was a pair of concert tickets from my aunt. I can't stand that sort of music, but my flatmate's mad about it. So I put them in an envelope and left them on her pillow. She took her boyfriend and had a wonderful evening.",'passed it on to someone else','O müziği sevmediği için biletleri ev arkadaşına bırakmış: "left them on her pillow".'),
('F3',"My husband got me a little radio that works in the shower. I laughed, because who needs that? Well, I do, apparently. I've had it on every single morning since March, and my children complain that I stay in there twice as long.",'uses it every day','Marttan beri her sabah açıyor: "every single morning since March".'),
]),
}
