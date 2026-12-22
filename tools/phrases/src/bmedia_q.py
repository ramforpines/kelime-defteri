# Elle yazılmış sorular: Kitap, film, haber ve çevrimiçi yorum
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
QX={
"It's about ...":[
 Q("A friend asks what your new novel is about. It tells the story of two brothers who open a bakery. What could you say?","It's about two brothers who open a bakery.",["I couldn't agree more with two brothers who open a bakery.","Have you heard the news about two brothers who open a bakery?"],"It's about ... = (kitap/film) ... hakkında. Diğerleri konu özetlemez."),
 Q("Which phrase means “... hakkında (konusu)”?","It's about ...",["The story is set in ...","At the very end, ...","The main character is ..."],"It's about = konusu; set in = geçtiği yer; main character = kahraman."),
 Q(N("A: What's your new book about? B: It's about a family who move to an island."),
   'That is the subject of the story.',
   ['That is roughly when it was written.', 'I am going to move to an island soon.', 'It is lying somewhere near that family.'],
   "'It's about ...' konuyu anlatır; 'about' burada 'yaklaşık' ya da 'etrafında' değildir."),
],
"The story is set in ...":[
 Q("A friend asks where the events of the novel take place. They happen in a village in Spain. What could you say?","The story is set in a small village in Spain.",["The main character is a small village in Spain.","At the very end, a small village in Spain."],"The story is set in ... = hikâye ... da geçiyor. Diğerleri yeri anlatmaz."),
 Q("Which phrase means “Hikâye ...'da geçiyor”?","The story is set in ...",["It's about ...","At the very end, ...","The main character is ..."],"set in = hikâyenin geçtiği yer/zaman."),
 Q(N('“The story is set in a small fishing village.”'),
   'The events take place in that village.',
   ['The story was written in that village.', 'The story is kept in a box in that village.', 'The story is about how a village was built.'],
   "'is set in' olayların geçtiği yeri anlatır; yazıldığı ya da konulduğu yeri değil."),
],
"At the very end, ...":[
 Q("Someone asks how the film finishes. The hero finally goes home. What could you say?","At the very end, the hero goes back home.",["At the very start, the hero goes back home.","In the middle, the hero goes back home."],"At the very end = en sonunda. Diğerleri başı/ortayı gösterir."),
 Q("Which phrase means “En sonunda, ...”?","At the very end, ...",["The story is set in ...","It's about ...","The main character is ..."],"At the very end = filmin sonu."),
 Q(N('“At the very end, we learn who sent the letters.”'),
   'We find this out in the last part of the story.',
   ['We find this out soon after the story begins.', 'In the end, we never really find out who did it.', 'We learn this from the person at the end of the line.'],
   "'At the very end' 'en sonunda, hikâyenin son anında' demektir; 'very' vurgudur."),
],
"The main character is ...":[
 Q("A friend asks who the hero of the book is. It's a retired teacher. What could you say?","The main character is a retired teacher.",["The story is set in a retired teacher.","It's about a retired teacher's novel in July."],"The main character is ... = ana karakter ... Diğerleri uymaz."),
 Q("Which phrase means “Ana karakter ...”?","The main character is ...",["At the very end, ...","The story is set in ...","It's about ..."],"main character = kahraman."),
 Q(N('“The main character is a retired teacher called May.”'),
   'The story is mostly about this person.',
   ['This person has the strongest personality.', 'This person wrote the whole of the story.', 'The most important letter in the name is May.'],
   "'main character' başkahramandır; 'character' burada harf ya da kişilik gücü değildir."),
],
"Have you heard the news?":[
 Q("You have just learnt that your friend's team won the cup. You tell a friend you meet in the corridor. How could you begin?","Hey, have you heard the news? We won the cup!",["Hey, it's about the news? We won the cup!","Hey, thanks for sharing the news? We won the cup!"],"Have you heard the news? = haberi duydun mu? Diğerleri uymaz."),
 Q("Which phrase means “Haberi duydun mu?”?","Have you heard the news?",["I heard a rumour that ...","That's hard to believe!","Thanks for sharing this."],"Have you heard the news? = haber verirken sorulur; rumour = söylenti."),
 Q(N('“Have you heard the news? Our neighbours are moving.”'),
   'Do you already know this new information?',
   ['Did you listen to the programme on the radio?', 'Have you received a message from our neighbours?', 'Are you able to hear what they are saying?'],
   'Kalıp yeni bir haberi paylaşmak için açılıştır; haber programını sormaz.'),
],
"I heard a rumour that ...":[
 Q("You are not sure it's true, but a colleague told you that the boss is leaving. How could you start the story?","I heard a rumour that the boss is leaving.",["I heard the news that the boss is leaving, which is official.","I read the book where the boss is leaving."],"a rumour = doğrulanmamış söylenti. Diğerleri kesin bilgi verir."),
 Q("Which phrase means “... diye bir söylenti duydum”?","I heard a rumour that ...",["Have you heard the news?","That's hard to believe!","I wouldn't believe everything I read."],"I heard a rumour = doğrulanmamış bilgi."),
 Q(N("“I heard a rumour that they're going to close the pool.”"),
   'People are saying this, but it may not be true.',
   ['The pool has officially announced that it will close.', 'I heard a loud noise coming from near the pool.', 'I have decided that the pool should be closed.'],
   "'rumour' doğrulanmamış söylentidir; resmî duyuru ya da gürültü değildir."),
],
"I wouldn't believe everything I read.":[
 Q("A friend shows you an online article with very surprising claims. You doubt it. What could you say?","I wouldn't believe everything I read online.",["I would believe everything I read online.","Thanks for sharing everything I read online."],"I wouldn't believe everything I read = okuduğum her şeye inanmam. Diğerleri çelişir."),
 Q("Which phrase means “Okuduğum her şeye inanmazdım.”?","I wouldn't believe everything I read.",["That's hard to believe!","Great post! I totally agree.","I heard a rumour that ..."],"I wouldn't believe everything I read = temkinli olmayı söyler."),
 Q(N("A: It says here that chocolate cures colds. B: I wouldn't believe everything I read."),
   'Some printed things may well be untrue.',
   ["I never read anything, so I can't believe it.", 'I refuse to believe anything that is written.', 'I would believe it if I could read it myself.'],
   'Kalıp nazikçe kuşku belirtir; yazılan her şeyi reddetmek anlamında değildir.'),
],
"That's hard to believe!":[
 Q("A friend says she ran a marathon in two hours without training. You are surprised. What could you say?","That's hard to believe! Are you sure?",["That's a great post! Thank you for sharing.","That's about two hours. Where is it set?"],"That's hard to believe! = inanması zor! Diğerleri uymaz."),
 Q("Which phrase means “İnanması zor!”?","That's hard to believe!",["Have you heard the news?","Thanks for sharing this.","It's about ..."],"That's hard to believe = şaşkınlığı dile getirir."),
 Q(N("A: She built that boat all by herself. B: That's hard to believe!"),
   'I find this very surprising.',
   ['I am sure that you are lying.', 'It is difficult to have a religion.', 'She must have worked really hard.'],
   "'That's hard to believe!' şaşkınlık bildirir; doğrudan yalancılıkla suçlamak değildir."),
],
"Great post! I totally agree.":[
 Q("You read a blog post about saving energy and share the same opinion. What could you comment?","Great post! I totally agree with you.",["Great post! I heard a rumour about it.","Great post! It's set in a small village."],"Great post! I totally agree = çevrimiçi onay. Diğerleri uymaz."),
 Q("Which phrase means “Harika yazı! Tamamen katılıyorum.”?","Great post! I totally agree.",["With respect, I see it differently.","Thanks for sharing this.","I wouldn't believe everything I read."],"Great post! I totally agree = katılım gösterir."),
 Q(N('“Great post! I totally agree about the school meals.”'),
   'I like what you wrote and share your view.',
   ['I like what you wrote, but I partly disagree.', 'You have a very good job in the school kitchen.', 'The letter you sent in the mail arrived safely.'],
   "'post' burada internet paylaşımıdır; iş ya da posta mektubu değildir. 'totally agree' tam katılımdır."),
],
"With respect, I see it differently.":[
 Q("Under an article you strongly disagree with the writer, but you want to be polite. What could you write?","With respect, I see it differently.",["With respect, I totally agree.","With respect, great post!"],"With respect, I see it differently = nazik muhalefet. Diğerleri onay verir."),
 Q("Which phrase means “Saygımla, ben farklı görüyorum.”?","With respect, I see it differently.",["Great post! I totally agree.","Thanks for sharing this.","That's hard to believe!"],"With respect, I see it differently = farklı görüşü nazikçe belirtmek."),
 Q(N('“With respect, I see it differently. I think the park should stay.”'),
   'I politely want to disagree with you.',
   ['I respect you, so I accept your view.', 'I can see the park from another place.', 'I have trouble with my eyes in the park.'],
   "'With respect' karşı çıkmadan önce söylenen nezaket ifadesidir; onay değildir."),
],
"Thanks for sharing this.":[
 Q("Someone posts a useful recipe on a forum. You want to thank them. What could you write?","Thanks for sharing this. I'll try it tonight.",["With respect, I see it differently. I'll try it tonight.","I heard a rumour about this. I'll try it tonight."],"Thanks for sharing this = paylaşım için teşekkür. Diğerleri uymaz."),
 Q("Which phrase means “Bunu paylaştığın için teşekkürler.”?","Thanks for sharing this.",["Great post! I totally agree.","With respect, I see it differently.","I'd recommend it to anyone who ..."],"Thanks for sharing this = paylaşım için teşekkür."),
 Q(N('“Thanks for sharing this. My brother needs exactly this advice.”'),
   'I am glad that you showed this to others.',
   ['Thanks for giving me half of what you have.', 'I am going to share this with you later.', 'I wish you had not put this where people see it.'],
   "İnternette 'sharing' paylaşmaktır; bir şeyi bölüşmek değildir."),
],
"I'd recommend it to anyone who ...":[
 Q("You loved a book about mountains. A friend asks if it's worth reading. What could you say?","I'd recommend it to anyone who enjoys travel.",["I'd recommend it to anyone who hates reading.","I'd advise anyone not to read it who enjoys travel."],"I'd recommend it to anyone who ... = ... olanlara öneririm. Diğerleri çelişir."),
 Q("Which phrase means “... olan herkese tavsiye ederim”?","I'd recommend it to anyone who ...",["Thanks for sharing this.","The main character is ...","It's about ..."],"I'd recommend it to anyone who = kitabı/filmi önermek."),
 Q(N("“I'd recommend it to anyone who enjoys a good laugh.”"),
   'People who like funny things should try it.',
   ['Only people who laugh a lot are allowed to see it.', 'I would give it to anyone who asked me for it.', "I enjoyed it, but I wouldn't tell others to see it."],
   "'recommend' tavsiye etmektir; izin ya da ödünç verme değildir."),
],
}

# Düzeltmeler
QX["It's about ..."][0]["w"]=["I'd recommend it to anyone who loves bread.","Have you heard the news? Two brothers open a bakery."]
QX["The story is set in ..."][0]["w"]=["The main character is a teacher called Rosa.","At the very end, they leave the village."]
QX["The main character is ..."][0]["w"]=["The story is set in the 1950s.","At the very end, he retires."]
QX["Have you heard the news?"][0]["w"]=["Hey, I wouldn't believe everything I read. We won the cup!","Hey, thanks for sharing this. We won the cup!"]
QX["I heard a rumour that ..."][0]["w"]=["I'm sure the boss is leaving; he announced it officially.","Have you heard the news? The boss told us he is leaving."]
QX["I wouldn't believe everything I read."][0]["w"]=["I would believe everything I read online.","Great post! I totally believe everything I read online."]
QX["That's hard to believe!"][0]["w"]=["Thanks for sharing this. I believe you completely.","Have you heard the news? I believe you completely."]
QX["Great post! I totally agree."][0]["w"]=["With respect, I see it differently, so thanks.","I wouldn't believe everything I read online."]
QX["Thanks for sharing this."][0]["w"]=["With respect, I see it differently. I'll try it tonight.","I heard a rumour that it's tasty. I'll try it tonight."]
QX["I'd recommend it to anyone who ..."][0]["w"]=["I'd recommend it to anyone who hates reading.","I'd warn anyone who enjoys travel to avoid it."]
