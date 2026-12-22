# Elle yazılmış kalıp soruları: Teşekkür ve özür
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
def _q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def _m(tr,c,w,e):return {'q':'Which phrase means “'+tr+'”?','c':c,'w':w,'e':e}
def _u(p,c,w,e):return {'q':'Which sentence uses “'+p+'” correctly?','c':c,'w':w,'e':e}
QX={}
QX["I really appreciate ..."]=[
 _q("Your colleague stayed late to help you finish a report. You want to thank him politely. What could you say?","Thanks, Ali. I really appreciate you staying late.",["Thanks, Ali. It was my pleasure to stay late.","Sorry, Ali. I apologise for keeping you late.","Thanks, Ali. Don't worry about staying late."],"Teşekkür eden kişi 'I really appreciate ...' der; 'my pleasure' teşekküre verilen karşılıktır, 'apologise' özürdür."),
 _m("... -e gerçekten minnettarım","I really appreciate ...",["Never mind about ...","Let's forget about ...","It was my fault that ..."],"'Appreciate' takdir edip minnettar olmak demektir."),
 Q(N('I really appreciate your help with the move.'),
   "I'm truly thankful for it.",
   ['I can now see how much it costs.', 'I think it has grown in value.'],
   "'appreciate' burada minnettar olmaktır; 'değer kazanmak' anlamı değil.")]
QX["I can't thank you enough for ..."]=[
 _q("A neighbour looked after your sick mother for a whole week while you were abroad. You want to express very deep gratitude. What could you say?","I can't thank you enough for looking after my mother.",["Please accept my apologies for your trouble with my mother.","No need to thank me for looking after my mother.","Never mind about my mother; she's fine now."],"Çok derin minnettarlık 'I can't thank you enough for ...' ile anlatılır; diğerleri özür ya da karşılık sözleridir."),
 _m("... için sana nasıl teşekkür etsem bilmiyorum","I can't thank you enough for ...",["No need to thank me for ...","I'm sorry I ...","Never mind about ..."],"'Can't thank enough' teşekkürün yetmeyeceğini, yani çok büyük minneti anlatır."),
 Q(N("I can't thank you enough for looking after Mum."),
   'My thanks feel too small for what you did.',
   ["I'm not able to thank you for what you did.", "I've thanked you enough for what you did."],
   'Olumsuz yapı çok büyük minnettarlık anlatır; teşekkür edememek değil.')]
QX["Thanks a million for ..."]=[
 _q("A good friend lent you his bike for the whole day. You want to thank him in a casual way. What could you say?","Thanks a million for the bike, mate!",["I'm terribly sorry for the bike, mate!","Happy to help with the bike, mate!","Never mind about the bike, mate!"],"Samimi bir teşekkür 'Thanks a million for ...' ile yapılır; 'happy to help' ve 'never mind' karşılık sözleridir."),
 _m("... için çok teşekkürler","Thanks a million for ...",["Don't worry about ...","I apologise for ...","It was my fault that ..."],"'A million' abartılı bir çok anlamı katar; samimi teşekkürdür."),
 Q(N('Thanks a million for the lift!'),
   'Thank you very much.',
   ["Thank you, but it's too much.", 'Thank you for the money.'],
   "'a million' abartılı teşekkürdür; para anlamı yok.")]
QX["I'm so grateful for ..."]=[
 _q("Your teacher stayed after class to explain a hard topic to you. You want to thank her warmly. What could you say?","Miss Clark, I'm so grateful for your advice.",["Miss Clark, it was my pleasure to advise you.","Miss Clark, I apologise for the advice.","Miss Clark, don't worry about the advice."],"Teşekkür eden 'I'm so grateful for ...' der; 'my pleasure' yardım edenin karşılığıdır."),
 _m("... için çok minnettarım","I'm so grateful for ...",["I apologise for ...","It was my fault that ...","Let's forget about ..."],"'Grateful' minnettar demektir."),
 Q(N("I'm so grateful for your support this year."),
   'Your help means a lot to me.',
   ['Your help is something I need.', 'Your help was rather a surprise.'],
   "'grateful for' alınmış yardıma minnettarlıktır; yeni rica değil.")]
QX["It was very kind of you to ..."]=[
 _q("A stranger carried your heavy suitcase up three flights of stairs. You thank him for his kindness. What could you say?","It was very kind of you to carry my suitcase.",["It was very kind of me to carry your suitcase.","It was my fault that you carried my suitcase.","I'm terribly sorry for carrying my suitcase."],"Karşıdakinin naziklik ettiği 'It was very kind of you to ...' ile söylenir; 'of me' kişiyi yanlış yapar."),
 _m("... -mek çok naziklikti","It was very kind of you to ...",["No need to thank me for ...","Never mind about ...","I apologise for ..."],"'Kind of you' karşıdakinin nazik davrandığını söyler."),
 Q(N('It was very kind of you to water my plants.'),
   'That was a really thoughtful thing to do.',
   ['That was the sort of thing you usually do.', "That was something you didn't need to do well."],
   "'kind of you' nezaketi över; 'kind' burada tür demek değil.")]
QX["It was my pleasure to ..."]=[
 _q("At a formal reception, a guest thanks you for hosting the event. You reply formally. What could you say?","It was my pleasure to host you.",["It was very kind of you to host me.","I'm terribly sorry to host you.","I really appreciate hosting you."],"Teşekküre resmî karşılık 'It was my pleasure to ...' ile verilir."),
 _m("... benim için bir zevkti","It was my pleasure to ...",["I'm so grateful for ...","I'm sorry I ...","Let's forget about ..."],"'My pleasure' zevk duyduğunu, yani teşekküre karşılığı anlatır."),
 Q(N('A: Thanks for showing us around. B: It was my pleasure to do it.'),
   'I was happy to help you.',
   ['I did it for my own fun only.', 'I had to do it as my duty.'],
   'Teşekküre kibar karşılıktır; kendi keyfi için yaptığını vurgulamaz.')]
QX["I'm glad I could ..."]=[
 _q("A friend thanks you for fixing her bike. You are happy that you managed to do it. What could you say?","I'm glad I could fix it.",["I can't thank you enough for fixing it.","I'm terribly sorry I fixed it.","Please accept my apologies for fixing it."],"Yapabildiğine sevinmek 'I'm glad I could ...' ile söylenir; diğerleri teşekkür ya da özürdür."),
 _m("... -ebildiğime sevindim","I'm glad I could ...",["Don't worry about ...","I'm sorry I ...","It was very kind of you to ..."],"'I could' yapabilmiş olmayı, 'glad' sevinmeyi anlatır."),
 Q(N("I'm glad I could help you find your keys."),
   "I'm pleased that I was able to assist.",
   ["I'm surprised that I managed to assist.", "I'd be glad if I could assist next time."],
   'Kalıp yardım edebilmiş olmanın memnuniyetidir; şaşkınlık değil.')]
QX["Happy to help with ..."]=[
 _q("Your flatmate thanks you for helping with her essay. You reply casually. What could you say?","No problem. Happy to help with your essay!",["No problem. I'm terribly sorry for your essay!","No problem. I can't thank you enough for your essay!","No problem. I really appreciate your essay!"],"Teşekküre samimi karşılık 'Happy to help with ...' ile verilir."),
 _m("... konusunda yardım etmekten memnuniyet duyarım","Happy to help with ...",["Never mind about ...","I really appreciate ...","I apologise for ..."],"'Happy to help' yardım etmekten memnun olmak demektir."),
 Q(N('Happy to help with the boxes.'),
   "I'm willing and pleased to do it.",
   ["I'm happy that you helped me.", 'Helping always makes boxes light.'],
   'Kalıp yardımı gönüllü üstlenir/karşılar; yardım eden konuşandır.')]
QX["No need to thank me for ..."]=[
 _q("Someone thanks you far too much for passing the salt. You want to say it was nothing. What could you say?","Oh, no need to thank me for passing the salt.",["Oh, I can't thank you enough for passing the salt.","Oh, I apologise for passing the salt.","Oh, it was very kind of you to pass the salt."],"Teşekkürü küçümseyen karşılık 'No need to thank me for ...' ile verilir."),
 _m("... için teşekkür etmene gerek yok","No need to thank me for ...",["I really appreciate ...","I'm sorry I ...","There's no need to apologise for ..."],"'Thank me' teşekkür etmek demektir; 'apologise' özür demektir."),
 Q(N('No need to thank me for dinner.'),
   'It was nothing special for me to do.',
   ["You shouldn't have eaten the dinner.", "I don't want to hear from you again."],
   'Teşekkürü alçakgönüllülükle karşılar; kabalık değildir.')]
QX["Glad to be of help with ..."]=[
 _q("A client thanks you for helping with her job application. You answer in a polite, slightly formal way. What could you say?","Glad to be of help with your application.",["Thanks a million for your application.","I'm terribly sorry about your application.","Please accept my apologies for your application."],"Yardımcı olabildiğine sevinmek 'Glad to be of help with ...' ile söylenir."),
 _m("... konusunda yardımcı olabildiğime sevindim","Glad to be of help with ...",["I'm so grateful for ...","I apologise for ...","It was my fault that ..."],"'Be of help' yardımcı olmak demektir."),
 Q(N('Glad to be of help with your application.'),
   "I'm pleased that I was useful.",
   ["I'm pleased that you were useful.", "I'm glad that I received help."],
   "'be of help' işe yaramaktır; yardımı veren konuşandır.")]
QX["I'm terribly sorry for ..."]=[
 _q("You spilled juice on a friend's new sofa. You feel very bad. What could you say?","I'm terribly sorry for the stain on your sofa.",["I can't thank you enough for the stain on your sofa.","It was very kind of you to stain your sofa.","No need to thank me for the stain on your sofa."],"Büyük pişmanlık 'I'm terribly sorry for ...' ile anlatılır."),
 _m("... için çok özür dilerim","I'm terribly sorry for ...",["Happy to help with ...","I'm so grateful for ...","Never mind about ..."],"'Terribly sorry' çok üzgün olmak, yani içten özür demektir."),
 Q(N("I'm terribly sorry for breaking your vase."),
   'I feel very bad about doing that.',
   ['I did it in a really terrible way.', "I'm a little sad that you lost it."],
   "'terribly' burada 'çok' demektir; 'korkunç biçimde' değil.")]
QX["I apologise for ..."]=[
 _q("You are a manager writing a formal reply to a customer who received the wrong item. What could you write?","Dear Mr Brown, I apologise for the error in your order.",["Dear Mr Brown, thanks a million for the error in your order.","Dear Mr Brown, no need to thank me for the error in your order.","Dear Mr Brown, it was my pleasure to make the error."],"Resmî yazıda özür 'I apologise for ...' ile dilenir."),
 _m("... için özür dilerim","I apologise for ...",["I'm so grateful for ...","Happy to help with ...","Never mind about ..."],"'Apologise' özür dilemek demektir."),
 Q(N('I apologise for the delay in replying.'),
   "I'm formally saying sorry for it.",
   ["I'm explaining what caused it.", "I'm complaining about it."],
   "'apologise for' resmî özürdür; sebep açıklaması zorunlu değil.")]
QX["Please accept my apologies for ..."]=[
 _q("You are writing to a client after your company lost his parcel. You want to sound very formal. What could you write?","Please accept my apologies for the loss of your parcel.",["Don't worry about the loss of your parcel.","Never mind about the loss of your parcel.","It's no big deal about the loss of your parcel."],"Çok resmî özür 'Please accept my apologies for ...' ile yazılır; diğerleri özrü kabul eden tarafın sözleridir."),
 _m("... için lütfen özrümü kabul edin","Please accept my apologies for ...",["It was my pleasure to ...","I'm glad I could ...","Never mind about ..."],"'Accept my apologies' özrümü kabul edin demektir."),
 Q(N('Please accept my apologies for the mistake on your bill.'),
   "We're formally telling you we're sorry.",
   ['Please agree that the mistake was yours.', 'Please take this money for the mistake.'],
   'Resmî özür kalıbıdır; para teklifi ya da suçlama içermez.')]
QX["I'm sorry I ..."]=[
 _q("You forgot to return your friend's book. You tell him you feel bad. What could you say?","I'm sorry I forgot to return your book.",["I'm glad I could return your book.","Don't worry about returning your book.","It was my pleasure to return your book."],"Yaptığı hata için üzüntü 'I'm sorry I ...' ile söylenir; diğerleri sevinç ya da karşılıktır."),
 _m("... -diğim için üzgünüm","I'm sorry I ...",["I'm so grateful for ...","I really appreciate ...","Happy to help with ..."],"'I'm sorry I + fiil' kendi yaptığı şey için üzülmeyi anlatır."),
 Q(N("I'm sorry I forgot your birthday."),
   'I feel bad for not remembering it.',
   ["I didn't hear you, so tell me the date.", 'I wish I could forget about your birthday.'],
   "Burada gerçek özürdür; 'Sorry?' gibi tekrar isteme değil.")]
QX["It was my fault that ..."]=[
 _q("You forgot the tickets, so your group missed the show. You accept the blame. What could you say?","It was my fault that we missed the show.",["It was very kind of you that we missed the show.","I'm so grateful that we missed the show.","No need to thank me that we missed the show."],"Sorumluluğu üstlenmek için 'It was my fault that ...' denir."),
 _m("... benim hatamdı","It was my fault that ...",["Don't worry about ...","I'm so grateful for ...","Glad to be of help with ..."],"'My fault' benim suçum/hatam demektir."),
 Q(N('It was my fault that we missed the bus.'),
   'I was the one who caused it.',
   ['I was the one who noticed it.', 'I had a problem because of it.'],
   "'my fault' sorumluluğu üstlenmektir.")]
QX["Don't worry about ..."]=[
 _q("A friend feels bad after breaking your old mug. You want to reassure him in a relaxed way. What could you say?","Oh, don't worry about the mug.",["Oh, I'm terribly sorry for the mug.","Oh, I can't thank you enough for the mug.","Oh, it was my fault that the mug broke."],"Rahatlatmak için samimi 'Don't worry about ...' kullanılır."),
 _m("... için endişelenme","Don't worry about ...",["I'm sorry I ...","It was my fault that ...","I apologise for ..."],"'Don't worry' endişelenme demektir."),
 Q(N("Don't worry about the broken cup."),
   "It isn't a problem, so relax.",
   ['Be careful not to cut yourself.', "I'll be anxious about it for you."],
   'Özrü kabul edip rahatlatır; uyarı değildir.')]
QX["There's no need to apologise for ..."]=[
 _q("A colleague says sorry for being five minutes late to a meeting. You answer kindly. What could you say?","There's no need to apologise for being late.",["I'm terribly sorry for being late.","Please accept my apologies for being late.","It was my fault that you were late."],"Özür dileyeni rahatlatmak için 'There's no need to apologise for ...' denir."),
 _m("... için özür dilemene gerek yok","There's no need to apologise for ...",["I really appreciate ...","It was my fault that ...","No need to thank me for ..."],"'Apologise' özür dilemek; 'no need' gerek yok demektir."),
 Q(N("There's no need to apologise for being late."),
   "You don't have to say sorry at all.",
   ["You aren't allowed to say sorry now.", "You haven't said sorry well enough."],
   "'no need to' gerek yok demektir; yasak ya da sitem değil.")]
QX["Never mind about ..."]=[
 _q("A friend apologises for forgetting your phone charger. You don't care at all. What could you say, casually?","Never mind about the charger; I found another one.",["I'm terribly sorry about the charger; I found another one.","I can't thank you enough for the charger; I found another one.","It was my fault about the charger; I found another one."],"Önemsemediğini göstermek için 'Never mind about ...' denir."),
 _m("... boş ver","Never mind about ...",["I really appreciate ...","I apologise for ...","It was my fault that ..."],"'Never mind' boş ver, önemli değil demektir."),
 Q(N("We've missed it, but never mind about the film."),
   "It doesn't matter, so forget it.",
   ["Don't think about what it means.", "Don't look after it any longer."],
   "'never mind' boş ver demektir; 'mind' (bakmak, anlam) değil.")]
QX["Let's forget about ..."]=[
 _q("After an argument, you both feel sorry. You suggest moving on. What could you say?","It's fine. Let's forget about the argument.",["It's fine. I'm so grateful for the argument.","It's fine. It was very kind of you to argue.","It's fine. Glad to be of help with the argument."],"Olanı geride bırakmayı önermek için 'Let's forget about ...' denir."),
 _m("... -i unutalım","Let's forget about ...",["I'm sorry I ...","Happy to help with ...","I really appreciate ..."],"'Forget about' unutmak, geride bırakmak demektir."),
 Q(N("We both said silly things. Let's forget about it."),
   "Let's move on and not stay upset.",
   ["Let's try hard to remember it later.", "Let's leave it behind at home."],
   'Burada affedip kapatmaktır; eşyayı unutmak değil.')]
QX["It's no big deal about ..."]=[
 _q("A friend apologises for answering your message very late. You say it doesn't matter, casually. What could you say?","It's no big deal about the late reply.",["I'm terribly sorry about the late reply.","I can't thank you enough for the late reply.","Please accept my apologies for the late reply."],"Önemli olmadığını belirtmek için samimi 'It's no big deal about ...' kullanılır."),
 _m("... o kadar önemli değil","It's no big deal about ...",["I really appreciate ...","I'm glad I could ...","Happy to help with ..."],"'No big deal' büyük bir mesele değil demektir."),
 Q(N("It's no big deal about the late fee."),
   "It isn't serious at all.",
   ["It isn't a good bargain.", "It isn't a large amount of work."],
   "'no big deal' önemli değil demektir; 'deal' anlaşma/indirim değil.")]
