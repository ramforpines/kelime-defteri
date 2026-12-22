# Elle yazılmış kalıp soruları. f1: durum->kalıp, f2: Türkçe->kalıp, f4: doğru kullanım.
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
def S(q,c,w,e):return {'q':q+' What could you say?','c':c,'w':w,'e':e}
def M(tr,c,w,e):return {'q':'Which phrase means “%s”?'%tr,'c':c,'w':w,'e':e}
def U(k,c,w,e):return {'q':'Which sentence uses “%s” correctly?'%k.replace(' ...','').replace('...','').strip(),'c':c,'w':w,'e':e}
QX={}
QX.update({
"Sorry, I didn't catch ...":[
 S("A waiter tells you the dish of the day, but the music is so loud that you could not hear him.","Sorry, I didn't catch the name of the dish.",["Do you mean that it's the dish of the day?","What exactly do you mean by the dish of the day?"],"Duyamadığını 'I didn't catch' ile söylersin; diğerleri anlamı doğrulama ya da açıklama isteme."),
 M("Pardon, ... -i duyamadım","Sorry, I didn't catch ...",["Just to be clear, ...","What exactly do you mean by ..."],"'didn't catch' duyamamaktır; diğerleri anlaşılırlık ve anlam sorma."),
 Q(N("Sorry, I didn't catch your name."),
   "I couldn't hear it, so please say it again.",
   ["I didn't hold something that you threw to me.", "I've forgotten it because we met long ago."],
   "'catch' burada duyup anlamaktır; 'yakalamak' anlamı tuzaktır.")],
"Could you repeat ...":[
 S("The phone line is bad. The speaker has just said an address, and you want to hear it again.","Could you repeat the address, please?",["Could you be more specific about the address?","Could you give me an example of an address?"],"Tekrar istemek için 'repeat'; diğerleri ayrıntı ve örnek ister."),
 M("... -i tekrar eder misiniz?","Could you repeat ...",["Do you mean that ...","Can you be more specific about ..."],"'repeat' tekrar etmektir; diğerleri doğrulama ve ayrıntı isteme."),
 Q(N('The line is bad. Could you repeat the last number?'),
   'Please say that number once more.',
   ['Please call that number once more.', 'Please send that number in writing.'],
   "'repeat' tekrar söylemektir; yeniden aramak ya da yazmak değildir.")],
"I'm afraid I didn't quite hear ...":[
 S("At a formal conference, a panel member asks you a question, but the microphone was faulty.","I'm afraid I didn't quite hear the question.",["If I understand correctly, the question is about money.","Could you give me an example of the question?"],"Resmî ortamda duyamadığını 'I'm afraid I didn't quite hear' ile söylersin; diğerleri duymuşsan sorulur."),
 M("Maalesef ... -i tam duyamadım","I'm afraid I didn't quite hear ...",["If I understand correctly, ...","Could you give me an example of ..."],"'didn't quite hear' tam duyamamak; diğerleri doğrulama ve örnek."),
 Q(N("I'm afraid I didn't quite hear what you said about the price."),
   'I missed part of it, so please tell me again.',
   ["I'm scared of what you said about the price.", "I heard it, but I don't agree with it."],
   "'I'm afraid' burada korku değil, kibar 'maalesef'tir.")],
"Could you speak a little more ...":[
 S("Your teacher is speaking very fast, and you cannot follow her.","Could you speak a little more slowly?",["Could you speak a little more loudly?","Could you speak a little more quietly?"],"Sorun hız; yavaş konuşmasını 'more slowly' ile istersin. 'Loudly' ve 'quietly' ses seviyesidir."),
 M("Biraz daha ... konuşabilir misiniz?","Could you speak a little more ...",["So what you're saying is ...","Could you repeat ..."],"Bu kalıp konuşma tarzı (yavaş, yüksek sesli) ister; diğerleri doğrulama ve tekrar."),
 Q(N("It's noisy here. Could you speak a little more slowly?"),
   "Please don't talk so fast.",
   ["Please don't talk so much.", "Please don't talk so loudly."],
   "'slowly' hız ile ilgilidir; miktar ya da ses yüksekliği değil.")],
"I missed the part about ...":[
 S("You looked at your phone while your friend summarised a meeting. You didn't hear the part about the price.","Sorry, I missed the part about the price.",["Just to be clear, the part about the price was long.","Could you give me an example of the part about price?"],"Kaçırdığın kısmı 'I missed the part about' ile söylersin; diğerleri alakasız."),
 M("... kısmını kaçırdım","I missed the part about ...",["Am I right in thinking that ...","Could you explain what you mean by ..."],"'missed the part' kaçırmak; diğerleri doğrulama ve açıklama isteme."),
 Q(N('I joined the call late and I missed the part about the deadline.'),
   "I didn't hear that bit, so can you tell me?",
   ['I feel sad that we no longer have a deadline.', 'I failed to finish my work before the deadline.'],
   "'miss' burada kaçırmak/duymamaktır; özlemek ya da süreyi kaçırmak değil.")],
"So what you're saying is ...":[
 S("Your boss says the contract will arrive on Friday and that you can't start before that. You heard everything, and you want to check your summary.","So what you're saying is that we have to wait until Friday?",["Could you repeat that we have to wait until Friday?","Could you speak a little more slowly about Friday?"],"Anladığını doğrulamak için 'So what you're saying is'; diğerleri tekrar ya da yavaş konuşma ister."),
 M("Yani demek istediğin ...","So what you're saying is ...",["Sorry, I didn't catch ...","Could you repeat ..."],"Bu kalıp karşındakinin sözünü özetleyerek doğrular; diğerleri duyamama ve tekrar isteme."),
 Q(N("So what you're saying is that we need more time."),
   "I want to check that I've got your point.",
   ['I want to tell you that you are wrong.', 'I want to add a new idea of my own.'],
   'Kalıp anladığını doğrulatmak için özetler; itiraz ya da yeni fikir değildir.')],
"Do you mean that ...":[
 S("Your friend says he called the doctor five times and nobody answered. You want to check your guess that the doctor is on holiday.","Do you mean that the doctor is on holiday?",["I missed the part about the doctor being on holiday.","I'm afraid I didn't quite hear the doctor on holiday."],"Tahminini sormak için 'Do you mean that'; diğerleri duyamama ve kaçırma."),
 M("... demek mi istiyorsun?","Do you mean that ...",["I missed the part about ...","I'm afraid I didn't quite hear ..."],"'Do you mean that' anlamı doğrular; diğerleri duyamamaktır."),
 Q(N('Do you mean that the office is closing?'),
   "Is that really what you're telling me?",
   ['Do you want the office to close?', 'Are you being unkind about the office?'],
   "'Do you mean that' anlamı doğrulatır; 'mean' (kaba) ya da 'istemek' anlamında değil.")],
"If I understand correctly, ...":[
 S("In a formal meeting, the director explains the new plan. You want to check the last point politely.","If I understand correctly, the project will start in May.",["I'm not sure I understand why the project will start in May.","Could you give me an example of a project start in May?"],"Anladığını resmî biçimde doğrulamak için 'If I understand correctly'; diğerleri neden ya da örnek ister."),
 M("Doğru anladıysam, ...","If I understand correctly, ...",["Could you speak a little more ...","What exactly do you mean by ..."],"Doğrulama kalıbı; diğerleri yavaş konuşma ve anlam sorma."),
 Q(N('If I understand correctly, the class starts at nine, not ten.'),
   "Please tell me if I've got the time right.",
   ["I'm sure you gave me the wrong time.", "I can't understand anything about the time."],
   'Kalıp teyit ister; anlamadığını ya da karşıdakinin yanlış olduğunu söylemez.')],
"Just to be clear, ...":[
 S("You and a colleague agreed on a task. To avoid mistakes, you state exactly who does what.","Just to be clear, you call the client and I write the report.",["Could you give me an example of who calls the client?","Can you be more specific about who writes the report?"],"Netleştirmek için 'Just to be clear'; diğerleri ek ayrıntı ister."),
 M("Anlaşılır olsun diye, ...","Just to be clear, ...",["Can you be more specific about ...","Sorry, I didn't catch ..."],"Karışıklığı önlemek için net bir özet; diğerleri ayrıntı ve duyamama."),
 Q(N('Just to be clear, we pay after the trip, not before?'),
   "I want to make sure I've got this right.",
   ['I want you to be more honest with me.', 'I want to change when we pay for the trip.'],
   "'Just to be clear' teyit girişidir; 'clear' burada dürüstlük suçlaması değildir.")],
"Am I right in thinking that ...":[
 S("At a university office, you believe the deadline is 30 June. You want to check politely.","Am I right in thinking that the deadline is 30 June?",["I'm not sure I understand why the deadline is 30 June.","Could you explain what you mean by the deadline?"],"Varsayımı resmî biçimde doğrulamak için 'Am I right in thinking that'; diğerleri neden ya da açıklama ister."),
 M("... diye düşünmekte haklı mıyım?","Am I right in thinking that ...",["I'm not sure I understand why ...","Could you give me an example of ..."],"Bu kalıp varsayımı doğrulamak içindir; diğerleri neden ve örnek ister."),
 Q(N("Am I right in thinking that you've worked here before?"),
   'I believe you have, but is it true?',
   ['Do you agree that my idea is a good one?', 'Do I have the right to ask about your job?'],
   "Kalıp bir tahmini doğrulatır; 'right' burada 'hak' değil 'doğru'dur.")],
"Could you explain what you mean by ...":[
 S("Your manager says you must be 'proactive'. You heard the word clearly, but you don't know what it means in practice.","Could you explain what you mean by 'proactive'?",["I missed the part about 'proactive'.","I'm afraid I didn't quite hear 'proactive'."],"Anlamı sormak için 'explain what you mean by'; diğerleri duyamamak/kaçırmak."),
 M("... ile neyi kastettiğinizi açıklar mısınız?","Could you explain what you mean by ...",["Am I right in thinking that ...","I'm afraid I didn't quite hear ..."],"'explain what you mean' açıklama ister; diğerleri doğrulama ve duyamama."),
 Q(N('You said the plan is risky. Could you explain what you mean by risky?'),
   'Tell me what you have in mind with that word.',
   ['Tell me why you are being so unkind about it.', 'Tell me how to spell and say that word.'],
   "'what you mean by' kastı sorar; 'mean' kaba anlamında değil.")],
"What exactly do you mean by ...":[
 S("A landlord says the flat is in a 'quiet area'. You heard the word, but it is vague, and you want to know what he means.","What exactly do you mean by 'quiet'?",["Sorry, I didn't catch 'quiet'.","Could you repeat 'quiet'?"],"Vague bir kelimenin anlamını sormak için 'What exactly do you mean by'; diğerleri tekrar ister."),
 M("... ile tam olarak neyi kastediyorsun?","What exactly do you mean by ...",["Sorry, I didn't catch ...","Could you repeat ..."],"Anlamı sorar; diğerleri duyamama ve tekrar."),
 Q(N('You call the film "different". What exactly do you mean by that?'),
   'Say more precisely what you are trying to tell me.',
   ['Say again the exact sentence you have just used.', "Say that you're sorry for using that word."],
   "'exactly' net açıklama ister; aynen tekrar istemek değildir.")],
"Could you give me an example of ...":[
 S("Your teacher says, 'Write in formal language.' You don't see what that looks like.","Could you give me an example of formal language?",["I'm not sure I understand why formal language is needed.","Am I right in thinking that formal language is needed?"],"Örnek istemek için 'give me an example'; diğerleri neden ve doğrulama."),
 M("... ile ilgili bir örnek verir misiniz?","Could you give me an example of ...",["Just to be clear, ...","Sorry, I didn't catch ..."],"'example' örnektir; diğerleri netleştirme ve duyamama."),
 Q(N('"Healthy habits" is very general. Could you give me an example of one?'),
   'Name a particular case so I can understand.',
   ['Show me how to do all of them correctly.', 'Give me one of yours to keep for myself.'],
   "'give an example' örnek vermektir; bir şeyi teslim etmek değildir.")],
"Can you be more specific about ...":[
 S("A client says, 'I need it done in a few weeks.' You need an exact date.","Can you be more specific about the deadline?",["Could you repeat the deadline?","I missed the part about the deadline."],"Daha net bilgi için 'be more specific'; diğerleri tekrar ve kaçırma."),
 M("... konusunda daha net olabilir misiniz?","Can you be more specific about ...",["Am I right in thinking that ...","I'm afraid I didn't quite hear ..."],"'more specific' daha ayrıntılı demektir; diğerleri doğrulama ve duyamama."),
 Q(N('You say sales are a problem. Can you be more specific about that?'),
   "I'd like clearer details, please.",
   ["I'd like you to sound more certain.", "I'd like you to talk about something else."],
   "'specific' ayrıntılı ve belirli demektir; emin olmak ya da konu değiştirmek değil.")],
"I'm not sure I understand why ...":[
 S("Your gym card now costs double, and nobody told you. You want to know the reason.","I'm not sure I understand why the monthly fee doubled.",["Am I right in thinking that the monthly fee doubled?","Just to be clear, the monthly fee doubled."],"Nedenini anlamadığında 'I'm not sure I understand why'; diğerleri zaten bildiğin şeyi doğrular."),
 M("Neden ... olduğunu tam anlamadım","I'm not sure I understand why ...",["Could you speak a little more ...","Am I right in thinking that ..."],"Neden sorar; diğerleri konuşma tarzı ve doğrulama."),
 Q(N("I'm not sure I understand why the meeting was moved."),
   'Can you tell me the reason for the change?',
   ['I think moving it was a really bad idea.', "I didn't know the meeting had been moved."],
   'Kalıp kibarca sebep sorar; değişikliği biliyor, doğrudan eleştirmiyor.')],
})
