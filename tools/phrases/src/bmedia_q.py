# Elle yazılmış sorular: Kitap, film, haber ve çevrimiçi yorum
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
QX={
"It's about ...":[
 Q("A friend asks what your new novel is about. It tells the story of two brothers who open a bakery. What could you say?","It's about two brothers who open a bakery.",["I couldn't agree more with two brothers who open a bakery.","Have you heard the news about two brothers who open a bakery?"],"It's about ... = (kitap/film) ... hakkında. Diğerleri konu özetlemez."),
 Q("Which phrase means “... hakkında (konusu)”?","It's about ...",["The story is set in ...","At the very end, ...","The main character is ..."],"It's about = konusu; set in = geçtiği yer; main character = kahraman."),
 Q("Which sentence uses “It's about” correctly?","I just watched a documentary. It's about life under the sea.",["I just watched a documentary. It's about eight o'clock tonight.","I just watched a documentary. It's about the best, I couldn't agree more, thanks."],"Konusunu anlatır; diğerleri yanlış kullanım."),
],
"The story is set in ...":[
 Q("A friend asks where the events of the novel take place. They happen in a village in Spain. What could you say?","The story is set in a small village in Spain.",["The main character is a small village in Spain.","At the very end, a small village in Spain."],"The story is set in ... = hikâye ... da geçiyor. Diğerleri yeri anlatmaz."),
 Q("Which phrase means “Hikâye ...'da geçiyor”?","The story is set in ...",["It's about ...","At the very end, ...","The main character is ..."],"set in = hikâyenin geçtiği yer/zaman."),
 Q("Which sentence uses “The story is set in” correctly?","The story is set in Istanbul in the 1950s.",["The story is set in a girl who loses her key.","The story is set in my opinion, which is very good."],"Yer/zaman bildirir; diğerleri konu/görüş."),
],
"At the very end, ...":[
 Q("Someone asks how the film finishes. The hero finally goes home. What could you say?","At the very end, the hero goes back home.",["At the very start, the hero goes back home.","In the middle, the hero goes back home."],"At the very end = en sonunda. Diğerleri başı/ortayı gösterir."),
 Q("Which phrase means “En sonunda, ...”?","At the very end, ...",["The story is set in ...","It's about ...","The main character is ..."],"At the very end = filmin sonu."),
 Q("Which sentence uses “At the very end” correctly?","At the very end, the two friends meet again at the station.",["At the very end, the film begins with a big storm.","At the very end, the film opens with the first scene."],"Sonu anlatır; diğerleri başlangıcı anlatır."),
],
"The main character is ...":[
 Q("A friend asks who the hero of the book is. It's a retired teacher. What could you say?","The main character is a retired teacher.",["The story is set in a retired teacher.","It's about a retired teacher's novel in July."],"The main character is ... = ana karakter ... Diğerleri uymaz."),
 Q("Which phrase means “Ana karakter ...”?","The main character is ...",["At the very end, ...","The story is set in ...","It's about ..."],"main character = kahraman."),
 Q("Which sentence uses “The main character is” correctly?","The main character is a brave young nurse.",["The main character is in 1920s London.","The main character is at the end of the film."],"Kişiyi tanımlar; diğerleri yer/zaman."),
],
"Have you heard the news?":[
 Q("You have just learnt that your friend's team won the cup. You tell a friend you meet in the corridor. How could you begin?","Hey, have you heard the news? We won the cup!",["Hey, it's about the news? We won the cup!","Hey, thanks for sharing the news? We won the cup!"],"Have you heard the news? = haberi duydun mu? Diğerleri uymaz."),
 Q("Which phrase means “Haberi duydun mu?”?","Have you heard the news?",["I heard a rumour that ...","That's hard to believe!","Thanks for sharing this."],"Have you heard the news? = haber verirken sorulur; rumour = söylenti."),
 Q("Which sentence uses “Have you heard the news?” correctly?","Have you heard the news? The school is closing early today.",["Have you heard the news? I didn't hear anything, so I'm confused about it.","Have you heard the news? Great post! I totally agree."],"Haberi duyurmak için kullanılır; diğerleri yorum/çelişki."),
],
"I heard a rumour that ...":[
 Q("You are not sure it's true, but a colleague told you that the boss is leaving. How could you start the story?","I heard a rumour that the boss is leaving.",["I heard the news that the boss is leaving, which is official.","I read the book where the boss is leaving."],"a rumour = doğrulanmamış söylenti. Diğerleri kesin bilgi verir."),
 Q("Which phrase means “... diye bir söylenti duydum”?","I heard a rumour that ...",["Have you heard the news?","That's hard to believe!","I wouldn't believe everything I read."],"I heard a rumour = doğrulanmamış bilgi."),
 Q("Which sentence uses “I heard a rumour that” correctly?","I heard a rumour that the cinema might close, but I'm not sure.",["I heard a rumour that the cinema closed, the manager told me yesterday officially.","I heard a rumour that the cinema is closed, I saw the sign myself."],"Söylenti kesin değildir; diğerleri kesin bilgi."),
],
"I wouldn't believe everything I read.":[
 Q("A friend shows you an online article with very surprising claims. You doubt it. What could you say?","I wouldn't believe everything I read online.",["I would believe everything I read online.","Thanks for sharing everything I read online."],"I wouldn't believe everything I read = okuduğum her şeye inanmam. Diğerleri çelişir."),
 Q("Which phrase means “Okuduğum her şeye inanmazdım.”?","I wouldn't believe everything I read.",["That's hard to believe!","Great post! I totally agree.","I heard a rumour that ..."],"I wouldn't believe everything I read = temkinli olmayı söyler."),
 Q("Which sentence uses “I wouldn't believe everything I read” correctly?","There's lots of fake news online. I wouldn't believe everything I read.",["There's lots of fake news online. I wouldn't believe everything I read, so I trust all of it.","There's lots of true news online. I wouldn't believe everything I read, I love it."],"Şüpheci uyarı; diğerleri çelişir."),
],
"That's hard to believe!":[
 Q("A friend says she ran a marathon in two hours without training. You are surprised. What could you say?","That's hard to believe! Are you sure?",["That's a great post! Thank you for sharing.","That's about two hours. Where is it set?"],"That's hard to believe! = inanması zor! Diğerleri uymaz."),
 Q("Which phrase means “İnanması zor!”?","That's hard to believe!",["Have you heard the news?","Thanks for sharing this.","It's about ..."],"That's hard to believe = şaşkınlığı dile getirir."),
 Q("Which sentence uses “That's hard to believe” correctly?","He's only ten and speaks six languages? That's hard to believe!",["It's raining and I have an umbrella? That's hard to believe!","I had breakfast at eight? That's hard to believe!"],"Şaşırtıcı bir şey için söylenir; diğerleri sıradan."),
],
"Great post! I totally agree.":[
 Q("You read a blog post about saving energy and share the same opinion. What could you comment?","Great post! I totally agree with you.",["Great post! I heard a rumour about it.","Great post! It's set in a small village."],"Great post! I totally agree = çevrimiçi onay. Diğerleri uymaz."),
 Q("Which phrase means “Harika yazı! Tamamen katılıyorum.”?","Great post! I totally agree.",["With respect, I see it differently.","Thanks for sharing this.","I wouldn't believe everything I read."],"Great post! I totally agree = katılım gösterir."),
 Q("Which sentence uses “Great post! I totally agree.” correctly?","Great post! I totally agree. Recycling matters.",["Great post! I totally agree. I think you're wrong.","Great post! I totally agree. It's about eight o'clock."],"Katılımı ifade eder; diğerleri çelişir."),
],
"With respect, I see it differently.":[
 Q("Under an article you strongly disagree with the writer, but you want to be polite. What could you write?","With respect, I see it differently.",["With respect, I totally agree.","With respect, great post!"],"With respect, I see it differently = nazik muhalefet. Diğerleri onay verir."),
 Q("Which phrase means “Saygımla, ben farklı görüyorum.”?","With respect, I see it differently.",["Great post! I totally agree.","Thanks for sharing this.","That's hard to believe!"],"With respect, I see it differently = farklı görüşü nazikçe belirtmek."),
 Q("Which sentence uses “With respect, I see it differently” correctly?","You say it's cheaper. With respect, I see it differently.",["You say it's cheaper. With respect, I see it differently, that's exactly what I think.","You say it's cheaper. With respect, I see it differently, I couldn't agree more."],"Karşı görüş içindir; diğerleri çelişir."),
],
"Thanks for sharing this.":[
 Q("Someone posts a useful recipe on a forum. You want to thank them. What could you write?","Thanks for sharing this. I'll try it tonight.",["With respect, I see it differently. I'll try it tonight.","I heard a rumour about this. I'll try it tonight."],"Thanks for sharing this = paylaşım için teşekkür. Diğerleri uymaz."),
 Q("Which phrase means “Bunu paylaştığın için teşekkürler.”?","Thanks for sharing this.",["Great post! I totally agree.","With respect, I see it differently.","I'd recommend it to anyone who ..."],"Thanks for sharing this = paylaşım için teşekkür."),
 Q("Which sentence uses “Thanks for sharing this” correctly?","Thanks for sharing this. I didn't know about the event.",["Thanks for sharing this. I don't want to know about it, that's bad.","Thanks for sharing this. You shared nothing, so I'm annoyed."],"Teşekkür eder; diğerleri çelişir."),
],
"I'd recommend it to anyone who ...":[
 Q("You loved a book about mountains. A friend asks if it's worth reading. What could you say?","I'd recommend it to anyone who enjoys travel.",["I'd recommend it to anyone who hates reading.","I'd advise anyone not to read it who enjoys travel."],"I'd recommend it to anyone who ... = ... olanlara öneririm. Diğerleri çelişir."),
 Q("Which phrase means “... olan herkese tavsiye ederim”?","I'd recommend it to anyone who ...",["Thanks for sharing this.","The main character is ...","It's about ..."],"I'd recommend it to anyone who = kitabı/filmi önermek."),
 Q("Which sentence uses “I'd recommend it to anyone who” correctly?","I'd recommend it to anyone who likes crime stories.",["I'd recommend it to anyone who didn't watch it, never.","I'd recommend it to anyone who was in the film."],"Hedef kitleyi tanımlayarak tavsiye eder; diğerleri mantıksız."),
],
}

# Düzeltmeler
QX["It's about ..."][0]["w"]=["I'd recommend it to anyone who loves bread.","Have you heard the news? Two brothers open a bakery."]
QX["It's about ..."][2]["w"]=["I just watched a documentary. It's about nine o'clock tonight.","I just watched a documentary. It's about to rain, so take care."]
QX["The story is set in ..."][0]["w"]=["The main character is a teacher called Rosa.","At the very end, they leave the village."]
QX["The main character is ..."][0]["w"]=["The story is set in the 1950s.","At the very end, he retires."]
QX["Have you heard the news?"][0]["w"]=["Hey, I wouldn't believe everything I read. We won the cup!","Hey, thanks for sharing this. We won the cup!"]
QX["I heard a rumour that ..."][0]["w"]=["I'm sure the boss is leaving; he announced it officially.","Have you heard the news? The boss told us he is leaving."]
QX["I wouldn't believe everything I read."][0]["w"]=["I would believe everything I read online.","Great post! I totally believe everything I read online."]
QX["That's hard to believe!"][0]["w"]=["Thanks for sharing this. I believe you completely.","Have you heard the news? I believe you completely."]
QX["Great post! I totally agree."][0]["w"]=["With respect, I see it differently, so thanks.","I wouldn't believe everything I read online."]
QX["Great post! I totally agree."][2]["w"]=["Great post! I totally agree. I hate everything you wrote.","Great post! I totally agree. You're completely wrong."]
QX["Thanks for sharing this."][0]["w"]=["With respect, I see it differently. I'll try it tonight.","I heard a rumour that it's tasty. I'll try it tonight."]
QX["Thanks for sharing this."][2]["w"]=["Thanks for sharing this. You kept it secret from everyone.","Thanks for sharing this. I'm annoyed that you posted it."]
QX["I'd recommend it to anyone who ..."][0]["w"]=["I'd recommend it to anyone who hates reading.","I'd warn anyone who enjoys travel to avoid it."]
QX["I'd recommend it to anyone who ..."][2]["w"]=["I'd recommend it to anyone who loves it, but I hated it.","I'd recommend it to anyone who asks, though it's terrible."]
