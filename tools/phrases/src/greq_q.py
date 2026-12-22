# Elle yazılmış kalıp soruları. f1: durum->kalıp, f2: Türkçe->kalıp, f4: doğru kullanım.
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
def S(q,c,w,e):return {'q':q+' What could you say?','c':c,'w':w,'e':e}
def M(tr,c,w,e):return {'q':'Which phrase means “%s”?'%tr,'c':c,'w':w,'e':e}
def U(k,c,w,e):return {'q':'Which sentence uses “%s” correctly?'%k.replace(' ...','').replace('...','').strip(),'c':c,'w':w,'e':e}
QX={}
QX.update({
"Could you possibly ...":[
 S("You are writing to a colleague you hardly know. You want her to send you the report by Friday, and you want to sound very polite.","Could you possibly send me the report by Friday?",["May I send you the report by Friday?","I'd rather you didn't send me the report by Friday."],"Karşıdakinden nazik rica 'Could you possibly'; diğerleri izin isteme ve reddetme."),
 M("Mümkünse ... -ebilir misiniz?","Could you possibly ...",["Do you mind if I ...","Feel free to ..."],"Bu kalıp karşıdakinden rica eder; diğerleri izin isteme ve izin verme."),
 Q(N('Could you possibly lend me your charger?'),
   "I'm politely asking you to let me use it.",
   ["I'm asking whether you're able to own one.", "I'm guessing that you may give it away."],
   "'Could you possibly' çok kibar ricadır; gerçekten yetenek sormaz.")],
"Would you mind ...":[
 S("Your neighbour is playing loud music at night. You want him to turn it down.","Would you mind turning the music down?",["Do you mind if I turn the music down?","I was wondering whether I could turn the music down."],"Karşıdakinden bir şey istemek için 'Would you mind + -ing'; diğerleri kendin yapmak için izin ister."),
 M("... -meniz mümkün mü?","Would you mind ...",["May I ...","I'm afraid I can't ..."],"'Would you mind -ing' karşıdakinden rica; diğerleri izin isteme ve reddetme."),
 Q(N('Would you mind closing the window?'),
   "Please shut it, if that's no trouble.",
   ['Are you thinking about the window?', 'Do you dislike windows that are closed?'],
   "'Would you mind -ing' ricadır; 'mind' akıl ya da düşünmek değil.")],
"I was wondering if you could ...":[
 S("You phone a hotel. You want to ask very politely for a late check-out.","I was wondering if you could arrange a late check-out.",["Feel free to arrange a late check-out.","I'd rather you didn't arrange a late check-out."],"Resmî nazik rica: 'I was wondering if you could'; diğerleri izin verme ve istememe."),
 M("... -ebilir misiniz diye merak ediyordum","I was wondering if you could ...",["Is it all right if I ...","By all means ..."],"Bu kalıp karşıdakinden rica eder; 'Is it all right if I' kendin için izin ister."),
 Q(N('I was wondering if you could help me with this form.'),
   "I'm gently asking for your help.",
   ['I was curious about your skills last week.', "I'm surprised that you are able to help."],
   "'I was wondering' geçmiş biçimde ama şimdiki yumuşak ricadır.")],
"Would it be possible to ...":[
 S("You are at a hotel reception. Your room is noisy, and you want to ask politely for a quieter one.","Would it be possible to move to a quieter room?",["I'm afraid it's not possible to move to a quieter room.","Feel free to move to a quieter room."],"Resmî rica: 'Would it be possible to'; 'I'm afraid it's not possible' reddetmedir."),
 M("... -mek mümkün olur mu?","Would it be possible to ...",["I'd rather you didn't ...","I'm afraid it's not possible to ..."],"Bu kalıp rica eder; diğerleri istememe ve reddetme."),
 Q(N('Would it be possible to change my appointment?'),
   "I'd like to move it, if you can.",
   ["I'd like to know if change is good.", "I'm telling you that I won't come."],
   'Kalıp resmî ricadır; felsefi soru ya da iptal bildirimi değil.')],
"I'd really appreciate it if you could ...":[
 S("You are ending a polite email to a client. You need him to confirm the details by Monday.","I'd really appreciate it if you could confirm the details by Monday.",["I'd rather you didn't confirm the details by Monday.","Do you mind if I confirm the details by Monday?"],"Nazik rica: 'I'd really appreciate it if you could'; diğerleri istememe ve izin isteme."),
 M("... -ebilirseniz çok memnun olurum","I'd really appreciate it if you could ...",["Do you mind if I ...","I'm afraid it's not possible to ..."],"Bu kalıp karşıdakinden resmî rica; diğerleri izin ve reddetme."),
 Q(N("I'd really appreciate it if you could reply by Friday."),
   "I'm kindly asking for an answer by then.",
   ["I'm thanking you for the answer you sent.", "I'm warning you that Friday is too late."],
   "'I'd really appreciate it if' ricadır; henüz yapılmış bir şeye teşekkür değil.")],
"May I ...":[
 S("You are in a library and want to use the librarian's phone. You want to sound polite.","May I use your phone for a moment?",["Feel free to use my phone for a moment.","I'd rather you didn't use my phone."],"İzin isteme: 'May I'; diğerleri izin verme ve istememe."),
 M("... -ebilir miyim?","May I ...",["Would you mind ...","Feel free to ..."],"'May I' kendin için izin ister; diğerleri rica ve izin verme."),
 Q(N('May I use your phone?'),
   'Will you allow me to use it?',
   ["Is it likely that I'll use it?", 'Am I able to work out how to use it?'],
   "'May I' izin ister; 'may' burada olasılık değil.")],
"Is it all right if I ...":[
 S("You are in a friend's flat and your phone battery is nearly dead. You want to ask if you can use a socket.","Is it all right if I charge my phone here?",["Would you mind charging my phone here?","Feel free to charge my phone here."],"Kendin için izin: 'Is it all right if I'; diğerleri karşıdan rica ya da izin verme."),
 M("... -mem sorun olur mu?","Is it all right if I ...",["Could you possibly ...","I'd rather you didn't ..."],"Kendin için izin ister; diğerleri rica ve istememe."),
 Q(N('Is it all right if I leave a bit early?'),
   "I'm asking for your permission.",
   ["I'm asking if I'm feeling well enough.", "I'm telling you that I left early."],
   "'Is it all right if' izin ister; sağlık sormaz.")],
"Do you mind if I ...":[
 S("You are in a room where your friend is reading. You want to switch on the TV yourself.","Do you mind if I switch on the TV?",["Would you mind switching on the TV for me?","I was wondering if you could switch on the TV."],"Kendin yapacağın şey için 'Do you mind if I'; diğerleri karşıdan yapmasını ister."),
 M("... -mamın bir sakıncası var mı?","Do you mind if I ...",["I was wondering if you could ...","By all means ..."],"Kendin için izin ister; diğerleri rica ve izin verme."),
 Q(N('Do you mind if I sit here?'),
   'Is it OK with you if I take this seat?',
   ['Are you thinking about where I should sit?', 'Would you like to sit here instead of me?'],
   "'Do you mind if' sakınca sorar; olumlu izin için cevap 'No, not at all' olur.")],
"Would it be okay if I ...":[
 S("You have a dentist appointment tomorrow morning. You ask your boss if you can come to work an hour later.","Would it be okay if I came in an hour later tomorrow?",["I'm afraid I can't come in an hour later tomorrow.","I'd rather you didn't come in an hour later tomorrow."],"Kendin için izin: 'Would it be okay if I'; diğerleri reddetme ve istememe."),
 M("... -sam uygun olur mu?","Would it be okay if I ...",["I'd rather you didn't ...","I'm afraid I can't ..."],"İzin sorar; diğerleri istememe ve reddetme."),
 Q(N('Would it be okay if I brought a friend?'),
   "I'm checking that you don't object.",
   ["I'm asking if my friend is feeling okay.", "I'm telling you my friend is coming."],
   'Kalıp izin ister; karar bildirmez.')],
"I was wondering whether I could ...":[
 S("You email your professor. You want to ask politely if you may hand in your essay a day late.","I was wondering whether I could hand in my essay a day late.",["Feel free to hand in your essay a day late.","I'd rather you didn't hand in your essay a day late."],"Resmî izin isteme: 'I was wondering whether I could'; diğerleri izin verme ve istememe."),
 M("... -ebilir miyim diye merak ediyordum","I was wondering whether I could ...",["I'd really appreciate it if you could ...","Feel free to ..."],"Kendin için resmî izin; 'appreciate if you could' karşıdan rica eder."),
 Q(N('I was wondering whether I could take Monday off.'),
   "I'm carefully asking for a day's leave.",
   ['I was trying to guess what happens Monday.', "I'm saying that I didn't work last Monday."],
   'Yumuşak izin isteme biçimidir; geçmiş zaman nezaket içindir.')],
"Feel free to ...":[
 S("A colleague asks if he can use your stapler. You are happy to let him.","Sure. Feel free to use my stapler.",["Sure. Would you mind using my stapler?","Sure. May I use my stapler?"],"İzin vermek için 'Feel free to'; diğerleri rica ya da izin isteme."),
 M("Çekinmeden ... -ebilirsin","Feel free to ...",["I'm afraid I can't ...","Could you possibly ..."],"'Feel free to' izin verir; diğerleri reddetme ve rica."),
 Q(N('Feel free to take some biscuits.'),
   "You're welcome to have some.",
   ['You can have some without paying us.', 'You should check how they feel.'],
   "'Feel free to' 'çekinme' demektir; dokunma ya da ücret anlamı yok.")],
"By all means ...":[
 S("A visitor asks if she may take photos in your museum. You are glad to allow it, and you want to sound formal.","By all means, take as many photos as you like.",["I'm afraid it's not possible to take photos.","I was wondering if you could take a photo."],"Resmî izin verme: 'By all means'; diğerleri reddetme ve rica."),
 M("Elbette, buyurun ...","By all means ...",["I'd rather you didn't ...","Do you mind if I ..."],"'By all means' izin verir; diğerleri istememe ve izin isteme."),
 Q(N('A: Can I borrow this chair? B: By all means.'),
   'Yes, of course you can.',
   ['Only if you use every method.', "I'm not sure that you can."],
   "'By all means' memnuniyetle onaydır; 'her yolla' diye okunmaz.")],
"I'm afraid I can't ...":[
 S("A friend asks you to come to the cinema tonight. You have to study.","I'm afraid I can't come tonight. I have to study.",["By all means come tonight. I have to study.","Would you mind coming tonight? I have to study."],"Reddetmek için 'I'm afraid I can't'; diğerleri izin verme ve rica."),
 M("Maalesef ... -emem","I'm afraid I can't ...",["Feel free to ...","Would you mind ..."],"Reddetme; diğerleri izin ve rica."),
 Q(N("I'm afraid I can't come to the meeting."),
   "I'm sorry, but I won't be able to be there.",
   ["I'm scared of what will happen at the meeting.", "I'm not certain whether I'll be there or not."],
   "'I'm afraid' kibar 'maalesef'tir; korku ya da kararsızlık değil.")],
"I'd rather you didn't ...":[
 S("A friend asks if he can bring his dog to your flat. You are allergic to dogs.","I'd rather you didn't bring him. I'm allergic.",["By all means bring him. I'm allergic.","Feel free to bring him. I'm allergic."],"Nazikçe istemediğini 'I'd rather you didn't' ile söylersin; diğerleri izin verir."),
 M("... -mamanı tercih ederim","I'd rather you didn't ...",["Is it all right if I ...","By all means ..."],"Bu kalıp istemediğini bildirir; diğerleri izin isteme ve izin verme."),
 Q(N("I'd rather you didn't tell anyone."),
   'Please keep this to yourself.',
   ["I'm glad that you didn't tell.", 'You may tell people if you like.'],
   "'I'd rather you didn't' kibar ama net bir 'yapma'dır; 'didn't' geçmiş anlatmaz.")],
"I'm afraid it's not possible to ...":[
 S("A hotel guest asks to cancel his booking for free. The hotel policy doesn't allow it, and you are the receptionist.","I'm afraid it's not possible to cancel without a fee.",["Would it be possible to cancel without a fee?","Feel free to cancel without a fee."],"Resmî reddetme: 'I'm afraid it's not possible to'; diğerleri rica ve izin verme."),
 M("Maalesef ... mümkün değil","I'm afraid it's not possible to ...",["Would it be okay if I ...","I was wondering if you could ..."],"Resmî reddetme; diğerleri izin isteme ve rica."),
 Q(N("I'm afraid it's not possible to extend the deadline."),
   'Sorry, the date cannot be moved.',
   ['The date might be moved later on.', "I'm worried about moving the date."],
   'Resmî ve kibar rettir; kapı açık bırakmaz.')],
})
