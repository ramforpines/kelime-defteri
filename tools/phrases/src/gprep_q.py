# Elle yazılmış sorular: Edat kalıpları
def N(ctx):return ctx+' What does the speaker mean?'
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
QX={
"afraid of ...":[
 Q("A friend asks why you won't go down into the dark cellar. What could you say?","I'm afraid of the dark, so I'll wait up here.",["I'm good at the dark, so I'll go down first.","I'm tired of the dark, so I'll go down first."],"Korktuğun için inmiyorsun: afraid of = ...-den korkmak. Diğerleri 'inmem' ile çelişir."),
 Q("Which phrase means “-den korkmak”?","afraid of ...",["proud of ...","tired of ...","fond of ..."],"afraid of = -den korkmak; diğerleri gurur, bıkkınlık, sevgi anlatır."),
 Q(N('My brother is afraid of dogs.'),
   'Dogs make him feel scared.',
   ["He worries about dogs' health.", 'He dislikes looking after dogs.'],
   "'afraid of' korkmaktır; 'onlar için endişelenmek' 'afraid for' olurdu."),
],
"good at ...":[
 Q("Your team needs someone to do the budget. Why do you suggest Lena?","She's good at numbers and never makes mistakes.",["She's keen on numbers, but she's often wrong.","She's afraid of numbers and checks them twice."],"Yetenek anlatıyor: good at = ...de iyi. Diğerleri hata yapma / korku ile çelişir."),
 Q("Which phrase means “-de becerikli, -de yetenekli”?","good at ...",["keen on ...","interested in ...","grateful for ..."],"good at = bir şeyde iyi olmak (yetenek). Diğerleri ilgi/sevgi/minnet anlatır."),
 Q(N('Elif is really good at maths.'),
   'She does well in that subject.',
   ['She behaves well in that class.', 'She feels good while studying it.'],
   "'good at' yetenek bildirir; davranış ya da duygu değil."),
],
"interested in ...":[
 Q("A guide asks why you read so many books about space. What could you say?","I'm interested in planets and stars, that's all.",["I'm afraid of planets and stars, that's all.","I'm tired of planets and stars, that's all."],"Merak/ilgi: interested in. Diğerleri çok okumakla uyuşmaz."),
 Q("Which phrase means “-e ilgi duymak, merak etmek”?","interested in ...",["good at ...","proud of ...","fond of ..."],"interested in = ile ilgilenmek; good at yetenek, proud of gurur, fond of sevgi."),
 Q(N("I'm interested in the history course."),
   'I want to learn about it.',
   ['I will get money back from it.', 'I find myself inside it already.'],
   "'interested in' ilgilenmektir; 'interest' (faiz) ya da kayıtlı olmak değil."),
],
"keen on ...":[
 Q("Your sister has climbed a mountain every weekend this year. What could you say about her?","She's keen on climbing and never misses a weekend.",["She's tired of climbing and never misses a weekend.","She's afraid of climbing and never misses a weekend."],"keen on = meraklı, hevesli; diğerleri her hafta tırmanmakla çelişir."),
 Q("Which phrase means “-e meraklı, hevesli”?","keen on ...",["tired of ...","afraid of ...","grateful for ..."],"keen on = hevesli olmak; diğerleri bıkkınlık, korku, minnet."),
 Q(N('Our son is keen on swimming.'),
   'He enjoys it and wants to do it often.',
   ['He is very fast and wins many races.', 'He has to do it because of school.'],
   "'keen on' hevesli olmaktır; başarı ya da zorunluluk değil."),
],
"proud of ...":[
 Q("Your son has just won the school science prize. What could you tell him?","I'm so proud of you. You worked really hard.",["I'm so tired of you. You worked really hard.","I'm so afraid of you. You worked really hard."],"Başarı karşısında gurur: proud of. Diğerleri bu durumda anlamsız."),
 Q("Which phrase means “-le gurur duymak”?","proud of ...",["fond of ...","good at ...","keen on ..."],"proud of = gurur duymak; fond of sevmek, good at yetenek."),
 Q(N("We're so proud of our daughter."),
   'What she has done makes us very pleased.',
   ["We think we're better than she is.", 'She makes us feel rather shy and nervous.'],
   "'proud of' gurur duymaktır; kibir anlamı yok."),
],
"fond of ...":[
 Q("Someone sees you hugging an old cat. What could you say?","I'm very fond of her. She's been with me for years.",["I'm very proud of her. She's been with me for years.","I'm very good at her. She's been with me for years."],"fond of = sevgi/düşkünlük; kedi için sevgi söylenir. 'good at her' dilsel olarak yanlıştır, 'proud of' başarı gerektirir."),
 Q("Which phrase means “-i sevmek, -e düşkün olmak”?","fond of ...",["afraid of ...","interested in ...","tired of ..."],"fond of = sevgi beslemek; diğerleri korku, ilgi, bıkkınlık."),
 Q(N('My grandfather is very fond of his garden.'),
   'He loves it very much.',
   ['He spends a lot of money on it.', 'He is thinking of selling it.'],
   "'fond of' sevgi ve düşkünlüktür; masraf anlatmaz."),
],
"tired of ...":[
 Q("You've eaten pasta for six days in a row. What could you say at the table?","I'm tired of pasta. Can we have rice today?",["I'm fond of pasta. Can we have rice today?","I'm keen on pasta. Can we have rice today?"],"Bıkkınlık: tired of. Diğerleri değişiklik isteğiyle çelişir."),
 Q("Which phrase means “-den bıkmak”?","tired of ...",["afraid of ...","proud of ...","good at ..."],"tired of = -den bıkmak/usanmak."),
 Q(N("I'm tired of waiting for him."),
   "I'm bored and annoyed with it.",
   ["I'm sleepy because I waited.", "I'm worried while I wait."],
   "'tired of' bıkmaktır; 'tired from' (yorgunluk) ile karışmasın."),
],
"depend on ...":[
 Q("A friend says, “Will you really be there at six?” You want to reassure her. What could you say?","Don't worry. You can depend on me.",["Don't worry. You can belong to me.","Don't worry. You can succeed in me."],"depend on = -e güvenmek, bel bağlamak. Diğer fiiller bu bağlamda anlamsız."),
 Q("Which phrase means “-e bağlı olmak”?","depend on ...",["belong to ...","succeed in ...","believe in ..."],"depend on = bağlı olmak/güvenmek; belong to = ait olmak."),
 Q(N('The picnic will depend on the weather.'),
   'The weather will decide whether it happens.',
   ['The picnic will change what the weather does.', 'We are sure the weather will help the picnic.'],
   "'depend on' 'bağlı olmak' demektir; güven ifadesi değil."),
],
"rely on ...":[
 Q("Your manager asks if the new assistant is trustworthy. What could you say?","Yes, you can rely on her to finish everything.",["Yes, you can believe in her to finish everything.","Yes, you can belong to her to finish everything."],"rely on someone to do = birine güvenmek, bel bağlamak. believe in 'varlığına/değerine inanmak'tır; belong to ait olmaktır."),
 Q("Which phrase means “-e bel bağlamak, -e güvenmek”?","rely on ...",["succeed in ...","complain about ...","ask for ..."],"rely on = güvenmek; diğerleri başarmak, şikâyet etmek, istemek."),
 Q(N('You can rely on Deniz. She never lets people down.'),
   'She is someone you can trust to help.',
   ['She is someone who depends on your help.', 'You can rest your weight against her.'],
   "'rely on' güvenmektir; yaslanmak ya da muhtaç olmak değil."),
],
"believe in ...":[
 Q("A student asks what you think will make her a better writer. What could you say?","I believe in practice. Write a little every day.",["I belong to practice. Write a little every day.","I succeed in practice. Write a little every day."],"believe in = -e inanmak (değerine inanmak). Diğer fiiller anlamsız."),
 Q("Which phrase means “-e inanmak”?","believe in ...",["depend on ...","belong to ...","succeed in ..."],"believe in = inanmak; depend on = bağlı olmak."),
 Q(N('I believe in my team.'),
   "I'm confident that they can succeed.",
   ["I accept that they're telling me the truth.", 'I think they are real and not invented.'],
   "'believe in' burada güven duymaktır; 'believe someone' (söylediğine inanmak) farklıdır."),
],
"belong to ...":[
 Q("You find a phone on a bench. What could you ask the people nearby?","Excuse me, does this phone belong to anyone here?",["Excuse me, does this phone depend on anyone here?","Excuse me, does this phone succeed in anyone here?"],"belong to = ait olmak (sahiplik). Diğerleri anlamsız."),
 Q("Which phrase means “-e ait olmak”?","belong to ...",["rely on ...","believe in ...","succeed in ..."],"belong to = ait olmak."),
 Q(N('This bag belongs to Mert.'),
   'He is its owner.',
   ['He is carrying it for now.', 'He wants to have it.'],
   "'belong to' sahiplik bildirir; taşımak ya da istemek değil."),
],
"succeed in ...":[
 Q("Your friend wants to pass his driving test. What could you wish him?","I hope you succeed in passing it this time.",["I hope you belong to passing it this time.","I hope you depend on passing it this time."],"succeed in + -ing = başarmak. Diğer fiiller uymaz."),
 Q("Which phrase means “-de başarılı olmak”?","succeed in ...",["believe in ...","rely on ...","ask for ..."],"succeed in = başarmak; believe in = inanmak."),
 Q(N('After three tries, she succeeded in passing the test.'),
   'She finally managed to do it.',
   ['She continued with the next test.', "She tried hard but didn't manage it."],
   "'succeed in' başarmaktır; 'succeed' (yerine geçmek) ya da sadece denemek değil."),
],
"apologise for ...":[
 Q("You have spilled coffee on a stranger's laptop. What could you say?","I'm so sorry. Let me apologise for the mess.",["I'm so sorry. Let me complain about the mess.","I'm so sorry. Let me ask for the mess."],"apologise for = özür dilemek. Diğerleri kendi hatan için uygun değil."),
 Q("Which phrase means “-den dolayı özür dilemek”?","apologise for ...",["complain about ...","grateful for ...","ask for ..."],"apologise for = özür dilemek; complain about = şikâyet etmek."),
 Q(N('I must apologise for my late reply.'),
   "I'm sorry that I answered so slowly.",
   ["I'm explaining why I won't answer.", "I'm asking you to answer me sooner."],
   "'apologise for' özür dilemektir; mazeret sunmak şart değildir."),
],
"complain about ...":[
 Q("The hotel room has no hot water. What could you say at reception?","I'd like to complain about the shower in my room.",["I'd like to apologise for the shower in my room.","I'd like to be grateful for the shower in my room."],"complain about = şikâyet etmek. Diğerleri sorun karşısında uymaz."),
 Q("Which phrase means “-den şikâyet etmek”?","complain about ...",["apologise for ...","ask for ...","grateful for ..."],"complain about = şikâyet etmek."),
 Q(N('Guests often complain about the noise.'),
   "They say they're unhappy with it.",
   ['They ask politely what is causing it.', 'They make a lot of it themselves.'],
   "'complain about' şikâyet etmektir; merakla sormak değil."),
],
"ask for ...":[
 Q("You don't understand the homework. What could you say to the teacher?","Could I ask for some extra help with it?",["Could I complain about some extra help with it?","Could I apologise for some extra help with it?"],"ask for = istemek (rica). Diğerleri uymaz."),
 Q("Which phrase means “-i rica etmek, istemek”?","ask for ...",["complain about ...","succeed in ...","depend on ..."],"ask for = istemek."),
 Q(N("If you're lost, ask for directions."),
   'Request information about the way.',
   ['Ask a question about who someone is.', 'Ask someone to walk the whole way for you.'],
   "'ask for' bir şeyi istemektir; 'ask about' (hakkında soru) ile karışmasın."),
],
"grateful for ...":[
 Q("A neighbour looked after your cat all week. What could you say?","I'm really grateful for your help with the cat.",["I'm really tired of your help with the cat.","I'm really afraid of your help with the cat."],"grateful for = minnettar olmak. Diğerleri yardım karşısında uymaz."),
 Q("Which phrase means “-e minnettar olmak”?","grateful for ...",["proud of ...","fond of ...","apologise for ..."],"grateful for = minnettar olmak; proud of = gurur duymak."),
 Q(N("I'm really grateful for your advice."),
   'I want to thank you for it.',
   ["I'd like you to give me some.", "I'm pleased that I gave it."],
   "'grateful for' minnettarlıktır; rica değil."),
],
"a reason for ...":[
 Q("Your boss asks you why the report is two days late. What could you say?","There was a reason for the delay: the system crashed.",["There was an increase in the delay: the system crashed.","There was a solution to the delay: the system crashed."],"a reason for = nedeni olmak. Diğer isim kalıpları anlamca uymaz."),
 Q("Which phrase means “bir sebep, bir gerekçe”?","a reason for ...",["a lack of ...","a demand for ...","the key to ..."],"a reason for = ... için bir neden."),
 Q(N("There's a reason for the delay."),
   'Something has caused it.',
   ['Something has resulted from it.', 'It is a sensible thing to delay.'],
   "'reason for' neden demektir; sonuç ya da 'reasonable' değil."),
],
"an increase in ...":[
 Q("A news reporter says that last year's bus ticket cost 2 lira and now it costs 3. What is happening?","There has been an increase in bus ticket prices.",["There has been a lack of bus ticket prices.","There has been a solution to bus ticket prices."],"an increase in = ...de artış. Diğerleri anlamca uymaz."),
 Q("Which phrase means “-de artış”?","an increase in ...",["a lack of ...","a reason for ...","a demand for ..."],"an increase in = artış; a lack of = eksiklik."),
 Q(N('The report shows an increase in car sales.'),
   'More cars are being sold than before.',
   ['Cars are being sold at higher prices.', 'Car sellers are earning a smaller share.'],
   "'an increase in sales' satış miktarının artmasıdır; fiyat artışı değil."),
],
"a solution to ...":[
 Q("Your flat is always cold. A friend says he has found something that fixes it. What could he say?","I think I've found a solution to your heating problem.",["I think I've found a reason for your heating problem.","I think I've found a lack of your heating problem."],"a solution to = ...in çözümü. Diğerleri uymaz."),
 Q("Which phrase means “-in çözümü”?","a solution to ...",["a reason for ...","an increase in ...","the key to ..."],"a solution to = çözüm; a reason for = neden."),
 Q(N('Scientists are looking for a solution to this problem.'),
   'They want a way to fix it.',
   ['They want a liquid that mixes with it.', 'They want to find out who caused it.'],
   "'solution to' çözümdür; kimyadaki 'çözelti' anlamı burada yok."),
],
"a lack of ...":[
 Q("Why did the plants die? The gardener says they had no water at all. What could she say?","It was a lack of water, nothing else.",["It was an increase in water, nothing else.","It was a demand for water, nothing else."],"a lack of = eksikliği. Diğerleri durumu açıklamaz."),
 Q("Which phrase means “-in eksikliği, yokluğu”?","a lack of ...",["an increase in ...","a demand for ...","a reason for ..."],"a lack of = eksiklik."),
 Q(N('The project failed because of a lack of money.'),
   "There wasn't enough of it.",
   ['Someone had wasted all of it.', 'There was too much of it.'],
   "'a lack of' eksikliktir; israf anlamı taşımaz."),
],
"a demand for ...":[
 Q("Many new coffee shops are opening in your town. Why?","There is a demand for good coffee in this area.",["There is a lack of good coffee in this area, so people stay away.","There is a solution to good coffee in this area."],"a demand for = ...e talep. Diğerleri durumu açıklamaz."),
 Q("Which phrase means “-e talep, istek”?","a demand for ...",["a lack of ...","a reason for ...","the key to ..."],"a demand for = talep."),
 Q(N("There's a huge demand for electric cars."),
   'Lots of people want to buy them.',
   ['People are protesting to get them banned.', 'Sellers are asking very high prices for them.'],
   "'demand for' taleptir; protesto ya da fiyat değil."),
],
"the key to ...":[
 Q("A student asks you what the secret of a good memory is. What could you say?","Repetition is the key to a good memory.",["Repetition is the lack of a good memory.","Repetition is the demand for a good memory."],"the key to = ...in anahtarı. Diğerleri uymaz."),
 Q("Which phrase means “-in anahtarı, sırrı”?","the key to ...",["a solution to ...","a reason for ...","an increase in ..."],"the key to = anahtar, başarının sırrı."),
 Q(N('Regular practice is the key to success.'),
   'It is what matters most for doing well.',
   ['It is what opens the door of the building.', 'It is the answer sheet for the test.'],
   "Mecazi 'key' en önemli etkendir; gerçek anahtar ya da cevap anahtarı değil."),
],
"in charge of ...":[
 Q("A visitor asks who runs the library today. A colleague points to Ms Gray. What could she say?","Ms Gray is in charge of the library today.",["Ms Gray is on behalf of the library today.","Ms Gray is in terms of the library today."],"in charge of = sorumlu. Diğer sabit öbekler anlamca uymaz."),
 Q("Which phrase means “-den sorumlu olmak”?","in charge of ...",["on behalf of ...","in addition to ...","as a result of ..."],"in charge of = sorumlu; on behalf of = adına."),
 Q(N('Ms Kaya is in charge of the new team.'),
   'She is responsible for leading it.',
   ['She pays the costs of running it.', 'She is blaming it for something.'],
   "'in charge of' sorumlu olmaktır; 'charge' (ücret, suçlama) değil."),
],
"on behalf of ...":[
 Q("You are the class president and you thank the headteacher for the whole class. What could you say?","On behalf of my classmates, thank you for the trip.",["In terms of my classmates, thank you for the trip.","In charge of my classmates, thank you for the trip."],"on behalf of = adına. Diğerleri uymaz."),
 Q("Which phrase means “-in adına”?","on behalf of ...",["in charge of ...","as a result of ...","in terms of ..."],"on behalf of = adına, temsilen."),
 Q(N("I'm speaking on behalf of the whole class."),
   "I'm representing everyone in it.",
   ["I'm talking about everyone in it.", "I'm standing behind everyone in it."],
   "'on behalf of' 'adına' demektir; 'hakkında' ya da 'arkasında' değil."),
],
"in terms of ...":[
 Q("You compare two flats. One is cheap but far. What could you say?","In terms of price, this one is better, but it's far.",["On behalf of price, this one is better, but it's far.","As a result of price, this one is better, but it's far."],"in terms of = ... açısından. Diğerleri uymaz."),
 Q("Which phrase means “... açısından, ... bakımından”?","in terms of ...",["on behalf of ...","in charge of ...","in addition to ..."],"in terms of = ... açısından."),
 Q(N('In terms of price, this phone is the best.'),
   'When we think about cost, it wins.',
   ['According to the sales rules, it wins.', 'If we pay in parts, it wins.'],
   "'in terms of' 'açısından' demektir; 'terms' (şartlar, taksit) değil."),
],
"as a result of ...":[
 Q("Why are some trains late? You know about a signal failure. What could you say?","As a result of a signal failure, trains are late.",["In terms of a signal failure, trains are late.","In addition to a signal failure, trains are late."],"as a result of = sonucunda (neden-sonuç). Diğerleri neden bildirmez."),
 Q("Which phrase means “... sonucunda, ... yüzünden”?","as a result of ...",["in charge of ...","on behalf of ...","in addition to ..."],"as a result of = sonucunda."),
 Q(N('As a result of the storm, the school was closed.'),
   'The storm caused it to shut.',
   ['The school shut before the storm.', 'The storm happened because it shut.'],
   "'as a result of' ardından sebep gelir; sonuç okulun kapanmasıdır."),
],
"in addition to ...":[
 Q("Your teacher asks what you do besides studying. You also run a shop. What could you say?","In addition to my studies, I run a small shop.",["As a result of my studies, I run a small shop.","In terms of my studies, I run a small shop."],"in addition to = yanı sıra, ek olarak. Diğerleri uymaz."),
 Q("Which phrase means “... -in yanı sıra, ek olarak”?","in addition to ...",["as a result of ...","in terms of ...","in charge of ..."],"in addition to = yanı sıra."),
 Q(N('In addition to English, she speaks Spanish.'),
   'She speaks both of these languages.',
   ['She speaks one language instead of the other.', 'She speaks one language better than the other.'],
   "'in addition to' 'yanı sıra' demektir; 'yerine' değil."),
],
}

# Düzeltmeler (bağlam/anlam çeldiricileri)
QX["fond of ..."][0]=Q("Someone sees you stroking an old cat. What could you say?","I'm very fond of her. She's been with me for years.",["I'm very tired of her. She's been with me for years.","I'm very afraid of her. She's been with me for years."],"fond of = sevgi, düşkünlük. Diğerleri uzun yıllar birlikte olmakla ve okşamakla çelişir.")
QX["rely on ..."][0]=Q("Your manager asks if the new assistant will finish on time. What could you say?","Yes, you can rely on her to finish everything.",["Yes, you can complain about her to finish everything.","Yes, you can apologise for her to finish everything."],"rely on = güvenmek. Diğer iki kalıp bu cümlede anlamsızdır.")
QX["depend on ..."][0]=Q("A friend asks, “Will you really be there at six?” What could you say to reassure her?","Don't worry. You can depend on me.",["Don't worry. You can complain about me.","Don't worry. You can apologise for me."],"depend on = güvenmek, bel bağlamak. Diğerleri güven vermez.")



















QX["good at ..."][0]=Q("Your team needs someone to do the budget. Why do you suggest Lena?","She's good at numbers and rarely makes mistakes.",["She's afraid of numbers and rarely makes mistakes.","She's tired of numbers and rarely makes mistakes."],"good at = yetenekli. Diğerleri bu öneriyi desteklemez.")
