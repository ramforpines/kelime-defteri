# Elle yazılmış sorular: Phrasal verb çerçeveleri
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
QX={
"get along with ...":[
 Q("A friend asks about your new flatmates. You have no problems with them at all. What could you say?","We get along with each other really well.",["We fall out with each other really often.","We put up with each other really badly."],"get along with = iyi geçinmek. Diğerleri kötü ilişkiyi anlatır."),
 Q("Which phrase means “biriyle iyi geçinmek”?","get along with ...",["fall out with ...","look up to ...","break up with ..."],"get along with = iyi anlaşmak; fall out with = arası bozulmak."),
 Q("Which sentence uses “get along with” correctly?","I get along with my boss, so work is a pleasure.",["I get along with my boss, so we haven't spoken for months.","I get along with my boss, so I'm leaving the company."],"İyi geçinmek olumlu bir ilişkidir; diğer cümleler çelişir."),
],
"fall out with ...":[
 Q("You and your best friend had a big argument and now you don't speak. What could you say?","I fell out with Ali last week over money.",["I got along with Ali last week over money.","I looked up to Ali last week over money."],"fall out with = arası bozulmak (tartışma). Diğerleri uymaz."),
 Q("Which phrase means “biriyle arası bozulmak, küsmek”?","fall out with ...",["get along with ...","get over ...","put up with ..."],"fall out with = küsmek, bozuşmak."),
 Q("Which sentence uses “fall out with” correctly?","They fell out with each other and haven't spoken since.",["They fell out with each other and went on holiday happily.","They fell out with each other and are now best friends."],"Arası bozulmak, konuşmamakla uyumludur; diğerleri çelişir."),
],
"look up to ...":[
 Q("Someone asks who your hero is. It is your grandfather, who has always been a role model. What could you say?","I've always looked up to my grandfather.",["I've always put up with my grandfather.","I've always fallen out with my grandfather."],"look up to = saygı duymak, örnek almak. Diğerleri bu duyguyu anlatmaz."),
 Q("Which phrase means “saygı duymak, örnek almak”?","look up to ...",["put up with ...","get over ...","look after ..."],"look up to = saygı duymak."),
 Q("Which sentence uses “look up to” correctly?","Young players look up to him because he's so honest.",["Young players look up to him, so they never listen to him.","Young players look up to the sky because he's tall."],"look up to = saygı duymak; diğer cümleler bu anlamı bozar."),
],
"put up with ...":[
 Q("Your neighbour plays loud music every night, but you never complain. What could you say?","I just put up with the noise because he's kind.",["I just look up to the noise because he's kind.","I just get over the noise because he's kind."],"put up with = katlanmak. Diğerleri uymaz."),
 Q("Which phrase means “katlanmak, tahammül etmek”?","put up with ...",["look up to ...","get along with ...","give up ..."],"put up with = tahammül etmek."),
 Q("Which sentence uses “put up with” correctly?","I can't put up with the smell in this room any longer.",["I can't put up with the smell, so I love this room.","I can't put up with the smell, but I enjoy it every day."],"Katlanamamak rahatsızlığı anlatır; diğerleri çelişir."),
],
"get over ...":[
 Q("Your friend was very ill last month. Now she is fine again. What could you say?","She's got over the flu and is back at work.",["She's put off the flu and is back at work.","She's called off the flu and is back at work."],"get over = atlatmak, iyileşmek. Diğerleri uymaz."),
 Q("Which phrase means “(hastalığı, üzüntüyü) atlatmak”?","get over ...",["put up with ...","break down","fall out with ..."],"get over = atlatmak."),
 Q("Which sentence uses “get over” correctly?","It took him a long time to get over the loss of his dog.",["It took him a long time to get over the shop near his house.","It took him a long time to get over the bridge of a dog."],"get over duygusal/zor bir durumu atlatmak; diğerleri anlamsız."),
],
"break up with ...":[
 Q("A colleague looks sad because her relationship has ended. What could she say?","I broke up with my boyfriend last night.",["I fell out with my boyfriend last night, and we are together.","I got along with my boyfriend last night."],"break up with = ayrılmak (ilişki). Diğerleri ayrılığı anlatmaz."),
 Q("Which phrase means “(sevgiliden) ayrılmak”?","break up with ...",["get along with ...","look up to ...","get over ..."],"break up with = ilişkiyi bitirmek."),
 Q("Which sentence uses “break up with” correctly?","She decided to break up with him after the argument.",["She decided to break up with him, so they got married.","She decided to break up with the car after the argument."],"break up with kişiyle ilişkiyi bitirmek; diğerlerinde çelişki var."),
],
"put off ...":[
 Q("Your friend keeps saying, “I'll clean my room tomorrow,” every day. What could you say?","Stop putting off cleaning your room!",["Stop calling off cleaning your room!","Stop setting up cleaning your room!"],"put off = ertelemek. Diğerleri bu bağlamda uymaz."),
 Q("Which phrase means “ertelemek”?","put off ...",["call off ...","set up ...","carry on"],"put off = ertelemek; call off = iptal etmek."),
 Q("Which sentence uses “put off” correctly?","We put off the picnic until next week because of the rain.",["We put off the picnic and we made it happen today.","We put off the picnic and ate it all."],"put off = ileri bir tarihe bırakmak; diğerleri çelişir."),
],
"call off ...":[
 Q("The concert will not take place at all, because the singer is ill. What could the organiser say?","We've had to call off the concert.",["We've had to carry on with the concert.","We've had to set up the concert."],"call off = iptal etmek. Diğerleri uymaz."),
 Q("Which phrase means “iptal etmek”?","call off ...",["put off ...","set up ...","run out of ..."],"call off = iptal etmek; put off = ertelemek."),
 Q("Which sentence uses “call off” correctly?","They called off the trip, so nobody is going anywhere.",["They called off the trip, so we all left at nine.","They called off the trip, so we packed our bags."],"Gezi iptal edilirse kimse gitmez; diğerleri çelişir."),
],
"carry on":[
 Q("You are speaking, but the teacher walks in. She says she doesn't want to interrupt. What does she say?","Please carry on. I'll just sit here.",["Please call off. I'll just sit here.","Please turn up. I'll just sit here."],"carry on = devam etmek. Diğerleri bu bağlamda uymaz."),
 Q("Which phrase means “devam etmek, sürdürmek”?","carry on",["break down","give up ...","take off"],"carry on = devam etmek; give up = vazgeçmek."),
 Q("Which sentence uses “carry on” correctly?","Despite the rain, the runners carried on to the finish.",["Despite the rain, the runners carried on and stopped at once.","Despite the rain, the runners carried on to the cinema in a car."],"carry on = durmadan devam etmek; diğerleri çelişir."),
],
"set up ...":[
 Q("Two friends want to start their own bakery. What could one say?","We're going to set up a bakery next year.",["We're going to call off a bakery next year.","We're going to run out of a bakery next year."],"set up = kurmak. Diğerleri uymaz."),
 Q("Which phrase means “kurmak, oluşturmak”?","set up ...",["give up ...","look up ...","turn down ..."],"set up = kurmak."),
 Q("Which sentence uses “set up” correctly?","He set up the tent before it got dark.",["He set up the tent and nobody saw it.","He set up the tent by burning it."],"set up = kurmak; diğerleri anlamla çelişir."),
],
"run out of ...":[
 Q("You open the fridge and see that the last egg is gone. What could you say?","We've run out of eggs. I'll buy some.",["We've set up eggs. I'll buy some.","We've looked after eggs. I'll buy some."],"run out of = bitirmek, kalmamak. Diğerleri uymaz."),
 Q("Which phrase means “(bir şeyi) bitirmek, kalmamak”?","run out of ...",["look after ...","find out ...","pick up ..."],"run out of = tükenmek."),
 Q("Which sentence uses “run out of” correctly?","The car ran out of petrol on the motorway.",["The car ran out of petrol, so the tank was full.","The car ran out of petrol and drove for hours."],"Yakıt bitince araç durur; diğerleri çelişir."),
],
"turn up":[
 Q("Your friend said she'd come to the party but she never arrived. What could you say?","She didn't turn up, so we started without her.",["She didn't turn down, so we started without her.","She didn't look up, so we started without her."],"turn up = gelmek, ortaya çıkmak. Diğerleri uymaz."),
 Q("Which phrase means “ortaya çıkmak, gelmek”?","turn up",["turn down ...","break down","take off"],"turn up = gelmek; turn down = reddetmek."),
 Q("Which sentence uses “turn up” correctly?","Not many people turned up at the meeting.",["Not many people turned up the meeting.","Not many people turned up it in a book."],"turn up = toplantıya gelmek; nesne almaz."),
],
"find out ...":[
 Q("You want to know when the shop opens. What could you say?","I'll call them to find out when it opens.",["I'll call them to turn down when it opens.","I'll call them to put up with when it opens."],"find out = öğrenmek. Diğerleri uymaz."),
 Q("Which phrase means “öğrenmek, keşfetmek”?","find out ...",["work out ...","go over ...","look up ..."],"find out = bilgiyi öğrenmek."),
 Q("Which sentence uses “find out” correctly?","I found out the truth when she told me yesterday.",["I found out the truth, so I didn't know anything.","I found out the truth by never asking about it."],"find out = öğrenmek; diğerleri çelişir."),
],
"work out ...":[
 Q("You and your friend need to know how much each person pays. What could you say?","Let me work out how much we each owe.",["Let me turn down how much we each owe.","Let me put off how much we each owe."],"work out = hesaplamak, çözmek. Diğerleri uymaz."),
 Q("Which phrase means “(sorunu) çözmek, hesaplamak”?","work out ...",["find out ...","look up ...","point out ..."],"work out = bir sorunu çözmek."),
 Q("Which sentence uses “work out” correctly?","She worked out the answer by herself in minutes.",["She worked out the answer, so she gave it up.","She worked out the answer and nobody knows it."],"work out = çözmek; diğerleri çelişir."),
],
"look up ...":[
 Q("You see an unknown word in a book. You want to check its meaning. What could you say?","I'll look it up in my dictionary.",["I'll look after it in my dictionary.","I'll look out it in my dictionary."],"look up = sözlükte aramak. Diğerleri uymaz."),
 Q("Which phrase means “(sözlükte, rehberde) aramak, bakmak”?","look up ...",["look after ...","find out ...","go over ..."],"look up = sözlükten bakmak."),
 Q("Which sentence uses “look up” correctly?","I looked up the train times online.",["I looked up the train times, but I didn't use my phone or the web.","I looked up the train, so it moved."],"look up = bilgi aramak; diğerlerinde anlam yok."),
],
"point out ...":[
 Q("During a lesson, the teacher shows the class where the mistakes are. What could she say?","Let me point out the errors in your essay.",["Let me put off the errors in your essay.","Let me turn up the errors in your essay."],"point out = dikkat çekmek, göstermek. Diğerleri uymaz."),
 Q("Which phrase means “-e dikkat çekmek, belirtmek”?","point out ...",["find out ...","work out ...","go over ..."],"point out = işaret etmek, belirtmek."),
 Q("Which sentence uses “point out” correctly?","He pointed out that the shop closes at five.",["He pointed out that the shop and nothing about it.","He pointed out that he doesn't say anything."],"point out = belirtmek; diğerleri çelişir."),
],
"go over ...":[
 Q("Before the test, you want to review the main points with a friend. What could you say?","Shall we go over the main points once more?",["Shall we turn up the main points once more?","Shall we give up the main points once more?"],"go over = gözden geçirmek. Diğerleri uymaz."),
 Q("Which phrase means “gözden geçirmek, tekrar etmek”?","go over ...",["find out ...","work out ...","point out ..."],"go over = gözden geçirmek."),
 Q("Which sentence uses “go over” correctly?","We went over the plan twice to avoid mistakes.",["We went over the plan, so we never read it.","We went over the plan, so we threw it away."],"go over = gözden geçirmek; diğerleri çelişir."),
],
"pick up ...":[
 Q("Your sister's train arrives at six and you have a car. What could you say?","I'll pick you up from the station at six.",["I'll put you off from the station at six.","I'll turn you up from the station at six."],"pick up = yoldan almak. Diğerleri uymaz."),
 Q("Which phrase means “(birini) yoldan almak, kaldırmak”?","pick up ...",["look after ...","give up ...","set up ..."],"pick up = almak."),
 Q("Which sentence uses “pick up” correctly?","Could you pick up some bread on the way home?",["Could you pick up some bread, but not buy any?","Could you pick up some bread and leave it?"],"pick up = alıp getirmek; diğerleri çelişir."),
],
"give up ...":[
 Q("Your friend smokes twenty cigarettes a day, but the doctor said it's dangerous. What could you suggest?","I think you should give up smoking.",["I think you should turn up smoking.","I think you should carry on smoking."],"give up = bırakmak. 'carry on' sürdürmek demektir."),
 Q("Which phrase means “bırakmak, vazgeçmek”?","give up ...",["carry on","put off ...","look after ..."],"give up = vazgeçmek; carry on = devam etmek."),
 Q("Which sentence uses “give up” correctly?","After three tries, he gave up trying to fix the radio.",["After three tries, he gave up and kept trying for hours.","After three tries, he gave up and fixed it again."],"give up = vazgeçmek; diğerleri çelişir."),
],
"take off":[
 Q("You are at the airport and the passengers are waiting to leave. What does the pilot say?","We're ready to take off in five minutes.",["We're ready to turn down in five minutes.","We're ready to run out of in five minutes."],"take off = havalanmak. Diğerleri uymaz."),
 Q("Which phrase means “havalanmak; (giysi) çıkarmak”?","take off",["break down","pick up ...","turn up"],"take off = havalanmak."),
 Q("Which sentence uses “take off” correctly?","Please take off your shoes before you enter.",["Please take off your shoes and put them on.","Please take off your shoes and walk with them on."],"take off = çıkarmak; diğerleri çelişir."),
],
"look after ...":[
 Q("Your parents are away for the weekend and your little brother is at home. What could you say?","I have to look after my brother this weekend.",["I have to look up my brother this weekend.","I have to look out my brother this weekend."],"look after = bakmak (çocuğa). Diğerleri uymaz."),
 Q("Which phrase means “-e bakmak, -i gözetmek”?","look after ...",["look up ...","look up to ...","pick up ..."],"look after = bakmak."),
 Q("Which sentence uses “look after” correctly?","Could you look after my plants while I'm away?",["Could you look after my plants and ignore them?","Could you look after my plants and break them?"],"look after = bakmak; diğerleri çelişir."),
],
"turn down ...":[
 Q("A company offers you a job, but you don't want it. What could you say?","I'm sorry, but I have to turn down your offer.",["I'm sorry, but I have to turn up your offer.","I'm sorry, but I have to call off your offer."],"turn down = reddetmek. Diğerleri uymaz."),
 Q("Which phrase means “reddetmek; (sesi) kısmak”?","turn down ...",["turn up","call off ...","give up ..."],"turn down = reddetmek."),
 Q("Which sentence uses “turn down” correctly?","She turned down the invitation because she was busy.",["She turned down the invitation and came to the party.","She turned down the invitation and said thank you for coming."],"turn down = reddetmek; diğerleri çelişir."),
],
"break down":[
 Q("Your car stops working on the motorway. What could you tell the police?","My car broke down about two kilometres ago.",["My car took off about two kilometres ago.","My car turned up about two kilometres ago."],"break down = bozulmak. Diğerleri uymaz."),
 Q("Which phrase means “bozulmak, arızalanmak”?","break down",["take off","turn up","pick up ..."],"break down = bozulmak."),
 Q("Which sentence uses “break down” correctly?","Our washing machine broke down, so we need a repairman.",["Our washing machine broke down, so it works fine.","Our washing machine broke down and washed the clothes perfectly."],"break down = bozulmak; diğerleri çelişir."),
],
}

# Düzeltmeler
QX["turn up"][2]=Q("Which sentence uses “turn up” correctly?","Not many people turned up at the meeting.",["Not many people turned up the offer at the meeting.","Not many people turned up their jobs at the meeting."],"turn up = gelmek, ortaya çıkmak; 'turn down' (reddetmek) ile karışmasın.")
QX["turn up"][2]["q"]="Which sentence uses “turn up” correctly?"
QX["turn up"][2]=Q("Which sentence uses “turn up” correctly?","Only five guests turned up, so we had lots of food left.",["Only five guests turned up the invitation, so we had lots of food left.","Only five guests turned up their jobs, so we had lots of food left."],"turn up = (davete) gelmek, nesne almaz. Diğerlerinde 'reddetmek' anlamı verilmiş.")
QX["look up ..."][2]=Q("Which sentence uses “look up” correctly?","I looked up the train times online before leaving.",["I looked up my grandmother while she was ill at home.","I looked up my little brother, so he went to bed."],"look up = bilgi aramak (kelime, saat vb.). Diğerleri 'look after' (bakmak) anlamında yanlış kullanılmış.")
QX["point out ..."][2]=Q("Which sentence uses “point out” correctly?","She pointed out that the bridge was closed, so we took another road.",["She pointed out the meeting for next week, so we cancelled it.","She pointed out the picnic to another day, so we stayed in."],"point out = dikkat çekmek, belirtmek. Diğerleri 'call off / put off' anlamında yanlış.")
QX["find out ..."][2]=Q("Which sentence uses “find out” correctly?","I found out that the museum is closed on Mondays.",["I found out the museum's roof, so it was repaired.","I found out my old neighbour in the hospital last week."],"find out = öğrenmek. Diğerleri 'fix' veya 'look after' anlamında hatalı.")
QX["work out ..."][2]=Q("Which sentence uses “work out” correctly?","He couldn't work out why the machine kept stopping.",["He couldn't work out the invitation to the party at all.","He couldn't work out the trip until next summer."],"work out = anlamak/çözmek. Diğerleri 'turn down' ve 'put off' yerine yanlış kullanılmış.")
QX["go over ..."][2]=Q("Which sentence uses “go over” correctly?","Let's go over your speech once more before the interview.",["Let's go over your speech because the plane is cancelled.","Let's go over your friend because she isn't well."],"go over = gözden geçirmek. Diğerleri 'call off' ve 'look after' anlamında yanlış.")
QX["give up ..."][2]=Q("Which sentence uses “give up” correctly?","He gave up chocolate because the doctor told him to.",["He gave up his little sister while their parents were away.","He gave up the teacher's name in the dictionary."],"give up = bırakmak. Diğerleri 'look after' ve 'look up' anlamında yanlış.")
QX["take off"][2]=Q("Which sentence uses “take off” correctly?","It was hot, so I took off my jacket.",["It was hot, so I took off the car, and it stopped.","It was hot, so I took off the problem with my friend."],"take off = (giysiyi) çıkarmak, havalanmak. Diğerleri başka anlam yükler.")
QX["pick up ..."][2]=Q("Which sentence uses “pick up” correctly?","I'll pick up the dry cleaning on my way to work.",["I'll pick up my sick aunt, so she feels better in a week.","I'll pick up the meeting until next Friday."],"pick up = alıp getirmek. Diğerleri 'get over' ve 'put off' anlamında yanlış.")
QX["turn down ..."][2]=Q("Which sentence uses “turn down” correctly?","She turned down the job because the salary was too low.",["She turned down the party and all the guests arrived.","She turned down the offer and accepted it at once."],"turn down = reddetmek. Diğerleri çelişir.")
