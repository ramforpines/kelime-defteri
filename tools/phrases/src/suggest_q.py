# Elle yazılmış sorular: Öneri yapma
def N(ctx):return ctx+' What does the speaker mean?'
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
QX={}
# ---- Öneri yapmak ----
QX["Let's ..."]=[
 Q("You and your friend have just finished your exams. You want to suggest doing something fun together. What could you say?","Let's celebrate with a pizza tonight.",["I'd rather not celebrate tonight.","Congratulations on passing the exam."],"Birlikte bir şey yapmayı önermek için 'Let's ...' kullanılır. Diğerleri reddetme ve tebrik."),
 Q("Which phrase means “Hadi ... yapalım”?","Let's ...",["I'd rather not.","That sounds great."],"'Let's ...' kısa ve samimi bir öneridir; diğerleri reddetme ve kabul etme."),
 Q(N("I'm hungry. Let's order a pizza."),
   'I propose we do that together.',
   ['Please allow us to do that.', 'We have already done that.'],
   "'Let's' 'hadi' diye öneridir; izin isteme ('let us') değil.")]
QX["Shall we ...?"]=[
 Q("You and a colleague are both hungry at noon. You want to offer to eat together. What could you say?","Shall we get some lunch downstairs?",["I'd love to, but I'm not hungry.","Thanks, but I've already eaten."],"Birlikte yapmayı kibarca sormak için 'Shall we ...?'. Diğerleri bir öneriye verilen cevap."),
 Q("Which phrase means “... yapalım mı?” (birlikte yapmayı sorarken)?","Shall we ...?",["I'd rather not.","Thank you, but I'll pass."],"'Shall we ...?' birlikte yapmayı soran bir öneridir; diğerleri reddeder."),
 Q(N('Shall we take the train?'),
   'How would you feel if we did that?',
   ['Are we going to be late for it?', 'Do we have to do that by law?'],
   "'Shall we' öneri sunar; zorunluluk sorusu değil.")]
QX["How about ...?"]=[
 Q("Your friend says there is nothing to do on Saturday. You have an idea: a boat trip. What could you say?","How about taking a boat trip on the lake?",["I'm afraid I can't take a boat trip.","Thanks, but I'd rather stay at home."],"Fikir sunmak için 'How about ...?'. Diğerleri bir öneriyi reddetme."),
 Q("Which phrase means “... nasıl olur?”?","How about ...?",["I'm up for it.","If I were you, I'd ..."],"'How about ...?' bir şey önerir; 'I'm up for it' kabul, 'If I were you' tavsiyedir."),
 Q(N('How about a walk after dinner?'),
   "I'm suggesting one.",
   ["I'm asking how it was.", "I'm asking how long it is."],
   "'How about' öneridir; bilgi sorusu değil.")]
QX["What about ...?"]=[
 Q("You always eat at home and you're tired of it. You want to suggest a new restaurant nearby. What could you say?","What about trying the new place on Elm Street?",["I'm not keen on trying anything new.","Thanks, but I'd rather stay at home."],"Yeni bir seçenek önermek için 'What about ...?'. Diğerleri önerinin reddi."),
 Q("Which phrase means “... ne dersin? (başka bir seçenek öneriyorum)”?","What about ...?",["I'd rather not.","Sure, why not?"],"'What about ...?' öneri yapar; 'Sure, why not?' kabul eder, 'I'd rather not.' reddeder."),
 Q(N('The cinema is full. What about the theatre?'),
   'We could go there instead; what do you think?',
   ['What happened there the last time we went?', 'What is being said about it in the news?'],
   "'What about' alternatif önerir.")]
QX["Why don't we ...?"]=[
 Q("Your team needs one more player for a game and Tom is standing nearby. What could you say to your teammates?","Why don't we ask Tom to join us?",["I'm not keen on asking Tom.","Thanks, but Tom can't join us."],"Birlikte yapılacak bir şeyi önermek için 'Why don't we ...?'. Diğerleri öneri değil."),
 Q("Which phrase means “Neden ... yapmıyoruz? / ... yapsak?” (kendimizi de katarak)?","Why don't we ...?",["Thank you for having me.","I'm afraid I can't."],"'Why don't we ...?' ortak bir öneri yapar; diğerleri teşekkür ve reddetmedir."),
 Q(N("Why don't we invite Sara too?"),
   'I suggest asking her to come.',
   ["I'd like to know why we never do.", "I think we shouldn't ask her."],
   'Olumsuz soru biçimi öneridir; gerçek sebep sormaz.')]
QX["Why not ...?"]=[
 Q("Parking in the city centre costs a fortune. You want to point out the obvious alternative: the train. What could you say?","Why not take the train instead?",["I'm afraid I can't take the train.","I'd rather drive, thanks."],"'Why not ...?' bariz bir alternatifi kısaca önerir. Diğerleri reddeder."),
 Q("Which phrase means “Neden ... olmasın? (apaçık bir çözümü önerirken)”?","Why not ...?",["I'm not keen on ...","I'd rather not."],"'Why not ...?' bir çözüm önerir; diğerleri isteksizlik bildirir."),
 Q(N('Why not try the new café?'),
   "It's a good idea to go there.",
   ['Give me a reason to stay away.', "I don't understand why it's closed."],
   "'Why not' öneri yapar; sebep istemez.")]
QX["We could ..."]=[
 Q("The restaurant you wanted is full. You offer another possibility: the café next door. What could you say?","We could try the café next door.",["We shouldn't have come here at all.","Thank you for the lovely meal."],"'We could ...' bir olasılık sunar. Diğerleri serzeniş ve teşekkür."),
 Q("Which phrase means “... yapabiliriz” (bir olasılık sunarken)?","We could ...",["I'm afraid I can't.","Good idea!"],"'We could ...' olasılık sunar; 'I'm afraid I can't' reddeder, 'Good idea!' kabul eder."),
 Q(N('We could visit the museum if it rains.'),
   "That's one possible option.",
   ['We were able to do it before.', "That's what we must do."],
   "Buradaki 'could' öneridir; geçmiş yetenek değil.")]
QX["I think we should ..."]=[
 Q("It's getting late and the forest path is dark. You feel strongly that it's time to turn back. What could you say?","I think we should leave before it gets darker.",["I think you should have stayed at home.","I think we were here yesterday."],"'I think we should ...' ortak ve güçlü bir öneridir; diğerleri geçmişe dair serzeniş ve gözlem."),
 Q("Which phrase means “Bence ... yapmalıyız”?","I think we should ...",["That's not really my thing.","Fine by me."],"'I think we should ...' görüş bildirerek öneri yapar; diğerleri ret ve kabul."),
 Q(N('I think we should leave before the traffic starts.'),
   'My advice is to set off early.',
   ['We are forced to set off early.', 'I believe we have already left.'],
   "'I think we should' yumuşak öneridir.")]
QX["Perhaps we could ..."]=[
 Q("You can't meet at six because of work. You politely offer another time. What could you say?","Perhaps we could meet an hour later.",["Perhaps we could have met at six.","I'm afraid I can't meet you at all."],"'Perhaps we could ...' çekingen, kibar bir alternatif sunar. Diğerleri geçmişe dair ya da kesin ret."),
 Q("Which phrase means “Belki ... yapabiliriz (çekinerek öneriyorum)”?","Perhaps we could ...",["I'm afraid I can't.","That works for me."],"'Perhaps we could ...' çekingen bir öneridir; diğerleri reddetme ve kabul etmedir."),
 Q(N('Perhaps we could meet halfway.'),
   "It's a gentle idea for you to consider.",
   ["It's a firm plan that I have decided on.", "It's something we were able to do once."],
   "'Perhaps we could' çok yumuşak bir öneridir.")]
QX["What if we ...?"]=[
 Q("Nobody understands the homework and you're all stuck. You throw out an idea: going to the teacher. What could you say?","What if we ask the teacher for help?",["What if the homework is too easy?","What if I forgot my book at home?"],"'What if we ...?' bir fikri denemeyi önerir. Diğerleri bir olasılık/endişe dile getirir."),
 Q("Which phrase means “Peki ... yapsak (olur mu)?”?","What if we ...?",["Thanks, but I'd rather ...","I'm not convinced that would work."],"'What if we ...?' deneme önerir; diğerleri reddetme ve şüphe bildirir."),
 Q(N('What if we painted it green?'),
   'How about that idea?',
   ['What happened when we did?', 'Who would be to blame then?'],
   "'What if we' öneridir; geçmiş biçim geçmişi anlatmaz.")]
QX["I suggest (that) we ..."]=[
 Q("You're chairing a meeting and a colleague asks what time to start. You give a polite but firm proposal. What could you say?","I suggest that we start at nine sharp.",["I'd love to start at nine, thanks.","I'm afraid we can't start at nine."],"'I suggest (that) we ...' toplantıda net bir öneri sunar; diğerleri kabul ve ret."),
 Q("Which phrase means “Öneririm ki ... (biz)”?","I suggest (that) we ...",["It's nothing serious.","Make yourself at home."],"'I suggest (that) we ...' resmî bir öneridir; diğerleri başka bağlamlara aittir."),
 Q(N('I suggest that we take a short break.'),
   'I propose that we rest for a while.',
   ['I suspect that we are already resting.', 'I order everyone to stop working today.'],
   "'I suggest' öneridir; emir ya da ima değil.")]
QX["I'd suggest ..."]=[
 Q("A friend asks whether it's better to wait for the sale before buying plane tickets. You think they should book early. What could you say?","I'd suggest booking the tickets early.",["I'd love to book the tickets early.","I booked the tickets early, thanks."],"'I'd suggest ...' + -ing, karşıdakine nazik tavsiye verir; diğerleri davet kabulü ve bilgi verme."),
 Q("Which phrase means “... önerirdim (nazikçe tavsiye ederim)”?","I'd suggest ...",["That's not really my thing.","I like the sound of that."],"'I'd suggest ...' nazik bir tavsiyedir; diğerleri tepki bildirir."),
 Q(N("I'd suggest booking early."),
   'My advice is to do that.',
   ["I've already done that.", "You're obliged to do that."],
   "'I'd suggest' nazik tavsiyedir.")]
QX["Have you thought about ...?"]=[
 Q("A friend complains the price is too high. You remind them of one option: asking for a discount. What could you say?","Have you thought about asking for a discount?",["I've thought about it for a long time.","I'm not convinced a discount helps."],"'Have you thought about ...?' karşıdakine bir seçenek hatırlatır; diğerleri kendi görüşünü bildirir."),
 Q("Which phrase means “... düşündün mü? (bir seçeneği hatırlatarak)”?","Have you thought about ...?",["That would be perfect.","Thank you, but I'll pass."],"'Have you thought about ...?' bir seçeneği hatırlatır; diğerleri kabul ve erteleme."),
 Q(N('Have you thought about taking an online course?'),
   "Here's an idea you might consider.",
   ['Did you remember to finish it?', 'What was your opinion of the last one?'],
   'Soru biçiminde öneridir; hafıza sorusu değil.')]
QX["If I were you, I'd ..."]=[
 Q("A friend doesn't know how to tell their boss bad news. You give your personal advice: be honest. What could you say?","If I were you, I'd tell him the truth.",["If I were you, I'd rather not tell him.","If you were me, I'd tell him later."],"'If I were you, I'd ...' kişisel tavsiye verir; diğerleri ret ve karışık yapı."),
 Q("Which phrase means “Senin yerinde olsam ... yapardım”?","If I were you, I'd ...",["That's not really my thing.","I like the sound of that."],"'If I were you, I'd ...' tavsiye verir; diğerleri istekli kabul ifadeleri."),
 Q(N("If I were you, I'd take the job."),
   'My advice is to accept it.',
   ["I'm going to accept it instead.", 'I wish I had your job.'],
   'Kalıp tavsiye verir; yer değiştirme isteği değil.')]
QX["It might be a good idea to ..."]=[
 Q("A colleague asks whether to book the flights now. You think it's wise to look at the timetable first, but you don't want to sound pushy. What could you say?","It might be a good idea to check the schedule first.",["Thanks, I'd like to book them now.","I'm afraid I can't check the schedule."],"'It might be a good idea to ...' yumuşak bir öneridir; diğerleri kabul ve ret."),
 Q("Which phrase means “... iyi bir fikir olabilir (yumuşak öneri)”?","It might be a good idea to ...",["That's not really my thing.","I'm afraid that's not possible."],"Yumuşak öneri 'It might be a good idea to ...'; diğerleri reddetme."),
 Q(N('It might be a good idea to save a copy.'),
   'You probably ought to do that.',
   ['You may have had a clever thought.', 'You must not do that yet.'],
   "'It might be a good idea' yumuşak tavsiyedir.")]
QX["May I suggest ...?"]=[
 Q("In a formal meeting the first plan has failed. You politely put forward another idea to senior managers. What could you say?","May I suggest a different approach?",["Let's try something else, mate.","How about that new idea, buddy?"],"'May I suggest ...?' resmî ve çok kibardır; diğerleri aşırı samimi."),
 Q("Which phrase means “... önerebilir miyim? (resmî)”?","May I suggest ...?",["Fine by me.","Do you see what I mean?"],"'May I suggest ...?' resmî bir öneri izni ister; diğerleri farklı işlevde."),
 Q(N('May I suggest the fish, madam?'),
   'Would you like my recommendation?',
   ["Is it possible that I'm hinting?", 'Do I need to eat it first?'],
   "'May I' kibarca öneri sunma izni ister.")]
QX["I'd recommend ..."]=[
 Q("A customer asks a travel agent which of two flights is better. The agent prefers the morning one. What could the agent say?","I'd recommend taking the morning flight.",["I'd love to take the morning flight.","I'm afraid the morning flight is full."],"'I'd recommend ...' resmî tavsiye verir; diğerleri istek ve bilgi verme."),
 Q("Which phrase means “... tavsiye ederim (resmî)”?","I'd recommend ...",["Sure, why not?","I don't feel like it."],"'I'd recommend ...' bir şeyi tavsiye eder; diğerleri samimi kabul ve isteksizlik."),
 Q(N("I'd recommend the night bus."),
   "In my view, it's a good choice.",
   ["I'd like to be praised for it.", 'I once had to use it.'],
   "'recommend' tavsiye etmektir.")]
QX["One option would be to ..."]=[
 Q("You can't afford it now. You start listing possibilities with the first one: waiting until next month. What could you say?","One option would be to wait until next month.",["The only option is that I can't pay.","I'd rather not wait until next month."],"'One option would be to ...' seçenekleri sıralamaya başlar; diğerleri tek seçenek ve ret."),
 Q("Which phrase means “Bir seçenek ... olabilir”?","One option would be to ...",["I'd rather not.","Thanks, but I'll pass."],"'One option would be to ...' bir seçenek sunar; diğerleri reddeder."),
 Q(N('One option would be to rent a car.'),
   "That's one of several choices.",
   ["That's the only thing we can do.", "That's the first thing we did."],
   "'One option' başka seçenekler de olduğunu ima eder.")]
QX["What would you say to ...?"]=[
 Q("You have been working for hours with a colleague. You want to propose a short break in a friendly way. What could you say?","What would you say to a short break?",["What did you say to the manager?","What would you say if I left?"],"'What would you say to ...?' bir öneriye ne dediğini sorar. Diğerleri farklı anlam taşır."),
 Q("Which phrase means “... hakkında ne dersin? (bir öneri sunarak)”?","What would you say to ...?",["Better safe than sorry.","Is that clear?"],"'What would you say to ...?' öneri sunar; diğerleri atasözü ve anlama kontrolü."),
 Q(N('What would you say to a weekend in Izmir?'),
   'Would you like that idea?',
   ['Which words would you use there?', 'What did people tell you about it?'],
   "'What would you say to' teklif sunar; kelime sormaz.")]
QX["I'd like to propose ..."]=[
 Q("At a company meeting you formally put forward a new timetable. What could you say?","I'd like to propose a new schedule.",["Let's have a new schedule, guys.","How about a new schedule, mate?"],"'I'd like to propose ...' resmî toplantı dilidir; diğerleri çok samimi."),
 Q("Which phrase means “... önermek isterim (resmî)”?","I'd like to propose ...",["Fine by me.","That's not really my thing."],"'I'd like to propose ...' resmî öneri sunar; diğerleri samimi kabul ve ret."),
 Q(N("I'd like to propose a new timetable."),
   'I want to put this idea forward.',
   ['I want to ask it to marry me.', 'I want to refuse that plan.'],
   "'propose' burada önermektir; evlenme teklifi değil.")]
QX["Wouldn't it be better to ...?"]=[
 Q("A colleague says they'll call a client now. You think asking first would be wiser and you want to suggest it as a question. What could you say?","Wouldn't it be better to ask first?",["Wouldn't you like a coffee first?","Wouldn't it be a pity to ask?"],"'Wouldn't it be better to ...?' daha iyi bir yolu soru biçiminde önerir; diğerleri başka şeyler soruyor."),
 Q("Which phrase means “... daha iyi olmaz mı?”?","Wouldn't it be better to ...?",["Thank you, but I'll pass.","That's a great idea."],"Daha iyi bir seçeneği sorarak önerir; diğerleri ret ve övgüdür."),
 Q(N("Wouldn't it be better to phone first?"),
   'I think calling first is wiser.',
   ['I think phoning is a worse choice.', "I'm asking if you phoned earlier."],
   'Olumsuz soru, kibar bir öneridir.')]
# ---- Öneriyi kabul etmek ----
QX["Good idea!"]=[
 Q("A friend says, “Let's walk to the park.” It's a lovely day and you like the plan. What could you say?","Good idea! It's a lovely day.",["I'd rather not. It's too hot.","I'm afraid I can't. I'm busy."],"'Good idea!' öneriyi basitçe kabul eder; diğerleri reddeder."),
 Q("Which phrase means “İyi fikir!”?","Good idea!",["Maybe another time.","Thank you, but I'll pass."],"'Good idea!' kabul eder; diğerleri reddetme ya da erteleme."),
 Q(N("A: Let's get takeaway. B: Good idea!"),
   'I like your suggestion.',
   ["You're usually clever.", 'I had thought of it first.'],
   'Kalıp öneriyi onaylar.')]
QX["That sounds great."]=[
 Q("A colleague asks, “How about a picnic on Sunday?” You like the idea. What could you say?","That sounds great. I'll bring sandwiches.",["I'm not really keen on that. I'll skip it.","That's not really my thing. I'll skip it."],"'That sounds great.' öneriyi sevinçle kabul eder; diğerleri hevessizlik bildirir."),
 Q("Which phrase means “Kulağa harika geliyor.”?","That sounds great.",["You've convinced me.","I'd rather not."],"'That sounds great.' kulağa hoş gelen bir plana tepkidir; 'You've convinced me' ikna olmayı, 'I'd rather not' reddi anlatır."),
 Q(N('A: We could camp by the lake. B: That sounds great.'),
   'I like the idea very much.',
   ['The noise there is very loud.', 'I heard that it was good.'],
   "'sounds' burada 'kulağa geliyor' demektir; ses ya da duyum değil.")]
QX["Sure, why not?"]=[
 Q("A friend asks if you want to try the new pizza place. You have no strong feelings, but you're hungry, so you agree easily. What could you say?","Sure, why not? I'm really hungry.",["No, thanks. I'm really full.","I'd rather not. I'm really tired."],"'Sure, why not?' rahat, kolay bir kabuldür; diğerleri reddeder."),
 Q("Which phrase means “Tabii, neden olmasın?”?","Sure, why not?",["I'm afraid I can't.","I'm not convinced that would work."],"'Sure, why not?' gönülsüzce değil, rahatça kabul eder; diğerleri ret ve şüphe."),
 Q(N('A: Want to join us? B: Sure, why not?'),
   "Yes, I'm happy to.",
   ['I need a reason first.', "No, I'd better not."],
   "'why not' burada kabuldür; sebep sormaz.")]
QX["Sounds good to me."]=[
 Q("A friend proposes meeting at seven near the station. The time and place suit you. What could you say?","Sounds good to me. See you there.",["I'd rather not. See you later.","I'm not keen on seven. Sorry."],"'Sounds good to me.' önerilen planı onaylar; diğerleri reddeder."),
 Q("Which phrase means “Bence güzel / hoşuma gitti”?","Sounds good to me.",["I don't feel like it.","Thank you, but I'll pass."],"'Sounds good to me.' öneriyi onaylar; diğerleri isteksizlik bildirir."),
 Q(N('A: Shall we eat at six? B: Sounds good to me.'),
   "That's fine with me.",
   ['I can hear you well.', "I'm good at making sounds."],
   'Onay ifadesidir; ses kalitesi değil.')]
QX["I'd love to."]=[
 Q("A neighbour invites you to dinner at their house and you'd really like to go. What could you say?","I'd love to. What time shall I come?",["I'd rather not. What time is it?","I'm afraid I can't. What a pity."],"'I'd love to.' davete istekle evet der; diğerleri davete ret."),
 Q("Which phrase means “Çok isterim.”?","I'd love to.",["I'm afraid I can't.","Fine by me."],"'I'd love to.' davete içten evet der; 'I'm afraid I can't' ret, 'Fine by me' ise 'sorun yok'."),
 Q(N("A: Come skating with us! B: I'd love to."),
   "Yes, I'd really like that.",
   ['I used to love doing that.', 'I would, if I liked it.'],
   "'I'd love to' sıcak kabuldür.")]
QX["That's a great idea."]=[
 Q("A colleague says, “Why don't we share a taxi?” You realise you'd save money. What could you say?","That's a great idea. We'll save money.",["I don't feel like it. We'll waste money.","I'm not convinced. It would cost more."],"'That's a great idea.' fikri över ve kabul eder; diğerleri reddeder."),
 Q("Which phrase means “Bu harika bir fikir.”?","That's a great idea.",["That's not really my thing.","I'd rather not."],"'That's a great idea.' bir fikri över; diğerleri ret."),
 Q(N("A: Let's sell our old books online. B: That's a great idea."),
   "I think it's an excellent plan.",
   ["I think it's a very big plan.", 'I think it needs more work.'],
   "'great' burada harika demektir; büyüklük değil.")]
QX["I'm up for it."]=[
 Q("Your mate asks, “Fancy a game of football?” You're keen and want to play right now. What could you say?","I'm up for it. Let me get my shoes.",["I'd rather not. I've got a headache.","Maybe another time. I'm busy today."],"'I'm up for it.' samimi ve istekli bir kabuldür; diğerleri ret ve erteleme."),
 Q("Which phrase means “Varım.”?","I'm up for it.",["I'm not really keen on that.","That would be perfect."],"'I'm up for it.' 'Varım' demektir; diğerleri hevessizlik ve memnuniyet bildirir."),
 Q(N("A: We're going dancing. Coming? B: I'm up for it."),
   "I'd like to join in.",
   ["I've just got out of bed.", "It's my turn to decide."],
   "'up for it' varım demektir.")]
QX["Fine by me."]=[
 Q("A colleague asks if one o'clock is okay for lunch. You're free all day and have no preference. What could you say?","Fine by me. I'm free all day.",["I'm afraid I can't. I'm busy all day.","That's not really my thing."],"'Fine by me.' tercihim yok, sorun değil anlamında kabuldür; diğerleri ret."),
 Q("Which phrase means “Benim için sorun yok (fark etmez).”?","Fine by me.",["Let's do it!","I'm afraid I can't."],"'Fine by me.' tercih belirtmeden kabul eder; 'Let's do it!' coşkulu kabul, 'I'm afraid I can't' ret."),
 Q(N("A: I'll choose the film, OK? B: Fine by me."),
   "I don't object at all.",
   ["I'll have to pay a fine.", 'I made a good choice.'],
   "'Fine by me' itirazım yok demektir; para cezası değil.")]
QX["That works for me."]=[
 Q("A colleague asks, “Could we meet on Friday at ten?” That time is free in your diary. What could you say?","That works for me. I'll book a room.",["That wouldn't be practical. I'm away.","I'd rather not. I hate mornings."],"'That works for me.' önerilen zaman ya da planın uygun olduğunu söyler; diğerleri reddeder."),
 Q("Which phrase means “Bu bana uyar (zaman ve plan uygun)”?","That works for me.",["That wouldn't be practical.","I'm all for it."],"'That works for me.' plan uygun anlamında kabuldür; 'That wouldn't be practical' ret."),
 Q(N('A: Can we meet on Friday instead? B: That works for me.'),
   'That day is convenient for me.',
   ['I have a job on that day.', 'Someone does that job for me.'],
   "'works for me' bana uyar demektir; çalışmakla ilgisi yok.")]
QX["Let's do it!"]=[
 Q("A friend says, “What about driving to the coast this weekend?” You're thrilled and want to start planning at once. What could you say?","Let's do it! I'll pack the car.",["Maybe another time. I'm busy.","I'd rather not. I get carsick."],"'Let's do it!' coşkulu bir kabuldür; diğerleri erteleme ve ret."),
 Q("Which phrase means “Hadi yapalım!” (öneriyi coşkuyla kabul)?","Let's do it!",["Maybe another time.","Thanks, but I'll pass."],"'Let's do it!' öneriyi hemen kabul eder; diğerleri geri çevirir."),
 Q(N("A: We could drive along the coast. B: Let's do it!"),
   "Yes, I'm keen to go ahead.",
   ['Please let me do it alone.', 'We did it some time ago.'],
   'Coşkulu kabuldür.')]
QX["I like the sound of that."]=[
 Q("A friend says, “How about a weekend in the mountains?” You need some peace and quiet and the idea appeals to you. What could you say?","I like the sound of that. I need fresh air.",["I'm not convinced that would work.","That wouldn't be practical right now."],"'I like the sound of that.' kulağa hoş gelen bir planı memnuniyetle kabul eder; diğerleri şüphe ve ret."),
 Q("Which phrase means “Kulağa hoş geliyor.”?","I like the sound of that.",["I'm not convinced that would work.","That's not really my thing."],"'I like the sound of that.' planın çekici geldiğini söyler; diğerleri şüphe ve ret."),
 Q(N('A: Picture it: a week by the sea. B: I like the sound of that.'),
   'The idea appeals to me.',
   ['The waves make a nice noise.', 'I like how you say it.'],
   "'the sound of that' fikrin kendisidir; gerçek ses değil.")]
QX["That would be perfect."]=[
 Q("A waiter asks, “Shall I book you a table by the window?” That is exactly what you wanted. What could you say?","That would be perfect. I love a view.",["That wouldn't be practical. It's too far.","I'm not convinced that would work."],"'That would be perfect.' teklifin tam istenen şey olduğunu söyler; diğerleri teklifi reddeder."),
 Q("Which phrase means “Bu mükemmel olurdu.”?","That would be perfect.",["That wouldn't be practical.","Fine by me."],"'That would be perfect.' teklifin ideal olduğunu söyler; 'That wouldn't be practical' ret; 'Fine by me' sadece sorun yok."),
 Q(N('A: I could bring dinner round. B: That would be perfect.'),
   "That's exactly what I'd like.",
   ['That was done without a mistake.', 'That could be improved a little.'],
   'Teklifi memnuniyetle kabul eder.')]
QX["You've convinced me."]=[
 Q("You first wanted to drive, but your friend explains the train is cheaper and faster. You change your mind. What could you say?","You've convinced me. Let's book the train.",["I'm still not convinced. Let's drive.","I'd rather not. Let's wait."],"'You've convinced me.' ikna olduğunuzu söyler; diğerleri hâlâ ikna olmadığınızı gösterir."),
 Q("Which phrase means “Beni ikna ettin.”?","You've convinced me.",["I'm not convinced that would work.","Maybe another time."],"'You've convinced me.' ikna olmayı, 'I'm not convinced' tam tersini anlatır."),
 Q(N("A: So, are you coming? B: You've convinced me."),
   'I agree now, after what you said.',
   ["You've confused me with your words.", "You've forced me, though I refuse."],
   "'convinced' ikna etmektir; zorlamak değil.")]
QX["I'm all for it."]=[
 Q("A manager proposes moving the deadline to Friday. Your team needs more time, so you fully support it. What could you say?","I'm all for it. We need more time.",["I'd rather not. We have enough time.","That wouldn't be practical. It's too late."],"'I'm all for it.' önerinin tam destekçisi olduğunuzu söyler; diğerleri karşı çıkar."),
 Q("Which phrase means “Tamamen taraftarım.”?","I'm all for it.",["I'd rather not.","I'm afraid that's not possible."],"'I'm all for it.' güçlü destek ifade eder; diğerleri ret."),
 Q(N("A: Shall we get a dog? B: I'm all for it."),
   'I strongly support the idea.',
   ["I'm the only one it's for.", "I'm completely against it."],
   "'all for' tamamen taraftarım demektir.")]
# ---- Öneriyi reddetmek ----
QX["No, thanks."]=[
 Q("Your host offers you another slice of cake, but you're completely full. What could you say?","No, thanks. I'm full.",["Yes, please. It's delicious.","That's a great idea. I'll have some."],"Teklifi kısaca geri çevirmek için 'No, thanks.'; diğerleri kabul."),
 Q("Which phrase means “Hayır, teşekkürler.”?","No, thanks.",["Good idea!","Sure, why not?"],"'No, thanks.' teklifi kibarca reddeder; diğerleri kabul eder."),
 Q(N('A: Would you like more cake? B: No, thanks.'),
   "I'm politely refusing.",
   ["I'm grateful, so yes.", "I'm not sure yet."],
   'Kibar rettir.')]
QX["I'd rather not."]=[
 Q("A friend says, “Shall we go for a run in the rain?” You dislike the idea and want to stay inside. What could you say?","I'd rather not. I'll stay inside.",["Good idea! I'll get my shoes.","Let's do it! I love the rain."],"'I'd rather not.' nazik bir reddir; diğerleri kabul."),
 Q("Which phrase means “Tercih etmem. / Yapmasam iyi olur.”?","I'd rather not.",["I'd love to.","That sounds great."],"'I'd rather not.' isteksizliği bildirir; diğerleri istekli kabul."),
 Q(N("A: Fancy karaoke? B: I'd rather not."),
   "I don't really want to.",
   ["I'd like something better.", "I'm not allowed to."],
   "'I'd rather not' nazik rettir; yasak değil.")]
QX["I don't feel like it."]=[
 Q("A friend asks if you want to go to the gym. You're exhausted and not in the mood. What could you say?","I don't feel like it. I'm too tired.",["I'm up for it. I'm too tired.","Sounds good to me. I'm too tired."],"'I don't feel like it.' canının istemediğini söyler; diğerleri kabul, ama yorgunlukla çelişir."),
 Q("Which phrase means “Canım istemiyor.”?","I don't feel like it.",["Sounds good to me.","That works for me."],"'I don't feel like it.' isteksizliktir; diğerleri istekli kabuldür."),
 Q(N("A: Let's go jogging. B: I don't feel like it."),
   "I'm not in the mood.",
   ["I'm not able to touch it.", "I don't think I'm similar."],
   "'feel like' canı istemektir.")]
QX["Maybe another time."]=[
 Q("A friend asks, “Shall we watch a film tonight?” You have a headache but would be happy to do it later. What could you say?","I have a headache. Maybe another time.",["I have a headache. Good idea!","I have a headache. Let's do it!"],"'Maybe another time.' kibarca erteler; diğerleri kabul eder ve baş ağrısıyla çelişir."),
 Q("Which phrase means “Belki başka zaman.”?","Maybe another time.",["Fine by me.","That would be perfect."],"'Maybe another time.' şimdi olmaz ama belki sonra demektir; diğerleri kabul."),
 Q(N('A: Coffee today? B: Maybe another time.'),
   'Not now, but perhaps later on.',
   ['Yes, but make it a second cup.', 'No, and please stop asking me.'],
   'Kibar, açık kapı bırakan rettir.')]
QX["I'm afraid I can't."]=[
 Q("A colleague asks, “Can you come to the party on Friday?” You have to work that evening. What could you say?","I'm afraid I can't. I have to work.",["I'd love to. I have to work.","I'm up for it. I have to work."],"'I'm afraid I can't.' nazik bir ret ve mazerettir; diğerleri kabul ve mazeretle çelişir."),
 Q("Which phrase means “Korkarım yapamam.”?","I'm afraid I can't.",["I'd love to.","I'm all for it."],"'I'm afraid I can't.' müsait olmadığınızı bildirir; diğerleri istekli kabul."),
 Q(N("A: Can you come at noon? B: I'm afraid I can't."),
   "Sorry, it isn't possible for me.",
   ["I'm scared of going at that hour.", "I'm not certain whether I can."],
   "'I'm afraid' 'maalesef' demektir.")]
QX["I'm not really keen on that."]=[
 Q("A friend says, “What about camping this weekend?” You hate sleeping outside. What could you say?","I'm not really keen on that. I hate sleeping outside.",["That sounds great. I love sleeping outside.","I'm all for it. I love sleeping outside."],"'I'm not really keen on that.' hevessizlik bildirir; diğerleri kabul ve bu 'hate' ile çelişir."),
 Q("Which phrase means “Buna pek hevesli değilim.”?","I'm not really keen on that.",["That sounds great.","You've convinced me."],"'I'm not really keen on that.' hevessizliği bildirir; diğerleri kabul."),
 Q(N("A: Let's watch a horror film. B: I'm not really keen on that."),
   "I don't much like the idea.",
   ["I'm not very good at that.", 'I hate it more than anything.'],
   "'not really keen' hafif isteksizliktir; nefret değil.")]
QX["That's not really my thing."]=[
 Q("A friend says, “Let's go to a karaoke bar tonight.” You can't sing at all and it isn't your kind of fun. What could you say?","That's not really my thing. I can't sing.",["That works for me. I can't sing.","I like the sound of that. I can't sing."],"'That's not really my thing.' bir etkinliğin size göre olmadığını söyler; diğerleri kabul."),
 Q("Which phrase means “Bu pek bana göre değil.”?","That's not really my thing.",["That works for me.","I like the sound of that."],"'That's not really my thing.' samimi bir retle zevkinize uymadığını söyler; diğerleri kabul."),
 Q(N("A: Shall we try karaoke? B: That's not really my thing."),
   "It isn't something I enjoy.",
   ["It doesn't belong to me.", "It isn't a real object."],
   "'my thing' ilgi alanım demektir; eşya değil.")]
QX["I'm not keen on ..."]=[
 Q("A friend suggests going out for dinner, but you are tired and prefer to stay in. What could you say?","I'm not keen on going out tonight. I'm tired.",["I'm all for going out tonight. I'm tired.","I'm up for going out tonight. I'm tired."],"'I'm not keen on ...' + -ing, bir şeye hevesli olmadığını söyler; diğerleri istekli ve yorgunlukla çelişir."),
 Q("Which phrase means “... pek hevesli değilim (-mek/-me)”?","I'm not keen on ...",["Why don't we ...?","How about ...?"],"'I'm not keen on ...' hevessizliktir; diğerleri öneridir."),
 Q(N("I'm not keen on camping in winter."),
   "I don't like that idea much.",
   ["I'm not skilled at doing that.", "I'm not allowed to do that."],
   "'keen on' heves bildirir; beceri değil.")]
QX["Thanks, but I'd rather ..."]=[
 Q("A friend invites you to the cinema, but you want to stay at home tonight. What could you say?","Thanks, but I'd rather stay at home.",["Thanks, but I'd love to come.","Thanks, so I'd rather go out."],"'Thanks, but I'd rather ...' kibarca başka bir tercihi bildirir; diğerleri kabul ya da çelişkili."),
 Q("Which phrase means “Teşekkürler ama ... tercih ederim”?","Thanks, but I'd rather ...",["I like the sound of that.","Sounds good to me."],"'Thanks, but I'd rather ...' teşekkür edip başka bir tercihi bildirir; diğerleri kabul ve öneri."),
 Q(N("Thanks, but I'd rather stay here."),
   'I prefer not to go.',
   ['I used to live here.', "I've been told to wait."],
   "'I'd rather' tercih bildirir ve burada kibarca reddeder.")]
QX["I'd prefer to ..."]=[
 Q("A friend asks, “Shall we drive to the city?” You think the train is cheaper, so you say your preference. What could you say?","I'd prefer to go by train. It's cheaper.",["I'd love to drive. It's cheaper.","Let's go by train, but I'd drive."],"'I'd prefer to ...' tercihi nazikçe bildirir; diğerleri çelişkili."),
 Q("Which phrase means “... yapmayı tercih ederim”?","I'd prefer to ...",["Let's ...","Perhaps we could ..."],"'I'd prefer to ...' kişisel tercih bildirir; diğerleri öneridir."),
 Q(N("I'd prefer to eat at home tonight."),
   "That's what I would choose.",
   ["That's what I usually did.", "That's what I'm forced to do."],
   "'I'd prefer to' tercih bildirir.")]
QX["I'm not sure that's a good idea."]=[
 Q("A friend says, “Let's climb the hill in the storm.” You think it looks dangerous. What could you say?","I'm not sure that's a good idea. It looks dangerous.",["Good idea! It looks dangerous.","That sounds great. It looks dangerous."],"'I'm not sure that's a good idea.' çekincenizi kibarca bildirir; diğerleri kabul eder."),
 Q("Which phrase means “Bunun iyi bir fikir olduğundan emin değilim.”?","I'm not sure that's a good idea.",["That would be perfect.","I like the sound of that."],"'I'm not sure that's a good idea.' çekince bildirir; diğerleri onay."),
 Q(N("A: Let's walk across the ice. B: I'm not sure that's a good idea."),
   'I think it may be unwise.',
   ["I can't remember whose idea it was.", "I'm certain it will be fun."],
   'Kibar bir itiraz/uyarıdır.')]
QX["I'm not convinced that would work."]=[
 Q("A colleague says, “We could just ignore the problem.” You doubt this is effective because it would only get worse. What could you say?","I'm not convinced that would work. It would get worse.",["You've convinced me. It would get worse.","I'm all for it. It would get worse."],"'I'm not convinced that would work.' çözümün işe yarayacağına inanmadığınızı söyler; diğerleri onay."),
 Q("Which phrase means “Bunun işe yarayacağına ikna olmadım.”?","I'm not convinced that would work.",["You've convinced me.","I like the sound of that."],"Şüphe bildirir; diğerleri ikna olmayı ve desteği anlatır."),
 Q(N("I'm not convinced that would work."),
   'I doubt the plan would succeed.',
   ["I haven't tried to get a job there.", "I'm sure the plan has failed."],
   "'work' burada işe yaramaktır; çalışmak/iş değil.")]
QX["That wouldn't be practical."]=[
 Q("A colleague says, “Why don't we hold the meeting on a boat?” You need a quiet room. What could you say?","That wouldn't be practical. We need a quiet room.",["That would be perfect. We need a quiet room.","That works for me. We need a quiet room."],"'That wouldn't be practical.' fikri uygulanabilir bulmadığını söyler; diğerleri onay."),
 Q("Which phrase means “Bu pratik olmaz.”?","That wouldn't be practical.",["That would be perfect.","That works for me."],"Pratik olmadığını söyler; diğerleri uygunluk bildirir."),
 Q(N("That wouldn't be practical with three small children."),
   'It would be hard to manage in real life.',
   ["It wouldn't give us any useful practice.", "It wouldn't be polite to the children."],
   "'practical' uygulanabilir demektir; 'practice' değil.")]
QX["I'm afraid that's not possible."]=[
 Q("Your manager asks, “Could we move the deadline to tomorrow?” The report isn't finished. You answer formally. What could you say?","I'm afraid that's not possible. The report isn't finished.",["Fine by me. The report isn't finished.","That works for me. The report isn't finished."],"'I'm afraid that's not possible.' resmî bir ret; diğerleri kabul eder."),
 Q("Which phrase means “Korkarım bu mümkün değil.” (resmî)?","I'm afraid that's not possible.",["That would be perfect.","I like the sound of that."],"'I'm afraid that's not possible.' resmî bir retti; diğerleri kabul."),
 Q(N("A: Can we check in at 6 a.m.? B: I'm afraid that's not possible."),
   "Sorry, we can't allow it.",
   ["I'm scared that it may happen.", 'Perhaps, if we have a room.'],
   'Resmî ve kibar rettir.')]
QX["Thank you, but I'll pass."]=[
 Q("A friend asks if you'd like to join a night run. You prefer to stay in and don't want to go. What could you say?","Thank you, but I'll pass. I'll stay in.",["Thank you, I'll join. I'll stay in.","I'm up for it. I'll stay in."],"'Thank you, but I'll pass.' teklifi kibarca geri çevirir; diğerleri kabul ve 'stay in' ile çelişir."),
 Q("Which phrase means “Teşekkürler ama pas geçeceğim.”?","Thank you, but I'll pass.",["That works for me.","I like the sound of that."],"Teklifi geri çevirir; diğerleri kabul eder."),
 Q(N("A: Stay for another game? B: Thank you, but I'll pass."),
   "I won't join this time.",
   ["I'll get through the exam.", "I'll walk past you now."],
   "'I'll pass' 'ben almayayım' demektir; sınav geçmek ya da yanından geçmek değil.")]
