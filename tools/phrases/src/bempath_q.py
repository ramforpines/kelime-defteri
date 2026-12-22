# Elle yazılmış sorular: Teselli ve empati
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
QX={
"I know how you feel.":[
 Q("Your friend says she misses her hometown badly. You also moved away once and felt the same. You want to show you understand her feelings. What could you say?","I know how you feel. I missed home, too.",["I know the way there. Let's go home, then.","I know how it works. Press the red button."],"I know how you feel = ne hissettiğini anlıyorum (empati). Diğerleri 'bilmek'in başka anlamlarını kullanır."),
 Q("Which phrase means “Ne hissettiğini anlıyorum.”?","I know how you feel.",["Things will get better, I promise.","What you need is ...","Why not give it a try?"],"I know how you feel = empati kurar; diğerleri söz verme, öneri vermedir."),
 Q(N('A: I failed my driving test again. B: I know how you feel.'),
   'I understand, as I have felt something like it.',
   ['I know what it is like to touch something like that.', 'I would like you to tell me how you are feeling.', 'I knew already that you were going to fail.'],
   "'I know how you feel' duygudaşlık bildirir; 'feel' burada dokunmak değildir."),
],
"That must be really hard for you.":[
 Q("A classmate tells you she works nights and studies in the day. You want to show sympathy for her situation. What could you say?","That must be really hard for you. How do you cope?",["That must be really easy for you. How do you cope?","That must be really funny for you. How do you cope?"],"That must be really hard for you = zor durumu anlamak. Diğerleri durumla çelişir."),
 Q("Which phrase means “Bu senin için gerçekten zor olmalı.”?","That must be really hard for you.",["It's perfectly natural to feel that way.","Don't be too hard on yourself.","It's worth trying."],"That must be really hard for you = durumun zorluğunu kabul etmek."),
 Q(N('A: My dog died last week. B: That must be really hard for you.'),
   'I can imagine that this is very painful for you.',
   ['You are required to be strong at a time like this.', 'You must find it difficult to get another dog.', 'I think you should work really hard to forget it.'],
   "Buradaki 'must' zorunluluk değil, güçlü tahmindir: '... olmalı'."),
],
"It's perfectly natural to feel that way.":[
 Q("Your friend is worried because she cried on her first day abroad. You want to tell her it's a normal reaction. What could you say?","It's perfectly natural to feel that way. Most people do.",["It's perfectly natural to feel that way. Please stop it now.","It's perfectly natural to feel that way. I can't understand you."],"perfectly natural = çok doğal; kişiyi rahatlatır. Diğerleri tersine suçlar."),
 Q("Which phrase means “Böyle hissetmen çok doğal.”?","It's perfectly natural to feel that way.",["It took me a while to get used to ...","I remember feeling ...","It might help to ..."],"It's perfectly natural to feel that way = duyguyu normalleştirir."),
 Q(N("A: I was so scared before the operation. B: It's perfectly natural to feel that way."),
   "Most people would feel the same, so it's fine.",
   ['It is perfect that you were able to feel so much.', 'It is good to spend time in nature when scared.', 'It is a little unusual for someone to feel like that.'],
   "'natural' burada 'normal, doğal' demektir; doğayla ilgisi yoktur."),
],
"Don't be too hard on yourself.":[
 Q("Your friend failed her driving test and keeps blaming herself. What could you say?","Don't be too hard on yourself. Everyone fails sometimes.",["Don't be too hard on yourself. You never study at all.","Don't be too hard on yourself. It was entirely your fault."],"Don't be too hard on yourself = kendini fazla eleştirme. Diğerleri suçlar."),
 Q("Which phrase means “Kendine fazla yüklenme.”?","Don't be too hard on yourself.",["That must be really hard for you.","It's worth trying.","Try to see it as ..."],"Don't be too hard on yourself = kendini suçlamamayı önerir."),
 Q(N("A: I forgot Mum's birthday. I'm a terrible son. B: Don't be too hard on yourself."),
   "Please don't blame yourself so much.",
   ["Please don't be so strict with your mum.", "Please don't make this so difficult for me.", 'You should be tougher and not cry about it.'],
   "'be hard on yourself' kendine yüklenmek demektir; sert ya da dayanıklı olmak değildir."),
],
"What you need is ...":[
 Q("Your friend is exhausted after studying all night. You think the best solution is rest. What could you say?","What you need is a long nap and some fresh air.",["What I need is a long nap and some fresh air.","What you did was a long nap and some fresh air."],"What you need is = sana gereken şey; öneri verir. Diğerleri kişi veya zaman yanlış."),
 Q("Which phrase means “İhtiyacın olan şey ...”?","What you need is ...",["I remember feeling ...","Thank you for sharing this.","Things will get better, I promise."],"What you need is ... = doğrudan öneri verir."),
 Q(N("A: I've had a really stressful month. B: What you need is a weekend by the sea."),
   'I think a short trip to the coast would help you.',
   ['You are asking for money for a weekend by the sea.', 'You are required to go to the sea this weekend.', 'Tell me what you need for a weekend by the sea.'],
   "'What you need is' içten bir tavsiyedir; zorunluluk ya da soru değildir."),
],
"Have you tried ...?":[
 Q("Your friend says she can't make friends in her new city. You suggest one possible action: going to a language club. What could you say?","Have you tried going to a language club?",["Have you gone to a language club yet, you lazy person?","Did you cry in a language club last week?"],"Have you tried ...? = nazik öneri sorusu. Diğerleri suçlayıcı veya alakasız."),
 Q("Which phrase means “... denedin mi?”?","Have you tried ...?",["Why not give it a try?","It's worth trying.","If I were you, I would try to ..."],"Have you tried ...? = geçmişte denedi mi diye sorar; 'Why not give it a try?' ise teşvik eder."),
 Q(N('A: My neck always aches. B: Have you tried a different pillow?'),
   'You could test another one and see if it helps.',
   ['Did you buy a new pillow at some time last year?', 'You must change your pillow before tonight.', 'Did you find it hard to choose your new pillow?'],
   "'Have you tried ...?' soru biçiminde bir öneridir; asıl amacı geçmişi öğrenmek değildir."),
],
"It might help to ...":[
 Q("Your friend gets upset every time he checks social media. You think leaving it for a while could help. What could you say?","It might help to switch off your phone for a few hours.",["It might help to be very upset with your phone for hours.","It might hurt to switch off your phone for a few hours."],"It might help to + fiil = yumuşak öneri. Diğerleri uymaz."),
 Q("Which phrase means “... -mek yardımcı olabilir”?","It might help to ...",["I'd recommend it to anyone who ...","I couldn't agree more.","It's worth trying."],"It might help to ... = nazik, belirsiz öneri."),
 Q(N('A: I keep arguing with my flatmate. B: It might help to make a list of house rules.'),
   'One thing that could improve this is writing rules.',
   ['You will need help from someone else to write a list.', 'Writing rules is certain to solve your problem.', 'Your flatmate might help you to write the rules.'],
   "'It might help to' temkinli bir öneridir; kesin çözüm ya da yardım isteme değildir."),
],
"Try to see it as ...":[
 Q("Your friend lost a match and feels it was a disaster. You want him to treat it as a lesson for the future. What could you say?","Try to see it as a chance to improve.",["Try to see it as a bridge in the park.","Try to see it as late as possible."],"Try to see it as ... = bakış açısını değiştirmek. Diğerleri anlamsız."),
 Q("Which phrase means “Bunu ... olarak görmeye çalış”?","Try to see it as ...",["It's worth trying.","Have you tried ...?","If I were you, I would try to ..."],"Try to see it as ... = olaya farklı bir gözle bakmayı önerir."),
 Q(N('A: They gave the job to someone else. B: Try to see it as a chance to find something better.'),
   'Look at this in a more positive way.',
   ['Try to meet them and look at the job.', 'Try to find out why they did not pick you.', 'Pretend that you never wanted to have it.'],
   "'see it as' 'öyle değerlendir' demektir; gözle görmek ya da neden araştırmak değildir."),
],
"It's worth trying.":[
 Q("Your friend wonders whether to ask the manager for a day off. She will not lose anything by asking. What could you say?","It's worth trying. The worst he can say is no.",["It's worth trying. You'll lose everything if you ask.","It's worth trying. Nobody has ever asked him."],"It's worth trying = denemeye değer; cesaretlendirir. Diğeri caydırır."),
 Q("Which phrase means “Denemeye değer.”?","It's worth trying.",["It might help to ...","Have you tried ...?","Things will get better, I promise."],"It's worth trying = bir şeyin denenmesi gerektiğini söyler."),
 Q(N("A: Do you think they'd let me pay later? B: I'm not sure, but it's worth trying."),
   'You may as well ask, because it could work.',
   ['It costs money to try, but it has some value.', 'It is certain to work if you ask them nicely.', 'It is not really a good idea to ask them that.'],
   "'worth trying' 'denemeye değer' demektir; para değeri ya da başarı garantisi değildir."),
],
"Why not give it a try?":[
 Q("Your friend says she's curious about the school choir but she's too shy to join. You want to encourage her. What could you say?","Why not give it a try? You might love it.",["Why not give it up? You might love it.","Why not give it back? You might love it."],"Why not give it a try? = bir deneyelim önerisi. Diğerlerinde fiil yanlış."),
 Q("Which phrase means “Neden bir deneme yapmıyorsun?”?","Why not give it a try?",["I know how you feel.","Don't be too hard on yourself.","That must be really hard for you."],"Why not give it a try? = denemeye teşvik eder."),
 Q(N("A: I've never done yoga. B: Why not give it a try?"),
   'I think you should try it and see.',
   ["Tell me the reason why you won't try it.", "Why don't you give me your yoga things?", 'It would be better not to try it at all.'],
   "'Why not ...?' teşvik edici bir öneridir; neden açıklaması istemez."),
],
"I went through the same thing.":[
 Q("Your friend says she failed her first big exam. You failed one too when you were a student. You want to tell her about your own past. What could you say?","I went through the same thing when I was a student.",["I went through the same door when I was a student.","I went through the same city when I was a student."],"I went through the same thing = aynı zor durumu yaşadım. Diğerleri fiziksel gezi anlatır."),
 Q("Which phrase means “Ben de aynı şeyi yaşadım.”?","I went through the same thing.",["What you need is ...","It might help to ...","Try to see it as ..."],"I went through the same thing = kendi deneyimini paylaşır."),
 Q(N('A: My parents have just split up. B: I went through the same thing at your age.'),
   'I have also had this experience in my life.',
   ['I walked through that very place as a child.', 'I looked at the same papers when I was young.', 'I watched this happen to a friend of mine once.'],
   "'go through' 'yaşamak, başından geçmek' demektir; içinden yürümek ya da incelemek değildir."),
],
"It took me a while to get used to ...":[
 Q("A newcomer says the food here seems strange. You felt the same at first, but now you like it. What could you say?","It took me a while to get used to the food, too.",["It took me a while to use the food, too.","It took me a while to get used the food, too, honestly."],"It took me a while to get used to = alışmam zaman aldı. Diğer biri dilbilgisel ve anlamca uymaz."),
 Q("Which phrase means “Alışmam biraz zaman aldı.”?","It took me a while to get used to ...",["I remember feeling ...","I went through the same thing.","Things will get better, I promise."],"It took me a while to get used to ... = alışma sürecini anlatır."),
 Q(N('“It took me a while to get used to driving on the left.”'),
   'At first it felt strange, but in time it became normal.',
   ["I used to drive on the left, but I don't do it now.", 'It took me a short walk to get to the car on the left.', 'I learned it at once and never had any trouble with it.'],
   "'get used to' alışmaktır; 'used to do' (eskiden yapardım) ile karıştırmayın."),
],
"I remember feeling ...":[
 Q("A new student says she felt lost on her first day. You want to tell her that you remember a similar feeling. What could you say?","I remember feeling lost, too, on my first day.",["I remember to feel lost, too, on my first day.","I remember feel lost, too, on my first day."],"I remember feeling + sıfat = hissi hatırlıyorum. Diğerleri kalıbı bozar."),
 Q("Which phrase means “... hissettiğimi hatırlıyorum”?","I remember feeling ...",["It took me a while to get used to ...","I know how you feel.","I went through the same thing."],"I remember feeling ... = geçmiş duyguyu paylaşır."),
 Q(N('“I remember feeling completely lost in my first week at university.”'),
   'I can still recall being very unsure back then.',
   ['I will not forget to feel unsure in my first week.', 'I reminded somebody that they looked unsure.', 'I still feel very unsure at university these days.'],
   "'I remember feeling' geçmiş bir duyguyu hatırlamaktır; 'feel' hâlâ sürdüğünü göstermez."),
],
"If I were you, I would try to ...":[
 Q("Your friend wants to improve her speaking. You give a polite suggestion about what you would do in her place. What could you say?","If I were you, I would try to speak more in class.",["If I was you, I would try to speak more in class.","If I were you, I would be trying with speak more in class."],"If I were you, I would ... = senin yerinde olsam ... Diğerleri bozuk yapı."),
 Q("Which phrase means “Ben olsam ... denerdim”?","If I were you, I would try to ...",["Have you tried ...?","Why not give it a try?","It's worth trying."],"If I were you, I would try to ... = kendi önerisini söylemek."),
 Q(N('A: My boss never listens to me. B: If I were you, I would try to talk to him alone.'),
   'My advice is to speak to him in private.',
   ['I will speak to him in private for you.', 'I spoke to him in private when I had your job.', 'I wish I could be you and talk to him alone.'],
   "'If I were you' tavsiye kalıbıdır; konuşan bunu kendisi yapacağını söylemez."),
],
"Things will get better, I promise.":[
 Q("A friend is in tears about a hard year. You believe she will feel better soon. What could you say to comfort her?","Things will get better, I promise.",["Things will get worse, I promise.","Things will get lost, I promise."],"Things will get better, I promise = rahatlatıcı söz. Diğerleri anlamsız."),
 Q("Which phrase means “İşler düzelecek, söz veriyorum.”?","Things will get better, I promise.",["It's perfectly natural to feel that way.","I remember feeling ...","What you need is ..."],"Things will get better, I promise = gelecekte düzeleceğini söyler."),
 Q(N("A: I can't stop worrying about money. B: Things will get better, I promise."),
   'I really believe your situation will improve.',
   ['I will give you better things very soon.', 'Your things are already much better now.', 'I will make you a promise if things get any better.'],
   'Kalıp umut ve teselli verir; gerçek bir nesne ya da para vaadi değildir.'),
],
}

# Düzeltmeler
QX["It took me a while to get used to ..."][0]=Q("A newcomer says the food here seems strange. You felt the same at first, but now you like it. What could you say?","It took me a while to get used to the food, too.",["It took me a while to apologise for the food, too.","It took me a while to complain about the food, too."],"get used to = alışmak; yeni ortamdan söz ederken kullanılır. Diğerleri anlamca uymaz.")
QX["I remember feeling ..."][0]=Q("A new student says she felt lost on her first day. You want to say that you remember a similar feeling from your own past. What could you say?","I remember feeling lost on my first day, too.",["I remember you feeling lost on my first day, too.","I remember being lost on a map at school, too."],"I remember feeling + sıfat = geçmişteki kendi hissini paylaşmak. Diğerleri başka kişi/anlam taşır.")
QX["I remember feeling ..."][0]["w"]=["I'm sure you will feel lost on your first day.","I think feeling lost is a bad habit for you."]
QX["If I were you, I would try to ..."][0]=Q("Your friend wants to improve her speaking. You give a polite suggestion about what you would do in her place. What could you say?","If I were you, I would try to speak more in class.",["If you were me, I would try to speak more in class.","If I were you, I would not try to speak at all."],"If I were you, ... = senin yerinde olsam; öneri. Diğerleri kişi yanlış ya da öneriyle çelişir.")
