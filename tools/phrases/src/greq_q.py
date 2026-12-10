# Elle yazılmış kalıp soruları. f1: durum->kalıp, f2: Türkçe->kalıp, f4: doğru kullanım.
def S(q,c,w,e):return {'q':q+' What could you say?','c':c,'w':w,'e':e}
def M(tr,c,w,e):return {'q':'Which phrase means “%s”?'%tr,'c':c,'w':w,'e':e}
def U(k,c,w,e):return {'q':'Which sentence uses “%s” correctly?'%k.replace(' ...','').replace('...','').strip(),'c':c,'w':w,'e':e}
QX={}
QX.update({
"Could you possibly ...":[
 S("You are writing to a colleague you hardly know. You want her to send you the report by Friday, and you want to sound very polite.","Could you possibly send me the report by Friday?",["May I send you the report by Friday?","I'd rather you didn't send me the report by Friday."],"Karşıdakinden nazik rica 'Could you possibly'; diğerleri izin isteme ve reddetme."),
 M("Mümkünse ... -ebilir misiniz?","Could you possibly ...",["Do you mind if I ...","Feel free to ..."],"Bu kalıp karşıdakinden rica eder; diğerleri izin isteme ve izin verme."),
 U("Could you possibly ...","Could you possibly lend me your notes? I was ill last week.",["Could you possibly lend me your notes? Of course, take them.","Could you possibly lend me your notes? Hand them over, you idiot!"],"Nazik bir rica; kendi ricasına cevap vermek ya da kaba dil kullanmak yanlıştır.")],
"Would you mind ...":[
 S("Your neighbour is playing loud music at night. You want him to turn it down.","Would you mind turning the music down?",["Do you mind if I turn the music down?","I was wondering whether I could turn the music down."],"Karşıdakinden bir şey istemek için 'Would you mind + -ing'; diğerleri kendin yapmak için izin ister."),
 M("... -meniz mümkün mü?","Would you mind ...",["May I ...","I'm afraid I can't ..."],"'Would you mind -ing' karşıdakinden rica; diğerleri izin isteme ve reddetme."),
 U("Would you mind ...","Would you mind closing the door? There's a draught.",["Would you mind closing the door? Yes, I'd be happy to.","Would you mind closing the door? I'll close it for you."],"Rica cümlesi; cevabını da aynı cümleye koymak ya da kendin yapacağını söylemek yanlıştır.")],
"I was wondering if you could ...":[
 S("You phone a hotel. You want to ask very politely for a late check-out.","I was wondering if you could arrange a late check-out.",["Feel free to arrange a late check-out.","I'd rather you didn't arrange a late check-out."],"Resmî nazik rica: 'I was wondering if you could'; diğerleri izin verme ve istememe."),
 M("... -ebilir misiniz diye merak ediyordum","I was wondering if you could ...",["Is it all right if I ...","By all means ..."],"Bu kalıp karşıdakinden rica eder; 'Is it all right if I' kendin için izin ister."),
 U("I was wondering if you could ...","I was wondering if you could recommend a good dentist.",["I was wondering if you could recommend a good dentist. I'm happy to help you.","I was wondering if you could, bro, hook me up with a dentist, yeah?"],"Resmî bir rica; rol karışıklığı ya da laubali dille uymaz.")],
"Would it be possible to ...":[
 S("You are at a hotel reception. Your room is noisy, and you want to ask politely for a quieter one.","Would it be possible to move to a quieter room?",["I'm afraid it's not possible to move to a quieter room.","Feel free to move to a quieter room."],"Resmî rica: 'Would it be possible to'; 'I'm afraid it's not possible' reddetmedir."),
 M("... -mek mümkün olur mu?","Would it be possible to ...",["I'd rather you didn't ...","I'm afraid it's not possible to ..."],"Bu kalıp rica eder; diğerleri istememe ve reddetme."),
 U("Would it be possible to ...","Would it be possible to extend the deadline by one day?",["Would it be possible to extend the deadline? Certainly, feel free to.","Would it be possible to extend the deadline? No, I'd never ask that."],"Resmî rica; cevabıyla birlikte ya da emir tonuyla yanlıştır.")],
"I'd really appreciate it if you could ...":[
 S("You are ending a polite email to a client. You need him to confirm the details by Monday.","I'd really appreciate it if you could confirm the details by Monday.",["I'd rather you didn't confirm the details by Monday.","Do you mind if I confirm the details by Monday?"],"Nazik rica: 'I'd really appreciate it if you could'; diğerleri istememe ve izin isteme."),
 M("... -ebilirseniz çok memnun olurum","I'd really appreciate it if you could ...",["Do you mind if I ...","I'm afraid it's not possible to ..."],"Bu kalıp karşıdakinden resmî rica; diğerleri izin ve reddetme."),
 U("I'd really appreciate it if you could ...","I'd really appreciate it if you could keep this private.",["I'd really appreciate it if you could keep this private. I'll be happy to do it for you.","I'd really appreciate it if you could keep this private, so tell everyone."],"Rica çelişkisiz olmalı; kendin yapmak ya da herkese söylemek ricayla uyuşmaz.")],
"May I ...":[
 S("You are in a library and want to use the librarian's phone. You want to sound polite.","May I use your phone for a moment?",["Feel free to use my phone for a moment.","I'd rather you didn't use my phone."],"İzin isteme: 'May I'; diğerleri izin verme ve istememe."),
 M("... -ebilir miyim?","May I ...",["Would you mind ...","Feel free to ..."],"'May I' kendin için izin ister; diğerleri rica ve izin verme."),
 U("May I ...","May I come in? I have an appointment at ten.",["May I come in? Yes, please do.","May I come in? No, you may not, so I'm coming in."],"Resmî izin sorusu; cevabıyla birlikte ya da emir tonuyla yanlıştır.")],
"Is it all right if I ...":[
 S("You are in a friend's flat and your phone battery is nearly dead. You want to ask if you can use a socket.","Is it all right if I charge my phone here?",["Would you mind charging my phone here?","Feel free to charge my phone here."],"Kendin için izin: 'Is it all right if I'; diğerleri karşıdan rica ya da izin verme."),
 M("... -mem sorun olur mu?","Is it all right if I ...",["Could you possibly ...","I'd rather you didn't ..."],"Kendin için izin ister; diğerleri rica ve istememe."),
 U("Is it all right if I ...","Is it all right if I bring a friend to the party?",["Is it all right if I bring a friend? Yes, it's all right, bring one.","Is it all right if I bring a friend? Yes, I am bringing one tomorrow."],"İzin sorusu; cevabı içermez ve emir tonu taşımaz.")],
"Do you mind if I ...":[
 S("You are in a room where your friend is reading. You want to switch on the TV yourself.","Do you mind if I switch on the TV?",["Would you mind switching on the TV for me?","I was wondering if you could switch on the TV."],"Kendin yapacağın şey için 'Do you mind if I'; diğerleri karşıdan yapmasını ister."),
 M("... -mamın bir sakıncası var mı?","Do you mind if I ...",["I was wondering if you could ...","By all means ..."],"Kendin için izin ister; diğerleri rica ve izin verme."),
 U("Do you mind if I ...","Do you mind if I sit here? The other seats are taken.",["Do you mind if I sit here? I have been sitting here for an hour.","Do you mind if I sit here, you fool? Move over!"],"İzin sorusu henüz yapılmamış bir eylem içindir; kaba dille uymaz.")],
"Would it be okay if I ...":[
 S("You have a dentist appointment tomorrow morning. You ask your boss if you can come to work an hour later.","Would it be okay if I came in an hour later tomorrow?",["I'm afraid I can't come in an hour later tomorrow.","I'd rather you didn't come in an hour later tomorrow."],"Kendin için izin: 'Would it be okay if I'; diğerleri reddetme ve istememe."),
 M("... -sam uygun olur mu?","Would it be okay if I ...",["I'd rather you didn't ...","I'm afraid I can't ..."],"İzin sorar; diğerleri istememe ve reddetme."),
 U("Would it be okay if I ...","Would it be okay if I left early today? I have a doctor's appointment.",["Would it be okay if I left early yesterday? I have a doctor's appointment.","Would it be okay if I left early today? I'm your manager, so you must leave."],"İzin gelecek ya da şimdi için istenir; geçmiş zamana ya da rol karışıklığına uymaz.")],
"I was wondering whether I could ...":[
 S("You email your professor. You want to ask politely if you may hand in your essay a day late.","I was wondering whether I could hand in my essay a day late.",["Feel free to hand in your essay a day late.","I'd rather you didn't hand in your essay a day late."],"Resmî izin isteme: 'I was wondering whether I could'; diğerleri izin verme ve istememe."),
 M("... -ebilir miyim diye merak ediyordum","I was wondering whether I could ...",["I'd really appreciate it if you could ...","Feel free to ..."],"Kendin için resmî izin; 'appreciate if you could' karşıdan rica eder."),
 U("I was wondering whether I could ...","I was wondering whether I could use your printer for a few pages.",["I was wondering whether I could use your printer. Sure, go ahead and use it.","I was wondering whether I could use your printer, bro? Just let me."],"Resmî izin isteme; cevabı içermez ve laubali olmaz.")],
"Feel free to ...":[
 S("A colleague asks if he can use your stapler. You are happy to let him.","Sure. Feel free to use my stapler.",["Sure. Would you mind using my stapler?","Sure. May I use my stapler?"],"İzin vermek için 'Feel free to'; diğerleri rica ya da izin isteme."),
 M("Çekinmeden ... -ebilirsin","Feel free to ...",["I'm afraid I can't ...","Could you possibly ..."],"'Feel free to' izin verir; diğerleri reddetme ve rica."),
 U("Feel free to ...","Feel free to call me if you need anything.",["Feel free to call me. I'd rather you didn't.","Feel free to call me. I'm afraid you can't."],"'Feel free to' izin verir; hemen ardından yasaklamak çelişir.")],
"By all means ...":[
 S("A visitor asks if she may take photos in your museum. You are glad to allow it, and you want to sound formal.","By all means, take as many photos as you like.",["I'm afraid it's not possible to take photos.","I was wondering if you could take a photo."],"Resmî izin verme: 'By all means'; diğerleri reddetme ve rica."),
 M("Elbette, buyurun ...","By all means ...",["I'd rather you didn't ...","Do you mind if I ..."],"'By all means' izin verir; diğerleri istememe ve izin isteme."),
 U("By all means ...","By all means, use the office phone.",["By all means, don't use the office phone. It's forbidden.","By all means, may I use the office phone?"],"İzin verme kalıbıdır; yasaklama ya da izin isteme çelişir.")],
"I'm afraid I can't ...":[
 S("A friend asks you to come to the cinema tonight. You have to study.","I'm afraid I can't come tonight. I have to study.",["By all means come tonight. I have to study.","Would you mind coming tonight? I have to study."],"Reddetmek için 'I'm afraid I can't'; diğerleri izin verme ve rica."),
 M("Maalesef ... -emem","I'm afraid I can't ...",["Feel free to ...","Would you mind ..."],"Reddetme; diğerleri izin ve rica."),
 U("I'm afraid I can't ...","I'm afraid I can't help you today. I'm busy all day.",["I'm afraid I can't help you today. I'd be glad to help.","I'm afraid I can't help you today, so I'll definitely help you."],"Reddetme kalıbı; yardım etmeyi kabul etmekle çelişir.")],
"I'd rather you didn't ...":[
 S("A friend asks if he can bring his dog to your flat. You are allergic to dogs.","I'd rather you didn't bring him. I'm allergic.",["By all means bring him. I'm allergic.","Feel free to bring him. I'm allergic."],"Nazikçe istemediğini 'I'd rather you didn't' ile söylersin; diğerleri izin verir."),
 M("... -mamanı tercih ederim","I'd rather you didn't ...",["Is it all right if I ...","By all means ..."],"Bu kalıp istemediğini bildirir; diğerleri izin isteme ve izin verme."),
 U("I'd rather you didn't ...","I'd rather you didn't park in front of my gate.",["I'd rather you didn't park in front of my gate. Please park there.","I'd rather you didn't park there, so you must park there."],"İstememe kalıbı; aynı eylemi istemekle çelişir.")],
"I'm afraid it's not possible to ...":[
 S("A hotel guest asks to cancel his booking for free. The hotel policy doesn't allow it, and you are the receptionist.","I'm afraid it's not possible to cancel without a fee.",["Would it be possible to cancel without a fee?","Feel free to cancel without a fee."],"Resmî reddetme: 'I'm afraid it's not possible to'; diğerleri rica ve izin verme."),
 M("Maalesef ... mümkün değil","I'm afraid it's not possible to ...",["Would it be okay if I ...","I was wondering if you could ..."],"Resmî reddetme; diğerleri izin isteme ve rica."),
 U("I'm afraid it's not possible to ...","I'm afraid it's not possible to refund the ticket after the show.",["I'm afraid it's not possible to refund the ticket. Here is your money.","I'm afraid it's not possible to refund the ticket, mate, no worries, ha!"],"Resmî reddetme; parayı vermek ya da laubali üslup çelişir.")],
})
