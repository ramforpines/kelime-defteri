# Elle yazılmış kalıp soruları. f1: durum->kalıp, f2: Türkçe->kalıp, f4: doğru kullanım.
def S(q,c,w,e):return {'q':q+' What could you say?','c':c,'w':w,'e':e}
def M(tr,c,w,e):return {'q':'Which phrase means “%s”?'%tr,'c':c,'w':w,'e':e}
def U(k,c,w,e):return {'q':'Which sentence uses “%s” correctly?'%k.replace(' ...','').replace('...','').strip(),'c':c,'w':w,'e':e}
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
QX={}
QX.update({
"Would you like to come to ...?":[
 S("You are having a barbecue next Sunday. You want to invite a classmate.","Would you like to come to my barbecue on Sunday?",["Thank you, I'd love to come to your barbecue.","Sorry, I won't be able to come to the barbecue on Sunday."],"Davet için 'Would you like to come to'; diğerleri davete verilen cevaplardır."),
 M("... gelmek ister misin?","Would you like to come to ...?",["Sorry, I won't be able to come.","Shall we meet outside ...?"],"Davet eder; diğerleri reddetme ve buluşma yeri önerisi."),
 Q(N('“Would you like to come to a concert with us on Sunday?”'),
   'We are inviting you to join us there.',
   ['We want to know if you enjoy concerts.', 'You have to be at the concert with us.', 'We wonder if you went to the concert.'],
   "'Would you like to come to ...?' bir davettir; genel zevk sorusu ya da zorunluluk değildir.")],
"I'd like to invite you to ...":[
 S("You want to invite your teacher to your graduation ceremony, and you want to sound polite.","I'd like to invite you to my graduation ceremony.",["Sorry, I won't be able to come to your graduation ceremony.","What time shall we meet at my graduation ceremony?"],"Resmî davet: 'I'd like to invite you to'; diğerleri reddetme ve saat sorma."),
 M("Seni ... davet etmek istiyorum","I'd like to invite you to ...",["Sorry, I won't be able to come.","Perhaps some other time."],"Davet eder; diğerleri reddetme ve erteleme."),
 Q(N("“I'd like to invite you to our end-of-year party.”"),
   'We would be happy if you came to it.',
   ['I would like to be invited to your party.', 'I might ask you to it at a later time.', 'You are expected to organise the party.'],
   "'I'd like to invite you' şu anda yapılan resmî bir davettir; ileride davet edebilirim demek değildir.")],
"Are you doing anything on ...?":[
 S("You want to see a film with a friend, but you don't know yet if she is free on Saturday evening.","Are you doing anything on Saturday evening?",["What time shall we meet on Saturday evening?","Let's make it Saturday evening."],"Müsait olup olmadığını 'Are you doing anything on' ile sorarsın; diğerleri saat belirler."),
 M("... günü bir şey yapıyor musun?","Are you doing anything on ...?",["Shall we meet outside ...?","Sorry, I won't be able to come."],"Plan sorar; diğerleri tepki ve saat belirleme."),
 Q(N('“Are you doing anything on Saturday?”'),
   'I may want to suggest a plan for that day.',
   ['I want to know what your job is on that day.', 'I am checking that you are not doing wrong.', 'I would like you to do some work for me then.'],
   'Bu soru genellikle davetten önceki yoklamadır; iş ya da meslek sorusu değildir.')],
"Why don't you join us?":[
 S("You are having lunch with friends. A colleague is walking past alone with a tray, and you want to invite him to your table.","Why don't you join us? There's a free seat.",["I'd love to join you, thanks. There's a free seat.","Sorry, I won't be able to join you. There's a free seat."],"Davet için 'Why don't you join us?'; diğerleri davete cevap verir."),
 M("Neden bize katılmıyorsun?","Why don't you join us?",["That sounds like fun.","Perhaps some other time."],"Davettir; diğerleri tepki ve erteleme."),
 Q(N("“We're having a picnic. Why don't you join us?”"),
   'We would like you to come with us.',
   ['Tell us the reason you are not coming.', "Why don't you want to be in our club?", 'We think it is better if you stay away.'],
   "'Why don't you ...?' sıcak bir davettir; hesap sorma değildir.")],
"I'd love to, thanks.":[
 S("Your friend asks, 'Would you like to come for dinner on Saturday?' You want to accept.","I'd love to, thanks. Can I bring dessert?",["Sorry, I won't be able to come. Can I bring dessert?","Perhaps some other time. Can I bring dessert?"],"Daveti kabul etmek için 'I'd love to, thanks'; diğerleri reddeder ve 'Can I bring dessert?' ile çelişir."),
 M("Çok isterim, teşekkürler.","I'd love to, thanks.",["Perhaps some other time.","Sorry, I won't be able to come."],"Kabul eder; diğerleri reddetme ve erteleme."),
 Q(N("A: There's a spare seat in our car. B: I'd love to, thanks."),
   'Yes, I am happy to accept your offer.',
   ['I would like to, but I am not able to.', 'I would have loved it if you had asked.', 'Thank you, but I love my own car more.'],
   "'I'd love to, thanks' teklifi kabul eder; 'but' gelmedikçe ret değildir.")],
"Sorry, I won't be able to come.":[
 S("A friend invites you to a party on Saturday. You have to work that day.","Sorry, I won't be able to come. I'm working on Saturday.",["I'd love to, thanks. I'm working on Saturday.","That sounds like fun. I'm working on Saturday."],"Reddetmek için 'Sorry, I won't be able to come'; diğerleri kabul eder ve gerekçeyle çelişir."),
 M("Maalesef gelemeyeceğim.","Sorry, I won't be able to come.",["That sounds like fun.","Perhaps some other time."],"Reddeder; diğerleri kabul eder ya da erteler."),
 Q(N("“Sorry, I won't be able to come on Friday.”"),
   "I can't be there on that day.",
   ["I don't want to be there that day.", 'I might not get there until very late.', 'I was not able to be there last Friday.'],
   "'won't be able to' gelemeyeceğini kesin ve nazikçe söyler; isteksizlik ya da gecikme değildir.")],
"That sounds like fun.":[
 S("A friend says, 'We're going to the lake tomorrow for a swim.' You are keen to join.","That sounds like fun. Can I come?",["Sorry, I won't be able to come. Can I come?","Perhaps some other time. Can I come?"],"Hevesini 'That sounds like fun' ile gösterirsin; diğerleri reddeder ve 'Can I come?' ile çelişir."),
 M("Kulağa harika geliyor.","That sounds like fun.",["Perhaps some other time.","Sorry, I won't be able to come."],"Olumlu tepki; diğerleri erteleme ve reddetme."),
 Q(N("A: We're going to try ice skating. B: That sounds like fun."),
   'I think it would be enjoyable.',
   ['I can hear people laughing there.', 'I think it is a silly thing to do.', 'I have had a great time doing it.'],
   "'That sounds like' 'kulağa ... geliyor' demektir; gerçek bir ses ya da geçmiş deneyim değildir.")],
"Perhaps some other time.":[
 S("A friend asks you to play football now. You are tired, but you may like to play another day.","Thanks, but perhaps some other time. I'm tired.",["Thanks, I'd love to. I'm tired.","Thanks, that sounds like fun. I'm tired."],"Nazikçe ertelemek için 'Perhaps some other time'; diğerleri kabul eder ve yorgunlukla çelişir."),
 M("Belki başka zaman.","Perhaps some other time.",["I'd love to, thanks.","That sounds like fun."],"Erteleyip reddeder; diğerleri kabul eder."),
 Q(N("A: Coffee after work? B: I can't today. Perhaps some other time."),
   'Not now, but I may be happy to later.',
   ["Yes, let's fix another day right now.", 'I never want to have coffee with you.', 'I sometimes have coffee at another time.'],
   "'Perhaps some other time' nazik bir rettir; kesin yeni plan ya da 'asla' anlamı taşımaz.")],
"What time shall we meet?":[
 S("You and a friend have agreed to go to the museum tomorrow, but you haven't discussed the time.","OK, the museum it is. What time shall we meet?",["OK, the museum it is. Sorry, I won't be able to come.","OK, the museum it is. Perhaps some other time."],"Saat sormak için 'What time shall we meet?'; diğerleri anlaşmayla çelişir."),
 M("Saat kaçta buluşalım?","What time shall we meet?",["Shall we meet outside ...?","See you there."],"Saati sorar; diğerleri yer önerisi ve vedadır."),
 Q(N("“So we're going for lunch. What time shall we meet?”"),
   'When would you like us to get together?',
   ['How long will our lunch together go on?', 'What time did we meet the last time?', 'What time is it for you at the moment?'],
   "'What time shall we meet?' buluşma saatini kararlaştırmak için sorulur.")],
"Let's make it ...":[
 S("Your friend suggests meeting at five, but that is too early for you. You want to suggest six.","Five is too early for me. Let's make it six.",["Five is too early for me. What time shall we meet?","Five is too early for me. See you there."],"Başka bir saat önermek için 'Let's make it'; diğerleri öneri içermez."),
 M("... olsun / ... yapalım","Let's make it ...",["What time shall we meet?","Shall we meet outside ...?"],"Saat/gün önerir; diğerleri saat sorma ve yer önerisi."),
 Q(N("A: Is seven all right? B: I finish late. Let's make it eight."),
   'I suggest that we change the time to eight.',
   ["Let's cook something at eight o'clock.", 'We should try to arrive before it is eight.', "Let's invite eight people to come with us."],
   "'Let's make it ...' saat ya da gün önerir: 'sekiz olsun'. 'make' bir şey yapmak/pişirmek değildir.")],
"Shall we meet outside ...?":[
 S("You and a friend decided to go to the theatre. You want to suggest the meeting place: in front of the theatre.","Shall we meet outside the theatre?",["What time shall we meet?","Are you doing anything on Saturday?"],"Yer önermek için 'Shall we meet outside'; diğerleri saat ve plan sorar."),
 M("... önünde buluşalım mı?","Shall we meet outside ...?",["What time shall we meet?","Are you doing anything on ...?"],"Buluşma yeri önerir; diğerleri saat ve plan sorar."),
 Q(N('“The café is always full. Shall we meet outside the library?”'),
   'How about seeing each other in front of it?',
   ['Will we see each other by chance over there?', 'Would you like to study inside it with me?', 'Must we wait for each other out of doors?'],
   "'Shall we ...?' buluşma yeri önerir; zorunluluk ya da tahmin değildir.")],
"See you there.":[
 S("You and a friend have agreed to go to the same party tonight. You are ending your phone call.","OK, bye! See you there.",["OK, bye! Would you like to come?","OK, bye! Perhaps some other time."],"Anlaşılmış buluşmada vedalaşmak için 'See you there'; diğerleri anlaşmayla çelişir."),
 M("Orada görüşürüz.","See you there.",["Perhaps some other time.","Sorry, I won't be able to come."],"Buluşmayı onaylar; diğerleri erteleme ve reddetme."),
 Q(N('A: The film starts at six. B: Great, see you there.'),
   'I will meet you at that place.',
   ['I can see you over there now.', 'I will visit you after the film.', 'I want to check if you are there.'],
   "'See you there' 'orada görüşürüz' demektir; şu an görmek anlamında değildir.")],
})
