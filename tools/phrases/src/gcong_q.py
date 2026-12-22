# Elle yazılmış sorular: Tebrik ve iyi dilekler
def N(ctx):return ctx+' What does the speaker mean?'
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
QX={}
QX["Congratulations on ..."]=[
 Q("A friend has just told you she got the job she applied for. What could you say?","Congratulations on your new job!",["I hope you feel better soon!","Take care of yourself and rest."],"Bir başarıyı tebrik etmek için 'Congratulations on ...'; diğerleri hastaya söylenen sözler."),
 Q("Which phrase means “... için tebrikler”?","Congratulations on ...",["Good luck with ...","Have a lovely ..."],"'Congratulations on ...' bir başarıyı kutlar; diğerleri şans ve iyi dilek."),
 Q(N('Congratulations on your new job!'),
   "I'm happy about your good news.",
   ['I wish you luck in finding work.', "I'm sorry that you are changing work."],
   "'Congratulations on' gerçekleşmiş bir başarı içindir; henüz olmamış iş için 'Good luck' denir.")]
QX["Well done on ..."]=[
 Q("Your classmate tells you she passed a very hard exam. You want to praise her casually. What could you say?","Well done on passing! You worked so hard.",["Enjoy your exam! You worked so hard.","Take care of yourself! You worked so hard."],"Başarıyı samimi biçimde övmek için 'Well done on ...'; diğerleri bağlama uymuyor."),
 Q("Which phrase means “... konusunda aferin”?","Well done on ...",["Enjoy your ...","Take care of yourself ..."],"'Well done on ...' başarıyı över; diğerleri keyif ve sağlık dileği."),
 Q(N('Well done on passing your driving test!'),
   "You did a good job, and I'm pleased.",
   ['I hope you pass it when you take it.', "You drive well, so you needn't take it."],
   "'Well done' olmuş bir başarıyı över; iyi dilek ya da sürüş yorumu değildir.")]
QX["I'm so proud of you for ..."]=[
 Q("Your younger brother has just finished his first marathon. You want to say how proud you are. What could you say?","I'm so proud of you for finishing it.",["Good luck with finishing the marathon.","I hope you have a great trip."],"Gurur duymayı 'I'm so proud of you for ...' anlatır; diğerleri şans ve gezi dileği."),
 Q("Which phrase means “... için seninle gurur duyuyorum”?","I'm so proud of you for ...",["Best of luck for ...","Enjoy your ..."],"'I'm so proud of you for ...' gurur ifade eder; diğerleri şans ve keyif dileği."),
 Q(N("I'm so proud of you for telling the truth."),
   'I really admire what you did.',
   ["I'm very pleased with myself for it.", 'I think you are too pleased with yourself.'],
   "'proud of you' karşıdakini takdir eder; 'proud' burada kibirli demek değildir.")]
QX["I'm delighted to hear that ..."]=[
 Q("In a formal email, a colleague tells you that she won a national prize. You reply politely. What could you write?","I'm delighted to hear that you won.",["I hope you feel better soon.","Good luck with the final round."],"Resmî bir tonda sevinç bildirir; diğerleri hastaya dilek ve geleceğe dair şans dileği."),
 Q("Which phrase means “... -diğini duyduğuma çok sevindim”?","I'm delighted to hear that ...",["I hope you feel better ...","Good luck with ..."],"'I'm delighted to hear that ...' iyi bir haberden duyulan sevinci anlatır."),
 Q(N("I'm delighted to hear that you're getting married."),
   'That news makes me very happy.',
   ['That news surprises and worries me.', "I'm happy that I heard it before others."],
   "'delighted' çok sevinmektir; endişe ya da ilk duyma sevinci değil.")]
QX["You really deserve ..."]=[
 Q("A friend has just been promoted after years of hard work. You think it's completely fair. What could you say?","You really deserve this promotion.",["Good luck with your interview.","Enjoy your holiday."],"Hak edilmiş bir başarıyı 'You really deserve ...' vurgular; diğerleri başka işlevler."),
 Q("Which phrase means “... -i gerçekten hak ediyorsun”?","You really deserve ...",["Take care of yourself ...","Have a lovely ..."],"'You really deserve ...' hak edilmiş bir şeyi vurgular; diğerleri sağlık ve tatil dileği."),
 Q(N('You worked so hard. You really deserve this prize.'),
   'Your effort means you should have it.',
   ['You were very lucky to get it this time.', 'You really need to have it for your work.'],
   "'deserve' hak etmektir; şans ya da ihtiyaç değildir.")]
QX["Good luck with ..."]=[
 Q("Your friend says her job interview is tomorrow. You want to wish her well. What could you say?","Good luck with your interview tomorrow!",["Congratulations on your interview tomorrow!","Well done on your interview tomorrow!"],"Henüz yapılmamış bir şey için 'Good luck with ...'; diğerleri tebrik, bu da olmuş bir şey için."),
 Q("Which phrase means “... konusunda bol şans”?","Good luck with ...",["Congratulations on ...","I'm so proud of you for ..."],"'Good luck with ...' şans diler; diğerleri tebrik ve gurur."),
 Q(N("Your interview is at two, isn't it? Good luck with it!"),
   'I hope it goes well for you.',
   ["I'm sure you only need luck.", "I'm glad it went so well."],
   "'Good luck with' sonucu henüz belli olmayan iş için söylenir.")]
QX["Best of luck for ..."]=[
 Q("Your classmate has a final exam next week. You write her a short message. What could you say?","Best of luck for the final exam.",["Well done on the final exam.","I'm so proud of you for passing."],"Yaklaşan bir sınav için 'Best of luck for ...'; diğerleri sınavın geçildiğini varsayar."),
 Q("Which phrase means “... için bol şans”?","Best of luck for ...",["Well done on ...","Enjoy your ..."],"'Best of luck for ...' şans diler; diğerleri övgü ve keyif dileği."),
 Q(N('Best of luck for your exams next week.'),
   'I really hope you do well in them.',
   ["I think you'll need luck to pass them.", 'Well done for doing so well in them.'],
   "'Best of luck' sıcak bir iyi dilektir; yetersiz olduğunu ima etmez.")]
QX["I hope you feel better ..."]=[
 Q("A colleague has the flu and is working from home. You send her a message. What could you write?","Oh no, I hope you feel better soon.",["Congratulations on your new job.","Looking forward to celebrating with you."],"Hastaya iyileşme dileği için 'I hope you feel better ...'; diğerleri tebrik ve kutlama."),
 Q("Which phrase means “... daha iyi hissetmeni umuyorum”?","I hope you feel better ...",["You really deserve ...","Wishing you a wonderful ..."],"'I hope you feel better ...' geçmiş olsun anlamındadır; diğerleri hak etme ve güzel dilek."),
 Q(N("I heard you've had the flu. I hope you feel better soon."),
   'I wish you a quick recovery.',
   ['I hope you are less sad about work.', "I think you're well enough to come back."],
   "'feel better' burada iyileşmektir; işe dönme beklentisi bildirmez.")]
QX["Take care of yourself ..."]=[
 Q("Your friend says she has been working too much and feels tired. You are worried about her. What could you say?","Take care of yourself and get some rest.",["Well done on your hard work.","Congratulations on your long hours."],"Endişenizi 'Take care of yourself ...' dile getirir; diğerleri övgü ve tebrik, endişe değil."),
 Q("Which phrase means “Kendine iyi bak ...”?","Take care of yourself ...",["Congratulations on ...","Enjoy your ..."],"'Take care of yourself ...' sağlığına dikkat etmeyi söyler; diğerleri tebrik ve keyif."),
 Q(N('It was nice to see you. Take care of yourself!'),
   'Stay well until we meet again.',
   ["Be careful, because you're in danger.", 'Learn to do things without any help.'],
   "'Take care' sıcak bir vedadır; ciddi tehlike uyarısı değildir.")]
QX["I'm sure you will do brilliantly in ..."]=[
 Q("A friend is nervous about tomorrow's audition. You want to boost her confidence. What could you say?","Don't worry, I'm sure you will do brilliantly in it.",["Don't worry, well done on it.","Don't worry, I hope you feel better in it."],"Henüz yapılmamış bir şeyde başarı güveni için 'I'm sure you will do brilliantly in ...'; diğerleri uymuyor."),
 Q("Which phrase means “... -de harika yapacağından eminim”?","I'm sure you will do brilliantly in ...",["Looking forward to celebrating ...","I hope you feel better ..."],"Gelecekteki bir başarıya güven ifade eder; diğerleri kutlama ve geçmiş olsun."),
 Q(N("Don't worry about Friday. I'm sure you will do brilliantly in your interview."),
   "I believe you'll perform really well.",
   ["I'm certain you'll look very bright.", "I hope you'll manage just well enough."],
   "'do brilliantly' çok başarılı olmaktır; idare etmek ya da parlak görünmek değil.")]
QX["Wishing you a wonderful ..."]=[
 Q("You are writing a birthday card for a friend. How could you begin?","Wishing you a wonderful birthday.",["Good luck with your birthday.","Well done on your birthday."],"Kartta 'Wishing you a wonderful ...' güzel dilek bildirir; diğerleri doğum gününe uymuyor."),
 Q("Which phrase means “Sana harika bir ... diliyorum”?","Wishing you a wonderful ...",["Good luck with ...","I'm so proud of you for ..."],"'Wishing you a wonderful ...' kartlarda güzel dilek bildirir; diğerleri şans ve gurur."),
 Q(N("You're off to Italy tomorrow? Wishing you a wonderful trip!"),
   'I hope your journey is great.',
   ["I'd love to come on your journey.", "I'm asking how your journey was."],
   "'Wishing you' iyi dilektir; 'wish' burada kendi arzusu (gitmek isteme) değildir.")]
QX["Have a lovely ..."]=[
 Q("It's Friday evening. You are leaving the office and your colleague is staying later. What could you say as you go?","Bye! Have a lovely weekend.",["Bye! Congratulations on the weekend.","Bye! I hope you feel better soon."],"Ayrılırken 'Have a lovely ...' güzel geçsin dileğidir; diğerleri bağlama uymuyor."),
 Q("Which phrase means “... güzel geçsin”?","Have a lovely ...",["Congratulations on ...","Best of luck for ..."],"'Have a lovely ...' vedada kullanılır; diğerleri tebrik ve şans."),
 Q(N("Bye, I'm off now. Have a lovely weekend!"),
   'I hope your days off are pleasant.',
   ["Tell me what you'll do on your days off.", 'Spend your days off with someone you love.'],
   "'Have a lovely...' veda dileğidir; soru ya da talimat değildir.")]
QX["Enjoy your ..."]=[
 Q("A colleague tells you he leaves for his holiday tomorrow. What could you say?","Enjoy your holiday!",["Well done on your holiday!","Take care of yourself at work!"],"Keyif dileği için 'Enjoy your ...'; diğerleri bağlama uymuyor."),
 Q("Which phrase means “... in tadını çıkar”?","Enjoy your ...",["Well done on ...","You really deserve ..."],"'Enjoy your ...' keyif almayı diler; diğerleri övgü ve hak etme."),
 Q(N("Here's your pizza. Enjoy your meal!"),
   'I hope you like the food.',
   ['You must finish all the food.', "I'm really enjoying this food."],
   "'Enjoy your...' ikram ederken söylenen dilektir; emir ya da kendi beğenisi değil.")]
QX["I hope you have a great ..."]=[
 Q("A friend says she is travelling tonight. You want to wish her a good journey. What could you say?","I hope you have a great trip.",["Congratulations on your trip.","Well done on your trip."],"Gelecekteki bir deneyim için 'I hope you have a great ...'; diğerleri tebrik."),
 Q("Which phrase means “Umarım harika bir ... geçirirsin”?","I hope you have a great ...",["I hope you feel better ...","I'm so proud of you for ..."],"'I hope you have a great ...' güzel bir zaman diler; diğerleri iyileşme ve gurur."),
 Q(N("You're starting your new course on Monday. I hope you have a great first day."),
   'I wish you a good start.',
   ['I remember your good start.', 'I expect you to be the best that day.'],
   "'I hope you have' geleceğe dönük dilektir; beklenti ya da baskı kurmaz.")]
QX["Looking forward to celebrating ..."]=[
 Q("A friend asks if you are coming to her party on Saturday. You can't wait. What could you say?","Yes! Looking forward to celebrating with you.",["Yes! I hope you feel better on Saturday.","Yes! I'm sure you will do brilliantly on Saturday."],"Kutlamayı dört gözle beklemek için 'Looking forward to celebrating ...'; diğerleri bağlama uymuyor."),
 Q("Which phrase means “... -i birlikte kutlamayı dört gözle bekliyorum”?","Looking forward to celebrating ...",["Congratulations on ...","I'm delighted to hear that ..."],"Gelecekte birlikte kutlamayı bekler; diğerleri tebrik ve sevinç."),
 Q(N("You're turning eighteen on Saturday! Looking forward to celebrating with you."),
   "I'm excited about the party we'll share.",
   ["I'm thinking of the party we had together.", "I'm checking whether there will be a party."],
   "'Looking forward to' gelecekteki bir şeyi heyecanla beklemektir; anı ya da soru değil.")]
