# Elle yazılmış sorular: Doktor ve eczane
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
QX={}
QX["I've got a ..."]=[
 Q("At the doctor's, the doctor asks, “What seems to be the problem?” You have a headache. What could you say?","I've got a terrible headache.",["You should stay in bed.","Do you have anything for it?"],"Rahatsızlığı 'I've got a ...' bildirir; diğerleri doktorun tavsiyesi ve eczanede sorulan soru."),
 Q("Which phrase means “... var / ... oldum (rahatsızlığı bildirirken)”?","I've got a ...",["Take it twice a day.","Come back if you don't feel better."],"'I've got a ...' hastalığı bildirir; diğerleri doktorun talimatları."),
 Q(N("A: What's wrong? B: I've got a terrible headache."),
   'My head hurts very badly at the moment.',
   ['I have been given a very bad piece of news.', 'I am worried that I may get a bad headache.', 'I have a friend who is a very difficult person.'],
   "'I've got a ...' burada bir rahatsızlığı olduğunu söyler; 'headache' mecazi 'baş belası' anlamında değildir.")]
QX["I feel dizzy."]=[
 Q("A friend says you look very pale. You feel as if the room is spinning. What could you say?","Not really. I feel dizzy and a bit sick.",["Not really. It's nothing serious.","Not really. Take it twice a day."],"Baş dönmesini 'I feel dizzy.' anlatır; diğerleri doktor cümleleri."),
 Q("Which phrase means “Başım dönüyor.”?","I feel dizzy.",["It's nothing serious.","I think I've caught a cold."],"'I feel dizzy.' baş dönmesidir; diğerleri teselli ve üşütme."),
 Q(N('“Can I sit down? I feel dizzy.”'),
   'I feel as if things are going round.',
   ['I feel very silly about what I did.', 'I feel hungry and need something to eat.', 'I feel so tired that I could fall asleep.'],
   "'dizzy' başı dönen demektir; yorgun ya da aç değildir.")]
QX["It hurts when I ..."]=[
 Q("The doctor asks if anything makes your chest pain worse. You notice it when you breathe in deeply. What could you say?","Yes, it hurts when I breathe in deeply.",["Yes, I've had it for three days.","Yes, you should rest more."],"Ağrıyı neyin tetiklediğini 'It hurts when I ...' söyler; diğerleri süre ve tavsiye."),
 Q("Which phrase means “... yaptığımda acıyor”?","It hurts when I ...",["How long have you had ...?","You should ..."],"'It hurts when I ...' ağrının nedenini söyler; diğerleri doktorun soru ve tavsiyesi."),
 Q(N('“It hurts when I bend my arm.”'),
   'Moving my arm that way is painful.',
   ['I hurt other people when I move my arm.', 'My arm is too weak for me to move it.', 'I feel a little shy about moving my arm.'],
   "'It hurts when I ...' ağrının ne zaman olduğunu söyler; hareket edememek değildir.")]
QX["I've had it for ..."]=[
 Q("The doctor asks, “How long have you had the cough?” You started coughing about a week ago. What could you say?","I've had it for about a week.",["It hurts when I cough.","It's nothing serious."],"Süreyi 'I've had it for ...' bildirir; diğerleri soruya cevap değil."),
 Q("Which phrase means “... süredir böyle”?","I've had it for ...",["It hurts when I ...","I feel dizzy."],"'I've had it for ...' süreyi bildirir; diğerleri ağrının nedeni ve baş dönmesi."),
 Q(N("A: Is the cough new? B: No, I've had it for two weeks."),
   'It began two weeks ago and is still here.',
   ['It stopped about two weeks ago.', 'I will probably have it for two more weeks.', 'I had it once, for two weeks, a long time ago.'],
   "'I've had it for' hâlâ süren bir durumu anlatır; bitmiş geçmiş değildir.")]
QX["I think I've caught a cold."]=[
 Q("A colleague asks why you keep sneezing. It started after you got wet in the rain. What could you say?","I think I've caught a cold after the rain.",["It's nothing serious, thank you.","Take it twice a day, please."],"Üşütmeyi 'I think I've caught a cold.' anlatır; diğerleri doktorun sözleri."),
 Q("Which phrase means “Sanırım üşütmüşüm.”?","I think I've caught a cold.",["I feel dizzy.","Does it have any side effects?"],"'I think I've caught a cold.' üşütmeyi anlatır; diğerleri baş dönmesi ve yan etki sorusu."),
 Q(N("“I won't kiss you. I think I've caught a cold.”"),
   'I am probably getting ill with a cough and sneezes.',
   ['I believe that I am starting to feel rather cold in here.', 'I have probably taken hold of something very cold.', 'I am certain that a doctor gave me this illness.'],
   "'catch a cold' üşütmek, nezle olmak demektir; soğuk hissetmek ya da bir şey yakalamak değildir.")]
QX["How long have you had ...?"]=[
 Q("You are the doctor. Your patient has been coughing a lot during the visit. What could you ask?","How long have you had this cough?",["Do you have anything for this cough?","Is it safe to take with this cough?"],"Doktor süreyi 'How long have you had ...?' sorar; diğerleri eczanede sorulan sorular."),
 Q("Which phrase means “... ne zamandır var?”?","How long have you had ...?",["It's nothing serious.","Take it twice a day."],"'How long have you had ...?' süreyi sorar; diğerleri teselli ve ilaç talimatı."),
 Q(N('A: My back is bad. B: How long have you had this pain?'),
   'When did this problem first start?',
   ['How long is the part that hurts you?', 'How many times have you had this before?', 'How soon do you think that it will stop?'],
   "'How long have you had ...?' süreyi sorar; boyutu ya da sıklığı değil.")]
QX["You should ..."]=[
 Q("A patient tells the doctor she feels weak all the time. What could the doctor say?","You should rest more and eat well.",["I've got a terrible headache.","Do I need a prescription?"],"Doktorun tavsiyesi 'You should ...'; diğerleri hastanın cümleleri."),
 Q("Which phrase means “... yapmalısınız”?","You should ...",["I've got a ...","Do I need a prescription?"],"'You should ...' tavsiye verir; diğerleri rahatsızlık bildirir ve soru sorar."),
 Q(N('“You should drink plenty of water while you have a fever.”'),
   'It would be a good idea for you to do this.',
   ['It is against the rules for you not to do this.', 'You are probably drinking a lot of water already.', "You may do this if you want, but it won't help."],
   "'You should' tavsiyedir; 'must' kadar güçlü bir zorunluluk ya da tahmin değildir.")]
QX["Take it twice a day."]=[
 Q("You are the pharmacist. A customer asks how often to take the syrup. What could you say?","Take it twice a day after meals.",["It hurts when I take it.","I've had it for two days."],"İlaç dozunu 'Take it twice a day.' bildirir; diğerleri hastanın cümleleri."),
 Q("Which phrase means “Günde iki kez alın.”?","Take it twice a day.",["Do I need a prescription?","It's nothing serious."],"Dozu bildirir; diğerleri hastanın sorusu ve teselli."),
 Q(N("“Here's your medicine. Take it twice a day.”"),
   'Use it two times every day.',
   ['Use it every two days from now.', 'Use two of them once each day.', 'Carry it with you two times a day.'],
   "'twice a day' günde iki kez demektir; iki günde bir ya da iki tablet değildir. 'take' burada ilaç içmektir.")]
QX["Come back if you don't feel better."]=[
 Q("The doctor has finished the check-up and gave the patient medicine. She wants him to return if there's no improvement. What could she say?","Yes. Come back if you don't feel better.",["Yes. It hurts when I breathe.","Yes. I feel dizzy and sick."],"Doktor kontrol önerir; diğerleri hastanın şikâyetleri."),
 Q("Which phrase means “İyileşmezseniz tekrar gelin.”?","Come back if you don't feel better.",["Take it twice a day.","Does it have any side effects?"],"İyileşmezse tekrar gelmeyi söyler; diğerleri doz ve yan etki sorusu."),
 Q(N("“Use this cream, and come back if you don't feel better.”"),
   'Visit me again only if you are still unwell.',
   ['You must visit me again, however you feel.', 'Do not return unless you start to feel well.', "Give the cream back if you don't like how it feels."],
   'Kalıp koşullu bir davettir: sadece iyileşmezsen gel. Kremi iade etmek değil.')]
QX["It's nothing serious."]=[
 Q("A patient anxiously asks the doctor, “Am I seriously ill?” It's only a mild cold. What could the doctor say?","No. It's nothing serious.",["No. It hurts when I cough.","No. I think I've caught a cold."],"Doktor 'It's nothing serious.' diyerek rahatlatır; diğerleri hastanın cümleleri."),
 Q("Which phrase means “Ciddi bir şey değil.”?","It's nothing serious.",["It hurts when I ...","I've had it for ..."],"Ciddi olmadığını söyler; diğerleri ağrının nedeni ve süre."),
 Q(N("A: Is my ankle broken? B: No, it's nothing serious."),
   "You don't need to worry about it.",
   ['There is nothing at all wrong with it.', 'It is quite bad, so you should worry.', 'I am only joking about your ankle.'],
   "'nothing serious' ciddi değil demektir; hiçbir şey yok ya da şaka anlamında değildir.")]
QX["Do you have anything for ...?"]=[
 Q("At the pharmacy you ask for something to relieve your cough. What could you say?","I have a bad cough. Do you have anything for it?",["I have a bad cough. How long have you had it?","I have a bad cough. You should rest."],"Eczanede ilaç ararken 'Do you have anything for ...?'; diğerleri doktorun cümleleri."),
 Q("Which phrase means “... için bir şeyiniz var mı?”?","Do you have anything for ...?",["Is it safe to take with ...?","Come back if you don't feel better."],"'Do you have anything for ...?' ilaç ister; diğerleri güvenlik sorusu ve doktor talimatı."),
 Q(N('“Excuse me, do you have anything for a sore throat?”'),
   'Can you sell me something to help with this?',
   ['Do you have a sore throat like me today?', 'Have you got anything that you want to give away?', 'Do you know what gave me this sore throat?'],
   "Eczanede 'anything for ...' 'şuna iyi gelecek bir şey' demektir; karşıdakinin boğazını sormaz.")]
QX["Do I need a prescription?"]=[
 Q("A pharmacist hands you quite strong tablets. You wonder if you can buy them without a doctor's paper. What could you ask?","These look strong. Do I need a prescription?",["These look strong. You should take them twice a day.","These look strong. It's nothing serious."],"Reçete sorusunu 'Do I need a prescription?' sorar; diğerleri başkasının cümleleri."),
 Q("Which phrase means “Reçete gerekiyor mu?”?","Do I need a prescription?",["Is it safe to take with ...?","Does it have any side effects?"],"'Do I need a prescription?' reçete sorar; diğerleri güvenlik ve yan etki sorusu."),
 Q(N('“These eye drops look strong. Do I need a prescription?”'),
   'Must a doctor write a note before I can buy them?',
   ['Should I read the instructions before using them?', 'Do I need to get a description of how they look?', 'Is it necessary for me to use them at all?'],
   "'prescription' doktor reçetesidir; kullanım talimatı ya da 'description' değildir.")]
QX["Is it safe to take with ...?"]=[
 Q("A pharmacist recommends a syrup, but you already take antibiotics and worry about mixing them. What could you ask?","I'm already taking antibiotics. Is it safe to take with them?",["I'm already taking antibiotics. Do I need a prescription for it?","I'm already taking antibiotics. Does it hurt when I cough?"],"İlaç etkileşimini 'Is it safe to take with ...?' sorar; diğerleri aynı kaygıyı sormuyor."),
 Q("Which phrase means “... ile birlikte almak güvenli mi?”?","Is it safe to take with ...?",["Do I need a prescription?","Come back if you don't feel better."],"İki ilacın birlikte alınmasını sorar; diğerleri reçete ve kontrol."),
 Q(N("“I'm on heart medicine. Is it safe to take with these tablets?”"),
   'Could using the two together harm me?',
   ['Can I carry both of them when I travel?', 'Should I keep the two in a safe place?', 'Will these tablets work instead of my medicine?'],
   "'take with' burada iki ilacı birlikte kullanmaktır; taşımak ya da yerine kullanmak değildir.")]
QX["Does it have any side effects?"]=[
 Q("The pharmacist says to take one tablet before bed. You have to drive tomorrow and want to know about risks. What could you ask?","Does it have any side effects? I have to drive tomorrow.",["Do I need a prescription? I have to drive tomorrow.","How long have you had it? I have to drive tomorrow."],"Riskleri 'Does it have any side effects?' sorar; diğerleri aynı kaygıyı sormaz."),
 Q("Which phrase means “Yan etkisi var mı?”?","Does it have any side effects?",["Do I need a prescription?","Take it twice a day."],"Yan etkiyi sorar; diğerleri reçete sorusu ve doz."),
 Q(N('“Before I buy this, does it have any side effects?”'),
   'Can it cause other, unwanted problems?',
   ['Can it also help with other problems?', 'Does it only work on one side of the body?', 'How long does it take before it starts to work?'],
   "'side effects' yan etkilerdir; vücudun yanı ya da ek fayda değildir.")]
