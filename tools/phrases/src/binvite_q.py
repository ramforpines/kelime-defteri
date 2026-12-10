# Elle yazılmış kalıp soruları. f1: durum->kalıp, f2: Türkçe->kalıp, f4: doğru kullanım.
def S(q,c,w,e):return {'q':q+' What could you say?','c':c,'w':w,'e':e}
def M(tr,c,w,e):return {'q':'Which phrase means “%s”?'%tr,'c':c,'w':w,'e':e}
def U(k,c,w,e):return {'q':'Which sentence uses “%s” correctly?'%k.replace(' ...','').replace('...','').strip(),'c':c,'w':w,'e':e}
QX={}
QX.update({
"Would you like to come to ...?":[
 S("You are having a barbecue next Sunday. You want to invite a classmate.","Would you like to come to my barbecue on Sunday?",["Thank you, I'd love to come to your barbecue.","Sorry, I won't be able to come to the barbecue on Sunday."],"Davet için 'Would you like to come to'; diğerleri davete verilen cevaplardır."),
 M("... gelmek ister misin?","Would you like to come to ...?",["Sorry, I won't be able to come.","Shall we meet outside ...?"],"Davet eder; diğerleri reddetme ve buluşma yeri önerisi."),
 U("Would you like to come to ...?","Would you like to come to my wedding next month?",["Would you like to come to my wedding? Yes, I'd love to.","Would you like to come to my wedding last year?"],"Davet gelecek bir etkinlik içindir; cevabı içermez ve geçmişe uymaz.")],
"I'd like to invite you to ...":[
 S("You want to invite your teacher to your graduation ceremony, and you want to sound polite.","I'd like to invite you to my graduation ceremony.",["Sorry, I won't be able to come to your graduation ceremony.","What time shall we meet at my graduation ceremony?"],"Resmî davet: 'I'd like to invite you to'; diğerleri reddetme ve saat sorma."),
 M("Seni ... davet etmek istiyorum","I'd like to invite you to ...",["Sorry, I won't be able to come.","Perhaps some other time."],"Davet eder; diğerleri reddetme ve erteleme."),
 U("I'd like to invite you to ...","I'd like to invite you to dinner on Friday at my place.",["I'd like to invite you to dinner on Friday. Thanks, I'd love to.","I'd like to invite you to dinner on Friday, but I won't be able to come."],"Davet eden kişi cevap vermez ve gelemeyeceğini söylemez.")],
"Are you doing anything on ...?":[
 S("You want to see a film with a friend, but you don't know yet if she is free on Saturday evening.","Are you doing anything on Saturday evening?",["What time shall we meet on Saturday evening?","Let's make it Saturday evening."],"Müsait olup olmadığını 'Are you doing anything on' ile sorarsın; diğerleri saat belirler."),
 M("... günü bir şey yapıyor musun?","Are you doing anything on ...?",["Shall we meet outside ...?","Sorry, I won't be able to come."],"Plan sorar; diğerleri tepki ve saat belirleme."),
 U("Are you doing anything on ...?","Are you doing anything on Friday night? I have two cinema tickets.",["Are you doing anything on Friday night? Yes, I'd love to.","Are you doing anything on Friday night? Sorry, I won't be able to come."],"Plan sorusudur; cevabı 'I'd love to' ya da özür değildir.")],
"Why don't you join us?":[
 S("You are having lunch with friends. A colleague is walking past alone with a tray, and you want to invite him to your table.","Why don't you join us? There's a free seat.",["I'd love to join you, thanks. There's a free seat.","Sorry, I won't be able to join you. There's a free seat."],"Davet için 'Why don't you join us?'; diğerleri davete cevap verir."),
 M("Neden bize katılmıyorsun?","Why don't you join us?",["That sounds like fun.","Perhaps some other time."],"Davettir; diğerleri tepki ve erteleme."),
 U("Why don't you join us?","We're playing cards. Why don't you join us?",["I'm tired, so why don't you join us? I'm going home.","Why don't you join us? We said you are not allowed to play."],"Davet kalıbıdır; eve gitmek ya da yasaklamak davetle çelişir.")],
"I'd love to, thanks.":[
 S("Your friend asks, 'Would you like to come for dinner on Saturday?' You want to accept.","I'd love to, thanks. Can I bring dessert?",["Sorry, I won't be able to come. Can I bring dessert?","Perhaps some other time. Can I bring dessert?"],"Daveti kabul etmek için 'I'd love to, thanks'; diğerleri reddeder ve 'Can I bring dessert?' ile çelişir."),
 M("Çok isterim, teşekkürler.","I'd love to, thanks.",["Perhaps some other time.","Sorry, I won't be able to come."],"Kabul eder; diğerleri reddetme ve erteleme."),
 U("I'd love to, thanks.","A: Would you like to have lunch with me? B: I'd love to, thanks.",["A: I'm so sorry about your accident. B: I'd love to, thanks.","A: What time is it? B: I'd love to, thanks."],"Bu kalıp davete cevaptır; başsağlığına ya da saat sorusuna uymaz.")],
"Sorry, I won't be able to come.":[
 S("A friend invites you to a party on Saturday. You have to work that day.","Sorry, I won't be able to come. I'm working on Saturday.",["I'd love to, thanks. I'm working on Saturday.","That sounds like fun. I'm working on Saturday."],"Reddetmek için 'Sorry, I won't be able to come'; diğerleri kabul eder ve gerekçeyle çelişir."),
 M("Maalesef gelemeyeceğim.","Sorry, I won't be able to come.",["That sounds like fun.","Perhaps some other time."],"Reddeder; diğerleri kabul eder ya da erteler."),
 U("Sorry, I won't be able to come.","Sorry, I won't be able to come to your party. I'll be abroad.",["Sorry, I won't be able to come to your party. I'll be there at eight.","Sorry, I won't be able to come to your party, so see you there!"],"Reddetme; orada olmakla çelişmemeli.")],
"That sounds like fun.":[
 S("A friend says, 'We're going to the lake tomorrow for a swim.' You are keen to join.","That sounds like fun. Can I come?",["Sorry, I won't be able to come. Can I come?","Perhaps some other time. Can I come?"],"Hevesini 'That sounds like fun' ile gösterirsin; diğerleri reddeder ve 'Can I come?' ile çelişir."),
 M("Kulağa harika geliyor.","That sounds like fun.",["Perhaps some other time.","Sorry, I won't be able to come."],"Olumlu tepki; diğerleri erteleme ve reddetme."),
 U("That sounds like fun.","A: We're going to the zoo on Saturday. B: That sounds like fun!",["A: My grandfather is in hospital. B: That sounds like fun!","A: I lost my keys again. B: That sounds like fun!"],"Eğlenceli bir plana verilen cevaptır; kötü haberlere verilmez.")],
"Perhaps some other time.":[
 S("A friend asks you to play football now. You are tired, but you may like to play another day.","Thanks, but perhaps some other time. I'm tired.",["Thanks, I'd love to. I'm tired.","Thanks, that sounds like fun. I'm tired."],"Nazikçe ertelemek için 'Perhaps some other time'; diğerleri kabul eder ve yorgunlukla çelişir."),
 M("Belki başka zaman.","Perhaps some other time.",["I'd love to, thanks.","That sounds like fun."],"Erteleyip reddeder; diğerleri kabul eder."),
 U("Perhaps some other time.","Thanks for the invitation, but perhaps some other time.",["Thanks for the invitation. Perhaps some other time, see you in five minutes!","Thanks for the invitation. Perhaps some other time, so I'll come now."],"Erteleme; hemen gelmekle çelişir.")],
"What time shall we meet?":[
 S("You and a friend have agreed to go to the museum tomorrow, but you haven't discussed the time.","OK, the museum it is. What time shall we meet?",["OK, the museum it is. Sorry, I won't be able to come.","OK, the museum it is. Perhaps some other time."],"Saat sormak için 'What time shall we meet?'; diğerleri anlaşmayla çelişir."),
 M("Saat kaçta buluşalım?","What time shall we meet?",["Shall we meet outside ...?","See you there."],"Saati sorar; diğerleri yer önerisi ve vedadır."),
 U("What time shall we meet?","What time shall we meet tomorrow? I finish work at five.",["What time shall we meet? Outside the cinema, please.","What time shall we meet? I'd love to, thanks."],"Saat sorusudur; cevabı yer ya da kabul değildir.")],
"Let's make it ...":[
 S("Your friend suggests meeting at five, but that is too early for you. You want to suggest six.","Five is too early for me. Let's make it six.",["Five is too early for me. What time shall we meet?","Five is too early for me. See you there."],"Başka bir saat önermek için 'Let's make it'; diğerleri öneri içermez."),
 M("... olsun / ... yapalım","Let's make it ...",["What time shall we meet?","Shall we meet outside ...?"],"Saat/gün önerir; diğerleri saat sorma ve yer önerisi."),
 U("Let's make it ...","Let's make it Friday instead. Thursday is too busy.",["Let's make it Friday instead, so I'll see you on Thursday.","Let's make it Friday instead, but I can't come on Friday."],"Yeni bir zaman önerisi mantıklı bir gerekçeyle olur.")],
"Shall we meet outside ...?":[
 S("You and a friend decided to go to the theatre. You want to suggest the meeting place: in front of the theatre.","Shall we meet outside the theatre?",["What time shall we meet?","Are you doing anything on Saturday?"],"Yer önermek için 'Shall we meet outside'; diğerleri saat ve plan sorar."),
 M("... önünde buluşalım mı?","Shall we meet outside ...?",["What time shall we meet?","Are you doing anything on ...?"],"Buluşma yeri önerir; diğerleri saat ve plan sorar."),
 U("Shall we meet outside ...?","Shall we meet outside the station at six?",["Shall we meet outside the station? Yes, I'd love to.","Shall we meet outside the station at six? We already met yesterday."],"Buluşma önerisi; cevabı içermez ve geçmişle çelişmez.")],
"See you there.":[
 S("You and a friend have agreed to go to the same party tonight. You are ending your phone call.","OK, bye! See you there.",["OK, bye! Would you like to come?","OK, bye! Perhaps some other time."],"Anlaşılmış buluşmada vedalaşmak için 'See you there'; diğerleri anlaşmayla çelişir."),
 M("Orada görüşürüz.","See you there.",["Perhaps some other time.","Sorry, I won't be able to come."],"Buluşmayı onaylar; diğerleri erteleme ve reddetme."),
 U("See you there.","A: The party starts at eight. B: Great, see you there!",["A: The party starts at eight. B: Sorry, I can't come. See you there!","A: I'm sorry I missed your party. B: See you there!"],"Gideceğin bir etkinlik için kullanılır; gelmeyecekse ya da geçmişteyse yanlıştır.")],
})
