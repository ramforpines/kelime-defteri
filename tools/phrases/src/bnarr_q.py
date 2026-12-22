# Elle yazılmış kalıp soruları: Olay anlatmak
def _q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def _m(tr,c,w,e):return {'q':'Which phrase means “'+tr+'”?','c':c,'w':w,'e':e}
def _u(p,c,w,e):return {'q':'Which sentence uses “'+p+'” correctly?','c':c,'w':w,'e':e}
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
QX={}
QX["Guess what happened!"]=[
 _q("You meet a friend and can't wait to share exciting news. You want him to try to guess it. What could you say?","Guess what happened! I got the job!",["Anyway, I got the job! What about you?","Meanwhile, I got the job!","Apparently, I got the job!"],"Karşındakini tahmine davet ederek heyecanlı bir haber açmak için 'Guess what happened!' denir."),
 _m("Ne oldu tahmin et!","Guess what happened!",["Listen to this!","Did I tell you about ...?","As it turned out, ..."],"'Guess' tahmin etmek demektir; kalıp karşındakini tahmine çağırır."),
 Q(N("“Guess what happened! I've won a trip to Japan!”"),
   'I have exciting news that I want to tell you.',
   ["I don't know what happened, so please help me.", 'I am giving you a test about what took place.', 'I think you already know what has happened.'],
   "'Guess what happened!' haber vermeden önce merak uyandırır; gerçekten tahmin beklemez.")]
QX["You won't believe this, but ..."]=[
 _q("Something so unlikely happened to you that you expect your friend not to believe it. You start telling it. What could you say?","You won't believe this, but I met the president on the bus.",["Anyway, I met the president on the bus today.","Meanwhile, I met the president on the bus today.","Luckily, I met the president on the bus today."],"İnanması zor bir olayı anlatırken 'You won't believe this, but ...' denir."),
 _m("İnanmayacaksın ama ...","You won't believe this, but ...",["Did I tell you about ...?","I'll never forget the time ...","To cut a long story short, ..."],"'Won't believe' inanmayacaksın demektir."),
 Q(N("“You won't believe this, but I met my teacher in Tokyo.”"),
   'What I am going to say is very surprising.',
   ['You never trust anything that I tell you.', 'What I am going to say is not really true.', "I don't want you to believe what I say now."],
   'Kalıp şaşırtıcı bir haberi hazırlar; yalan söyleyeceği ya da güvensizlik anlamı yoktur.')]
QX["I'll never forget the time ..."]=[
 _q("A friend asks about your cousin's wedding. You want to say the funniest moment is unforgettable. What could you say?","I'll never forget the time the cake fell on the priest!",["Anyway, the cake fell on the priest!","Meanwhile, the cake fell on the priest!","Apparently, the cake fell on the priest!"],"Unutulmaz bir anıyı anlatmak için 'I'll never forget the time ...' denir."),
 _m("... zamanı asla unutmam","I'll never forget the time ...",["Did I tell you about ...?","Meanwhile, ...","To cut a long story short, ..."],"'Never forget' asla unutmamak demektir."),
 Q(N("“I'll never forget the time our tent flew away.”"),
   'That event will always stay in my memory.',
   ['I will always remember what the clock said then.', 'I must remember to fix our tent this time.', "I can't remember when our tent was lost."],
   "'the time' burada 'o an, o olay'dır; saat değildir.")]
QX["Listen to this!"]=[
 _q("You have just read something unbelievable in the newspaper and want your friend's attention before you read it out. What could you say?","Listen to this! A man tried to pay with a goat.",["Luckily, a man tried to pay with a goat.","Anyway, a man tried to pay with a goat.","What a relief! A man tried to pay with a goat."],"Dikkat çekip bir şey anlatmaya başlamak için 'Listen to this!' denir."),
 _m("Şunu dinle!","Listen to this!",["Guess what happened!","Did I tell you about ...?","Meanwhile, ..."],"'Listen to this' dinle diye dikkat çeker; 'Guess what' ise tahmin ettirir."),
 Q(N('“Listen to this! ‘Free pizza for all students today.’”'),
   'Pay attention, as I have something interesting.',
   ['You never pay any attention to what I am saying.', 'Listen to this song that is playing now.', 'Please obey the rule that I am going to read.'],
   "'Listen to this!' ilginç bir bilgiyi paylaşmadan önce dikkat çeker; müzik ya da itaat istemez.")]
QX["Did I tell you about ...?"]=[
 _q("You are about to tell a story but you're not sure whether your friend has heard it already. What could you ask?","Hold on, did I tell you about my trip to Japan?",["Hold on, thank goodness for my trip to Japan!","Hold on, to cut a long story short, my trip to Japan.","Hold on, it was a close call, my trip to Japan."],"Daha önce anlatıp anlatmadığını sormak için 'Did I tell you about ...?' kullanılır."),
 _m("... hakkında sana anlattım mı?","Did I tell you about ...?",["Listen to this!","Guess what happened!","As it turned out, ..."],"'Did I tell you' sana söylemiş miydim demektir."),
 Q(N('“Did I tell you about the man on the bus?”'),
   "I want to share a story, if you haven't heard it.",
   ["I can't remember what I once told the man on the bus.", 'Did you tell me about a man you saw on the bus?', 'I am sure that I have already told you this one.'],
   'Kalıp yeni bir hikâye anlatmaya giriş yapar; gerçek bir hafıza sorusu değildir.')]
QX["Apparently, ..."]=[
 _q("You didn't see it yourself, but you heard from people that your neighbours are moving. You pass on the news. What could you say?","Apparently, the neighbours are moving to Canada.",["Luckily, the neighbours are moving to Canada.","Meanwhile, the neighbours are moving to Canada.","To cut a long story short, the neighbours are moving."],"Başkasından duyulan bilgiyi aktarmak için 'Apparently, ...' kullanılır."),
 _m("Anlaşılan ...","Apparently, ...",["Meanwhile, ...","Luckily, ...","Anyway, ..."],"'Apparently' duyduğuma/görünüşe göre demektir."),
 Q(N('“Apparently, the new café sells books too.”'),
   "I have heard this, but I haven't checked.",
   ['I can clearly see this with my own eyes.', 'The café has suddenly appeared with books.', 'I am completely certain that this is true.'],
   "'Apparently' 'duyduğuma göre' demektir; 'apaçık' ya da kesin bilgi değildir.")]
QX["As it turned out, ..."]=[
 _q("You looked for your lost key for hours. At last you discovered it had been in your jacket all along. What could you say?","As it turned out, the key was in my jacket all along.",["Meanwhile, the key was in my jacket all along.","Anyway, the key was in my jacket all along.","I'll never forget the time the key was in my jacket."],"Sonradan ortaya çıkan gerçek 'As it turned out, ...' ile anlatılır."),
 _m("Sonradan anlaşıldı ki ...","As it turned out, ...",["Meanwhile, ...","Luckily, ...","Guess what happened!"],"'Turn out' sonradan ortaya çıkmak demektir."),
 Q(N('“We expected a boring evening. As it turned out, it was great.”'),
   'In the end, things were not as we expected.',
   ['The evening was great after we turned around.', 'Things happened just as we thought they would.', 'It was great when it was our turn to speak.'],
   "'As it turned out' 'sonradan anlaşıldı ki' demektir; dönmek ya da sıra gelmek değildir.")]
QX["The next thing I knew, ..."]=[
 _q("You were watching TV and, in what felt like a second, you were suddenly lying in bed and it was morning. What could you say?","I was watching TV, and the next thing I knew, it was morning.",["I was watching TV, and anyway, it was morning.","I was watching TV, and luckily, it was morning.","I was watching TV, and what a relief, it was morning."],"Fark etmeden olan ani bir değişimi 'The next thing I knew, ...' anlatır."),
 _m("Bir de baktım ki ...","The next thing I knew, ...",["Apparently, ...","Meanwhile, ...","To cut a long story short, ..."],"Kalıp, olayın birden değiştiğini fark etme anını anlatır."),
 Q(N('“I slipped on the step, and the next thing I knew, I was in hospital.”'),
   "Things happened so fast that I can't recall the middle.",
   ['The next fact that I learned was about the hospital.', 'I had planned that my next step would be the hospital.', 'I knew very well each thing that happened after I fell.'],
   "Kalıp arada olanların farkında olmadan ani geçişi anlatır: 'bir de baktım ki'.")]
QX["Meanwhile, ..."]=[
 _q("You were queuing at the bank. At the same moment, your friend was parking the car outside. What could you say?","I was queuing at the bank. Meanwhile, my friend was parking the car.",["I was queuing at the bank. Anyway, my friend was parking the car.","I was queuing at the bank. Luckily, my friend was parking the car.","I was queuing at the bank. Guess what happened! My friend was parking."],"Aynı anda başka yerde olan şey 'Meanwhile, ...' ile anlatılır."),
 _m("Bu arada ...","Meanwhile, ...",["Luckily, ...","Apparently, ...","Anyway, ..."],"'Meanwhile' aynı sırada anlamına gelir."),
 Q(N('“Mum was shopping. Meanwhile, I was trying to fix the tap.”'),
   'These two things were happening at the same time.',
   ['I fixed the tap only after Mum had come back home.', 'Mum was being unkind while I fixed the tap.', 'I fixed the tap because Mum was out shopping.'],
   "'Meanwhile' 'bu arada' demektir; sonrasını ya da nedeni anlatmaz, 'mean' (kaba) ile de ilgisi yoktur.")]
QX["Luckily, ..."]=[
 _q("A car was completely destroyed in a crash, but the driver walked away without a scratch. You want to say it was fortunate. What could you say?","The car was destroyed. Luckily, nobody was hurt.",["The car was destroyed. Anyway, nobody was hurt.","The car was destroyed. Meanwhile, nobody was hurt.","The car was destroyed. Apparently, nobody was hurt."],"Şanslı bir sonucu belirtmek için 'Luckily, ...' kullanılır."),
 _m("Neyse ki ...","Luckily, ...",["Meanwhile, ...","Apparently, ...","The next thing I knew, ..."],"'Luckily' şans eseri/neyse ki demektir."),
 Q(N('“I left my bag on the bus. Luckily, the driver found it.”'),
   'It was a good thing that this happened.',
   ['It was a bad thing that this happened.', 'The driver found it, as he usually does.', 'The driver found it after trying very hard.'],
   "'Luckily' 'neyse ki' demektir; olumlu bir şansı bildirir.")]
QX["Thank goodness for that!"]=[
 _q("Your friend says, “I found your phone!” You thought you had lost it for ever. What could you say?","Thank goodness for that! I thought it was gone for good.",["Listen to this! I thought it was gone for good.","Guess what happened! I thought it was gone for good.","Meanwhile, I thought it was gone for good."],"Kötü bir ihtimal ortadan kalkınca duyulan rahatlama 'Thank goodness for that!' ile söylenir."),
 _m("Çok şükür!","Thank goodness for that!",["Guess what happened!","Anyway, ...","As it turned out, ..."],"'Thank goodness' Allah'a şükür demektir."),
 Q(N('A: The fire was only in the bin. B: Thank goodness for that!'),
   'I am very glad it was not worse.',
   ['I want to thank you for your kindness.', 'I am grateful that someone lit the bin.', "I think it is a pity it wasn't bigger."],
   "'Thank goodness' rahatlama ifadesidir: 'çok şükür'. Birine teşekkür değildir.")]
QX["It was a close call."]=[
 _q("A friend asks if you caught the last train. You jumped on just as the doors closed. What could you say?","Just. It was a close call.",["Just. Anyway, how was your day?","Just. Meanwhile, my friend was waiting.","Just. Guess what happened!"],"Zar zor kurtulduğunu anlatmak için 'It was a close call.' denir."),
 _m("Kıl payı kurtuldum.","It was a close call.",["Luckily, ...","To cut a long story short, ...","Meanwhile, ..."],"'Close call' tehlikenin ucundan dönmek demektir."),
 Q(N('“The lorry just missed us. It was a close call.”'),
   'Something bad very nearly happened to us.',
   ['Someone phoned us from a place nearby.', 'It was hard to decide what we should do.', 'The lorry was closed when it went past us.'],
   "'close call' kıl payı atlatılan tehlikedir; yakın bir telefon araması değildir.")]
QX["What a relief!"]=[
 _q("You were very worried about an exam, and the teacher has just said you passed. How could you react?","What a relief! I was so worried.",["Listen to this! I was so worried.","Guess what happened! I was so worried.","Meanwhile, I was so worried."],"Endişe sona erince 'What a relief!' denir."),
 _m("Ne büyük rahatlık!","What a relief!",["It was a close call.","Guess what happened!","Anyway, ..."],"'Relief' rahatlama demektir."),
 Q(N("A: I've found your passport. B: What a relief!"),
   'I feel so much better now.',
   ['I am very surprised you looked.', 'I would like to have a short rest.', 'I am still very worried about it.'],
   "'What a relief!' 'oh, rahatladım' demektir; 'relief' dinlenme molası değildir.")]
QX["Anyway, ..."]=[
 _q("You have been talking about the weather for a while and want to return to the plans for Saturday. What could you say, casually?","Anyway, let's get back to Saturday's plans.",["Apparently, let's get back to Saturday's plans.","Luckily, let's get back to Saturday's plans.","Meanwhile, let's get back to Saturday's plans."],"Konuya geri dönmek ya da konuyu kapatmak için samimi 'Anyway, ...' kullanılır."),
 _m("Neyse, ...","Anyway, ...",["Meanwhile, ...","Apparently, ...","To cut a long story short, ..."],"'Anyway' neyse, her neyse demektir."),
 Q(N('“The holiday was lovely, honestly. Anyway, what have you been doing?”'),
   "Let's move on from this subject to you.",
   ['I will do this in any way that you want.', 'I am still not finished talking about it.', 'The holiday was not lovely after all.'],
   "'Anyway' konuyu değiştirir: 'neyse'. Önceki sözü yalanlamaz.")]
QX["To cut a long story short, ..."]=[
 _q("A friend asks about your ten-hour journey. You don't want to give every detail and want to summarise quickly. What could you say?","To cut a long story short, we got there at midnight.",["I'll never forget the time we got there at midnight.","The next thing I knew, we got there at midnight.","Did I tell you about it? We got there at midnight."],"Ayrıntılara girmeden özetlemek için 'To cut a long story short, ...' denir."),
 _m("Uzun lafın kısası, ...","To cut a long story short, ...",["Did I tell you about ...?","As it turned out, ...","The next thing I knew, ..."],"'Cut short' kısaltmak demektir."),
 Q(N('“We missed the bus, then got lost… to cut a long story short, we walked home.”'),
   'I will skip the details and tell you the result.',
   ['I will stop here and not tell you how it ended.', 'We took a very short road so that we got home fast.', 'I need to cut some pages from my long story.'],
   "Deyim 'uzun lafın kısası' demektir; kesmek ya da kestirme yol anlamı yoktur.")]
