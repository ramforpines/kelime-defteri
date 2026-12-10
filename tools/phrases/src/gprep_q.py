# Elle yazılmış sorular: Edat kalıpları
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
QX={
"afraid of ...":[
 Q("A friend asks why you won't go down into the dark cellar. What could you say?","I'm afraid of the dark, so I'll wait up here.",["I'm good at the dark, so I'll go down first.","I'm tired of the dark, so I'll go down first."],"Korktuğun için inmiyorsun: afraid of = ...-den korkmak. Diğerleri 'inmem' ile çelişir."),
 Q("Which phrase means “-den korkmak”?","afraid of ...",["proud of ...","tired of ...","fond of ..."],"afraid of = -den korkmak; diğerleri gurur, bıkkınlık, sevgi anlatır."),
 Q("Which sentence uses “afraid of dogs” correctly?","My little brother is afraid of dogs, so he crosses the road.",["My little brother is afraid of dogs, so he plays with them daily.","My little brother is afraid of dogs, so he has three of them."],"Korkan biri köpeklerden kaçınır; diğer cümleler korkuyla çelişir."),
],
"good at ...":[
 Q("Your team needs someone to do the budget. Why do you suggest Lena?","She's good at numbers and never makes mistakes.",["She's keen on numbers, but she's often wrong.","She's afraid of numbers and checks them twice."],"Yetenek anlatıyor: good at = ...de iyi. Diğerleri hata yapma / korku ile çelişir."),
 Q("Which phrase means “-de becerikli, -de yetenekli”?","good at ...",["keen on ...","interested in ...","grateful for ..."],"good at = bir şeyde iyi olmak (yetenek). Diğerleri ilgi/sevgi/minnet anlatır."),
 Q("Which sentence uses “good at drawing” correctly?","Tom is good at drawing, so he made our poster.",["Tom is good at drawing, so he never draws anything.","Tom is good at drawing, so he asked us to do it."],"Yetenekli biri çizebilir; diğerleri yeteneğe aykırı sonuç verir."),
],
"interested in ...":[
 Q("A guide asks why you read so many books about space. What could you say?","I'm interested in planets and stars, that's all.",["I'm afraid of planets and stars, that's all.","I'm tired of planets and stars, that's all."],"Merak/ilgi: interested in. Diğerleri çok okumakla uyuşmaz."),
 Q("Which phrase means “-e ilgi duymak, merak etmek”?","interested in ...",["good at ...","proud of ...","fond of ..."],"interested in = ile ilgilenmek; good at yetenek, proud of gurur, fond of sevgi."),
 Q("Which sentence uses “interested in music” correctly?","I'm interested in music, so I joined the school band.",["I'm interested in music, so I never listen to it.","I'm interested in music, so I left the school band."],"İlgi duyan kişi müzikle meşgul olur; diğerleri ters sonuç verir."),
],
"keen on ...":[
 Q("Your sister has climbed a mountain every weekend this year. What could you say about her?","She's keen on climbing and never misses a weekend.",["She's tired of climbing and never misses a weekend.","She's afraid of climbing and never misses a weekend."],"keen on = meraklı, hevesli; diğerleri her hafta tırmanmakla çelişir."),
 Q("Which phrase means “-e meraklı, hevesli”?","keen on ...",["tired of ...","afraid of ...","grateful for ..."],"keen on = hevesli olmak; diğerleri bıkkınlık, korku, minnet."),
 Q("Which sentence uses “keen on football” correctly?","Dan is keen on football and watches every match.",["Dan is keen on football and refuses to watch it.","Dan is keen on football and dislikes every match."],"Meraklı biri maç izler; diğer ikisi çelişir."),
],
"proud of ...":[
 Q("Your son has just won the school science prize. What could you tell him?","I'm so proud of you. You worked really hard.",["I'm so tired of you. You worked really hard.","I'm so afraid of you. You worked really hard."],"Başarı karşısında gurur: proud of. Diğerleri bu durumda anlamsız."),
 Q("Which phrase means “-le gurur duymak”?","proud of ...",["fond of ...","good at ...","keen on ..."],"proud of = gurur duymak; fond of sevmek, good at yetenek."),
 Q("Which sentence uses “proud of her team” correctly?","The coach is proud of her team after a great season.",["The coach is proud of her team after losing every game badly.","The coach is proud of her team, but she's afraid to meet them."],"Gurur başarıya uygun; diğerlerinde bağlam çelişir."),
],
"fond of ...":[
 Q("Someone sees you hugging an old cat. What could you say?","I'm very fond of her. She's been with me for years.",["I'm very proud of her. She's been with me for years.","I'm very good at her. She's been with me for years."],"fond of = sevgi/düşkünlük; kedi için sevgi söylenir. 'good at her' dilsel olarak yanlıştır, 'proud of' başarı gerektirir."),
 Q("Which phrase means “-i sevmek, -e düşkün olmak”?","fond of ...",["afraid of ...","interested in ...","tired of ..."],"fond of = sevgi beslemek; diğerleri korku, ilgi, bıkkınlık."),
 Q("Which sentence uses “fond of her grandmother” correctly?","She is fond of her grandmother and visits her every Sunday.",["She is fond of her grandmother and never wants to see her.","She is fond of her grandmother and is tired of her."],"Sevgi, ziyaret ile uyumlu; diğerleri çelişir."),
],
"tired of ...":[
 Q("You've eaten pasta for six days in a row. What could you say at the table?","I'm tired of pasta. Can we have rice today?",["I'm fond of pasta. Can we have rice today?","I'm keen on pasta. Can we have rice today?"],"Bıkkınlık: tired of. Diğerleri değişiklik isteğiyle çelişir."),
 Q("Which phrase means “-den bıkmak”?","tired of ...",["afraid of ...","proud of ...","good at ..."],"tired of = -den bıkmak/usanmak."),
 Q("Which sentence uses “tired of waiting” correctly?","I'm tired of waiting, so I'm going home now.",["I'm tired of waiting, so I'll wait another hour happily.","I'm tired of waiting, so I love it more every day."],"Bıkan biri vazgeçer; diğerleri çelişir."),
],
"depend on ...":[
 Q("A friend says, “Will you really be there at six?” You want to reassure her. What could you say?","Don't worry. You can depend on me.",["Don't worry. You can belong to me.","Don't worry. You can succeed in me."],"depend on = -e güvenmek, bel bağlamak. Diğer fiiller bu bağlamda anlamsız."),
 Q("Which phrase means “-e bağlı olmak”?","depend on ...",["belong to ...","succeed in ...","believe in ..."],"depend on = bağlı olmak/güvenmek; belong to = ait olmak."),
 Q("Which sentence uses “depends on” correctly?","Whether we go out depends on the weather.",["Whether we go out depends on the yesterday.","Whether we go out depends on to the weather."],"depend on + isim: hava durumuna bağlı. Diğerleri anlamca/yapıca hatalıdır."),
],
"rely on ...":[
 Q("Your manager asks if the new assistant is trustworthy. What could you say?","Yes, you can rely on her to finish everything.",["Yes, you can believe in her to finish everything.","Yes, you can belong to her to finish everything."],"rely on someone to do = birine güvenmek, bel bağlamak. believe in 'varlığına/değerine inanmak'tır; belong to ait olmaktır."),
 Q("Which phrase means “-e bel bağlamak, -e güvenmek”?","rely on ...",["succeed in ...","complain about ...","ask for ..."],"rely on = güvenmek; diğerleri başarmak, şikâyet etmek, istemek."),
 Q("Which sentence uses “rely on” correctly?","Many villagers rely on the river for their water.",["Many villagers rely on the river for their cancelled.","Many villagers rely on the river to their water."],"rely on + kaynak: suyu nehirden sağlamaya güvenmek. Diğerleri anlamsız/yapı hatalıdır."),
],
"believe in ...":[
 Q("A student asks what you think will make her a better writer. What could you say?","I believe in practice. Write a little every day.",["I belong to practice. Write a little every day.","I succeed in practice. Write a little every day."],"believe in = -e inanmak (değerine inanmak). Diğer fiiller anlamsız."),
 Q("Which phrase means “-e inanmak”?","believe in ...",["depend on ...","belong to ...","succeed in ..."],"believe in = inanmak; depend on = bağlı olmak."),
 Q("Which sentence uses “believe in” correctly?","I believe in teamwork, so I always ask others for ideas.",["I believe in teamwork, so I always work alone.","I believe in teamwork, so I've never asked anyone."],"İnanan kişi o şeyi uygular; diğerleri çelişir."),
],
"belong to ...":[
 Q("You find a phone on a bench. What could you ask the people nearby?","Excuse me, does this phone belong to anyone here?",["Excuse me, does this phone depend on anyone here?","Excuse me, does this phone succeed in anyone here?"],"belong to = ait olmak (sahiplik). Diğerleri anlamsız."),
 Q("Which phrase means “-e ait olmak”?","belong to ...",["rely on ...","believe in ...","succeed in ..."],"belong to = ait olmak."),
 Q("Which sentence uses “belong to” correctly?","These books belong to the library, so please return them.",["These books belong to the library, so please keep them forever.","These books belong to the library, so I bought them all."],"Kitaplar kütüphaneye ait; diğerlerinde 'ait' anlamı çelişir."),
],
"succeed in ...":[
 Q("Your friend wants to pass his driving test. What could you wish him?","I hope you succeed in passing it this time.",["I hope you belong to passing it this time.","I hope you depend on passing it this time."],"succeed in + -ing = başarmak. Diğer fiiller uymaz."),
 Q("Which phrase means “-de başarılı olmak”?","succeed in ...",["believe in ...","rely on ...","ask for ..."],"succeed in = başarmak; believe in = inanmak."),
 Q("Which sentence uses “succeed in” correctly?","She worked hard and succeeded in winning the scholarship.",["She worked hard and succeeded in losing the scholarship.","She worked hard and succeeded in the scholarship was."],"succeed in + -ing; olumlu bir sonuç bildirir. Diğeri yapı bozuk, 'losing' ise başarı anlamıyla çelişir."),
],
"apologise for ...":[
 Q("You have spilled coffee on a stranger's laptop. What could you say?","I'm so sorry. Let me apologise for the mess.",["I'm so sorry. Let me complain about the mess.","I'm so sorry. Let me ask for the mess."],"apologise for = özür dilemek. Diğerleri kendi hatan için uygun değil."),
 Q("Which phrase means “-den dolayı özür dilemek”?","apologise for ...",["complain about ...","grateful for ...","ask for ..."],"apologise for = özür dilemek; complain about = şikâyet etmek."),
 Q("Which sentence uses “apologise for” correctly?","I want to apologise for forgetting your birthday.",["I want to apologise for your forgetting my birthday kindly.","I want to apologise for you have forgotten."],"Özür, kendi hatan için dilenir: 'apologise for + -ing'. Diğerleri yapı/anlam açısından bozuk."),
],
"complain about ...":[
 Q("The hotel room has no hot water. What could you say at reception?","I'd like to complain about the shower in my room.",["I'd like to apologise for the shower in my room.","I'd like to be grateful for the shower in my room."],"complain about = şikâyet etmek. Diğerleri sorun karşısında uymaz."),
 Q("Which phrase means “-den şikâyet etmek”?","complain about ...",["apologise for ...","ask for ...","grateful for ..."],"complain about = şikâyet etmek."),
 Q("Which sentence uses “complain about” correctly?","Customers often complain about the long waiting times.",["Customers often complain about to the long waiting times.","Customers often complain about they waited a long time."],"complain about + isim öbeği; diğerlerinde yapı bozuk."),
],
"ask for ...":[
 Q("You don't understand the homework. What could you say to the teacher?","Could I ask for some extra help with it?",["Could I complain about some extra help with it?","Could I apologise for some extra help with it?"],"ask for = istemek (rica). Diğerleri uymaz."),
 Q("Which phrase means “-i rica etmek, istemek”?","ask for ...",["complain about ...","succeed in ...","depend on ..."],"ask for = istemek."),
 Q("Which sentence uses “ask for” correctly?","He asked for a glass of water and sat down.",["He asked for to a glass of water and sat down.","He asked for a glass of water and gave it to me."],"ask for + isim: istemek. Diğerlerinde yapı veya anlam hatası var."),
],
"grateful for ...":[
 Q("A neighbour looked after your cat all week. What could you say?","I'm really grateful for your help with the cat.",["I'm really tired of your help with the cat.","I'm really afraid of your help with the cat."],"grateful for = minnettar olmak. Diğerleri yardım karşısında uymaz."),
 Q("Which phrase means “-e minnettar olmak”?","grateful for ...",["proud of ...","fond of ...","apologise for ..."],"grateful for = minnettar olmak; proud of = gurur duymak."),
 Q("Which sentence uses “grateful for” correctly?","We're grateful for the rain, because the fields were dry.",["We're grateful for the rain, because it ruined our picnic.","We're grateful for the rain, so we are very angry."],"Minnettarlık olumlu bir şeye duyulur; diğerleri çelişir."),
],
"a reason for ...":[
 Q("Your boss asks you why the report is two days late. What could you say?","There was a reason for the delay: the system crashed.",["There was an increase in the delay: the system crashed.","There was a solution to the delay: the system crashed."],"a reason for = nedeni olmak. Diğer isim kalıpları anlamca uymaz."),
 Q("Which phrase means “bir sebep, bir gerekçe”?","a reason for ...",["a lack of ...","a demand for ...","the key to ..."],"a reason for = ... için bir neden."),
 Q("Which sentence uses “a reason for” correctly?","There must be a reason for his strange behaviour.",["There must be a reason to for his strange behaviour.","There must be a reason of his strange behaviour."],"a reason for + isim doğru kalıptır; diğerleri yanlış edat kullanır."),
],
"an increase in ...":[
 Q("A news reporter says that last year's bus ticket cost 2 lira and now it costs 3. What is happening?","There has been an increase in bus ticket prices.",["There has been a lack of bus ticket prices.","There has been a solution to bus ticket prices."],"an increase in = ...de artış. Diğerleri anlamca uymaz."),
 Q("Which phrase means “-de artış”?","an increase in ...",["a lack of ...","a reason for ...","a demand for ..."],"an increase in = artış; a lack of = eksiklik."),
 Q("Which sentence uses “an increase in” correctly?","We saw an increase in sales after the discount.",["We saw an increase in sales after the shop closed forever.","We saw an increase in of sales after the discount."],"İndirimden sonra satış artışı mantıklı; diğerleri mantık/yapı hatalı."),
],
"a solution to ...":[
 Q("Your flat is always cold. A friend says he has found something that fixes it. What could he say?","I think I've found a solution to your heating problem.",["I think I've found a reason for your heating problem.","I think I've found a lack of your heating problem."],"a solution to = ...in çözümü. Diğerleri uymaz."),
 Q("Which phrase means “-in çözümü”?","a solution to ...",["a reason for ...","an increase in ...","the key to ..."],"a solution to = çözüm; a reason for = neden."),
 Q("Which sentence uses “a solution to” correctly?","Nobody has found a solution to the traffic problem yet.",["Nobody has found a solution for in the traffic problem yet.","Nobody has found a solution on the traffic problem yet."],"a solution to + problem. Diğerleri yanlış edat kullanır."),
],
"a lack of ...":[
 Q("Why did the plants die? The gardener says they had no water at all. What could she say?","It was a lack of water, nothing else.",["It was an increase in water, nothing else.","It was a demand for water, nothing else."],"a lack of = eksikliği. Diğerleri durumu açıklamaz."),
 Q("Which phrase means “-in eksikliği, yokluğu”?","a lack of ...",["an increase in ...","a demand for ...","a reason for ..."],"a lack of = eksiklik."),
 Q("Which sentence uses “a lack of” correctly?","A lack of sleep made him forget his keys.",["A lack of sleep made him feel full of energy.","A lack of sleep is why he slept ten hours."],"Uyku eksikliği olumsuz sonuç verir; diğerleri çelişir."),
],
"a demand for ...":[
 Q("Many new coffee shops are opening in your town. Why?","There is a demand for good coffee in this area.",["There is a lack of good coffee in this area, so people stay away.","There is a solution to good coffee in this area."],"a demand for = ...e talep. Diğerleri durumu açıklamaz."),
 Q("Which phrase means “-e talep, istek”?","a demand for ...",["a lack of ...","a reason for ...","the key to ..."],"a demand for = talep."),
 Q("Which sentence uses “a demand for” correctly?","There is a high demand for nurses in many countries.",["There is a high demand for nurses to leave their jobs.","There is a high demand of nurses in many countries."],"a demand for + isim; diğerinde edat hatalı veya anlam bozuk."),
],
"the key to ...":[
 Q("A student asks you what the secret of a good memory is. What could you say?","Repetition is the key to a good memory.",["Repetition is the lack of a good memory.","Repetition is the demand for a good memory."],"the key to = ...in anahtarı. Diğerleri uymaz."),
 Q("Which phrase means “-in anahtarı, sırrı”?","the key to ...",["a solution to ...","a reason for ...","an increase in ..."],"the key to = anahtar, başarının sırrı."),
 Q("Which sentence uses “the key to” correctly?","Good teamwork is the key to winning the league.",["Good teamwork is the key to the door of losing.","Good teamwork is the key of winning the league."],"the key to + başarı; diğerlerinde anlam/edat hatası var."),
],
"in charge of ...":[
 Q("A visitor asks who runs the library today. A colleague points to Ms Gray. What could she say?","Ms Gray is in charge of the library today.",["Ms Gray is on behalf of the library today.","Ms Gray is in terms of the library today."],"in charge of = sorumlu. Diğer sabit öbekler anlamca uymaz."),
 Q("Which phrase means “-den sorumlu olmak”?","in charge of ...",["on behalf of ...","in addition to ...","as a result of ..."],"in charge of = sorumlu; on behalf of = adına."),
 Q("Which sentence uses “in charge of” correctly?","Who is in charge of the keys while the caretaker is away?",["Who is in charge of the keys because it rained?","Who is in charge of the keys in addition to the doors?"],"in charge of kişiyi görevle ilişkilendirir; diğerleri sebep/ek bilgi anlamı taşır."),
],
"on behalf of ...":[
 Q("You are the class president and you thank the headteacher for the whole class. What could you say?","On behalf of my classmates, thank you for the trip.",["In terms of my classmates, thank you for the trip.","In charge of my classmates, thank you for the trip."],"on behalf of = adına. Diğerleri uymaz."),
 Q("Which phrase means “-in adına”?","on behalf of ...",["in charge of ...","as a result of ...","in terms of ..."],"on behalf of = adına, temsilen."),
 Q("Which sentence uses “on behalf of” correctly?","I'm accepting the prize on behalf of my sick colleague.",["I'm accepting the prize on behalf of the rain.","I'm accepting the prize on behalf of I was invited."],"Başkası adına işlem yapılır; diğerlerinde kişi yok."),
],
"in terms of ...":[
 Q("You compare two flats. One is cheap but far. What could you say?","In terms of price, this one is better, but it's far.",["On behalf of price, this one is better, but it's far.","As a result of price, this one is better, but it's far."],"in terms of = ... açısından. Diğerleri uymaz."),
 Q("Which phrase means “... açısından, ... bakımından”?","in terms of ...",["on behalf of ...","in charge of ...","in addition to ..."],"in terms of = ... açısından."),
 Q("Which sentence uses “in terms of” correctly?","In terms of size, the new office is much better.",["In terms of the rain, we stayed at home yesterday.","In terms of size, they sent me an email at six."],"in terms of bir özelliği (boyut) karşılaştırır; diğerlerinde özellik yok."),
],
"as a result of ...":[
 Q("Why are some trains late? You know about a signal failure. What could you say?","As a result of a signal failure, trains are late.",["In terms of a signal failure, trains are late.","In addition to a signal failure, trains are late."],"as a result of = sonucunda (neden-sonuç). Diğerleri neden bildirmez."),
 Q("Which phrase means “... sonucunda, ... yüzünden”?","as a result of ...",["in charge of ...","on behalf of ...","in addition to ..."],"as a result of = sonucunda."),
 Q("Which sentence uses “as a result of” correctly?","As a result of the strike, no buses ran this morning.",["As a result of the strike, the buses are very comfortable.","As a result of the strike, the strike started at noon."],"Neden-sonuç ilişkisi olmalı; diğerlerinde sonuç mantıksız."),
],
"in addition to ...":[
 Q("Your teacher asks what you do besides studying. You also run a shop. What could you say?","In addition to my studies, I run a small shop.",["As a result of my studies, I run a small shop.","In terms of my studies, I run a small shop."],"in addition to = yanı sıra, ek olarak. Diğerleri uymaz."),
 Q("Which phrase means “... -in yanı sıra, ek olarak”?","in addition to ...",["as a result of ...","in terms of ...","in charge of ..."],"in addition to = yanı sıra."),
 Q("Which sentence uses “in addition to” correctly?","In addition to the pool, the hotel has a gym.",["In addition to the pool, nobody swims in the sea.","In addition to the pool, they closed the hotel."],"Ek bir özellik eklenmeli; diğerleri çelişir."),
],
}

# Düzeltmeler (bağlam/anlam çeldiricileri)
QX["fond of ..."][0]=Q("Someone sees you stroking an old cat. What could you say?","I'm very fond of her. She's been with me for years.",["I'm very tired of her. She's been with me for years.","I'm very afraid of her. She's been with me for years."],"fond of = sevgi, düşkünlük. Diğerleri uzun yıllar birlikte olmakla ve okşamakla çelişir.")
QX["rely on ..."][0]=Q("Your manager asks if the new assistant will finish on time. What could you say?","Yes, you can rely on her to finish everything.",["Yes, you can complain about her to finish everything.","Yes, you can apologise for her to finish everything."],"rely on = güvenmek. Diğer iki kalıp bu cümlede anlamsızdır.")
QX["depend on ..."][0]=Q("A friend asks, “Will you really be there at six?” What could you say to reassure her?","Don't worry. You can depend on me.",["Don't worry. You can complain about me.","Don't worry. You can apologise for me."],"depend on = güvenmek, bel bağlamak. Diğerleri güven vermez.")
QX["depend on ..."][2]=Q("Which sentence uses “depend on” correctly?","Whether we go out depends on the weather.",["Whether we go out depends on the cinema ticket price in spring.","Whether we go out depends on my old bike's colour."],"Doğru olan: dışarı çıkıp çıkmamak havaya bağlı; diğerleri mantık dışı bir bağlılık kurar.")
QX["depend on ..."][2]=Q("Which sentence uses “depend on the weather” correctly?","The picnic depends on the weather, so we'll decide tomorrow.",["The picnic depends on the weather, so we cancelled it last year.","The picnic depends on the weather, so the weather is lovely."],"depend on = bir şeye bağlı olmak. Doğru cümlede karar hava durumuna bağlı; diğerleri anlam bağını bozar.")
QX["rely on ..."][2]=Q("Which sentence uses “rely on” correctly?","Many villagers rely on the river for their water.",["Many villagers rely on the river for their holidays abroad.","Many villagers rely on the river, so they moved far away."],"rely on = güvenmek, bağımlı olmak. Nehir su sağlar; diğerlerinde bağlam uyumsuz.")
QX["succeed in ..."][2]=Q("Which sentence uses “succeed in” correctly?","She worked hard and succeeded in winning the scholarship.",["She worked hard and succeeded in missing the scholarship.","She worked hard and succeeded in forgetting the scholarship."],"succeed in = başarmak; olumlu bir sonuç gerekir. Diğerlerinde başarı anlamı çelişir.")
QX["apologise for ..."][2]=Q("Which sentence uses “apologise for forgetting” correctly?","I must apologise for forgetting your birthday.",["I must apologise for remembering your birthday.","I must apologise for sending you a gift."],"Özür bir hata için dilenir; hatırlamak ve hediye göndermek özür gerektirmez.")
QX["complain about ..."][2]=Q("Which sentence uses “complain about” correctly?","Customers often complain about the long waiting times.",["Customers often complain about the friendly waiters.","Customers often complain about the lovely food."],"Şikâyet olumsuz şeyler için yapılır; diğerleri olumlu şeylerdir.")
QX["ask for ..."][2]=Q("Which sentence uses “ask for help” correctly?","If you get lost, ask for help at the information desk.",["If you get lost, ask for help to everyone you see in front.","If you get lost, ask for help and give it to everyone."],"ask for help = yardım istemek (rica); diğerlerinde yardım verme anlamı var.")
QX["ask for ..."][2]=Q("Which sentence uses “ask for help” correctly?","If you get lost, ask for help at the information desk.",["If you get lost, ask for help and hide from everyone.","If you get lost, ask for help by refusing every offer."],"ask for help = yardım istemek; diğerleri çelişir.")
QX["a reason for ..."][2]=Q("Which sentence uses “a reason for” correctly?","There must be a reason for his strange behaviour.",["There must be a reason for his lovely new coat's colour only.","There must be a reason for his strange behaviour, so no cause."],"a reason for = bir şeyin nedeni; diğerinde 'neden yok' diyerek çelişir.")
QX["a reason for ..."][2]=Q("Which sentence uses “a reason for” correctly?","I'd like to know the reason for the sudden change.",["I'd like to know the reason for the weather tomorrow afternoon.","I'd like to know the reason for the change that never happened."],"Neden, gerçekleşmiş bir değişiklik için sorulur; diğerleri uyumsuz.")
QX["an increase in ..."][2]=Q("Which sentence uses “an increase in” correctly?","There has been an increase in the number of tourists.",["There has been an increase in the number of empty hotels, so fewer tourists.","There has been an increase in the tourists, so the town has fewer people."],"increase = artış; diğerleri azalmayla çelişir.")
QX["a solution to ..."][2]=Q("Which sentence uses “a solution to” correctly?","Nobody has found a solution to the traffic problem yet.",["Nobody has found a solution to the pleasant weather yet.","Nobody has found a solution to the holiday we enjoyed."],"solution bir problem gerektirir; diğerlerinde çözülecek sorun yok.")
QX["a demand for ..."][2]=Q("Which sentence uses “a demand for” correctly?","There is a high demand for nurses in many countries.",["There is a high demand for nurses, so nobody wants to hire them.","There is a high demand for nurses, so the hospitals are empty of requests."],"demand = talep. Diğerleri talep olmadığını anlatır.")
QX["the key to ..."][2]=Q("Which sentence uses “the key to” correctly?","Good teamwork is the key to winning the league.",["Good teamwork is the key to losing the league.","Good teamwork is the key to nothing at all in the league."],"the key to = başarının anahtarı; diğerleri olumlu sonuçla çelişir.")
QX["in terms of ..."][2]=Q("Which sentence uses “in terms of size” correctly?","In terms of size, the new office is much better.",["In terms of size, the new office was cleaned at six.","In terms of size, the new office opens next Monday."],"in terms of bir özelliği (boyut) karşılaştırır; diğerlerinde özellik yok.")
QX["as a result of ..."][2]=Q("Which sentence uses “as a result of” correctly?","As a result of the strike, no buses ran this morning.",["As a result of the strike, the buses ran all day as usual.","As a result of the strike, the buses are very comfortable."],"Neden-sonuç olmalı; diğerlerinde sonuç grevle ilgisizdir.")
QX["in addition to ..."][2]=Q("Which sentence uses “in addition to” correctly?","In addition to the pool, the hotel has a gym.",["In addition to the pool, the hotel has no pool.","In addition to the pool, they closed the hotel."],"Ek bir şey eklenir; diğerleri çelişir.")
QX["in charge of ..."][2]=Q("Which sentence uses “in charge of” correctly?","Who is in charge of the keys while the caretaker is away?",["Who is in charge of the keys because it rained?","Who is in charge of the keys after the strike?"],"in charge of kişiyi görevle ilişkilendirir; diğerleri neden/sonuç anlamlı.")
QX["on behalf of ..."][2]=Q("Which sentence uses “on behalf of” correctly?","I'm accepting the prize on behalf of my sick colleague.",["I'm accepting the prize on behalf of the rain.","I'm accepting the prize on behalf of the table."],"Başkası adına işlem yapılır; diğerlerinde kişi yok.")
QX["good at ..."][0]=Q("Your team needs someone to do the budget. Why do you suggest Lena?","She's good at numbers and rarely makes mistakes.",["She's afraid of numbers and rarely makes mistakes.","She's tired of numbers and rarely makes mistakes."],"good at = yetenekli. Diğerleri bu öneriyi desteklemez.")
