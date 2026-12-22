# Elle yazılmış kalıp soruları: Benzetmeler, ikili kalıplar ve atasözleri
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
def _q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def _m(tr,c,w,e):return {'q':'Which phrase means “'+tr+'”?','c':c,'w':w,'e':e}
def _u(p,c,w,e):return {'q':'Which sentence uses “'+p+'” correctly?','c':c,'w':w,'e':e}
QX={}
QX["as cool as a cucumber"]=[
 _q("During a violent storm, the pilot stayed completely calm while the passengers screamed. What could you say about him?","The pilot was as cool as a cucumber during the storm.",["The pilot was as good as gold during the storm.","The pilot was as old as the hills during the storm.","The pilot was as busy as a bee during the storm."],"Baskı altında sakin kalan kişi için 'as cool as a cucumber' denir."),
 _m("çok soğukkanlı","as cool as a cucumber",["as good as gold","as busy as a bee","as old as the hills"],"'Cool' burada sakin, soğukkanlı demektir."),
 Q('The boss was shouting, but Maya stayed as cool as a cucumber. What does “as cool as a cucumber” mean here?',
   'She was very calm.',
   ['She was very cold to him.', 'She was feeling a bit chilly.'],
   'Deyim soğukkanlılıktır; soğuk davranmak ya da üşümek değil.')]
QX["as good as gold"]=[
 _q("A little boy sat quietly and behaved perfectly all through a long wedding. What could you say about him?","The little boy was as good as gold at the wedding.",["The little boy was as old as the hills at the wedding.","The little boy was as busy as a bee at the wedding.","The little boy was as cool as a cucumber at the wedding."],"Çok uslu davranan çocuk için 'as good as gold' kullanılır."),
 _m("çok uslu, çok iyi huylu","as good as gold",["as cool as a cucumber","as old as the hills","odds and ends"],"'Good as gold' kusursuz davranan, uslu demektir."),
 Q('The children were as good as gold today. What does “as good as gold” mean here?',
   'They behaved very well.',
   ['They were very valuable to us.', 'They were almost, but not quite, good.'],
   "Deyim uslu çocuklar için kullanılır; 'değerli' ya da 'as good as = neredeyse' anlamı değil.")]
QX["as old as the hills"]=[
 _q("Your friend tells a joke that everyone has known for generations. What could you say?","Your joke is as old as the hills; my grandpa told it.",["Your joke is as good as gold; my grandpa told it.","Your joke is as cool as a cucumber; my grandpa told it.","Your joke is as busy as a bee; my grandpa told it."],"Çok eski olan şey için 'as old as the hills' denir."),
 _m("çok eski, çağlar öncesinden","as old as the hills",["as good as gold","through thick and thin","ups and downs"],"'The hills' çağlardır var olan tepelerdir; kalıp çok eskiyi anlatır."),
 Q('That joke is as old as the hills. What does “as old as the hills” mean here?',
   'Everyone has known it for ages.',
   ['It is about life in the mountains.', 'It is told mostly by elderly people.'],
   'Deyim çok eski demektir; dağlarla ya da yaşlılarla ilgisi yok.')]
QX["sleep like a log"]=[
 _q("After hiking all day, you fell asleep at once and did not wake up all night. What could you say?","After the hike, I slept like a log.",["After the hike, I was as busy as a bee.","After the hike, I was as old as the hills.","After the hike, I was as good as gold."],"Çok derin uyumak 'sleep like a log' ile anlatılır."),
 _m("çok derin uyumak","sleep like a log",["as busy as a bee","safe and sound","ups and downs"],"'Log' kütüktür; kıpırdamadan uyuyan kişi için kullanılır."),
 Q('After the long walk, I slept like a log. What does “slept like a log” mean here?',
   'I slept very deeply all night.',
   ['I slept outside in the forest.', 'I kept waking up during the night.'],
   "'sleep like a log' derin uyumaktır; ormanda yatmak değil.")]
QX["as busy as a bee"]=[
 _q("Your sister has been preparing for exams, working, and helping at home all week without stopping. What could you say?","She has been as busy as a bee all week.",["She has been as old as the hills all week.","She has been as good as gold all week.","She has been as cool as a cucumber all week."],"Sürekli çalışan, meşgul kişi için 'as busy as a bee' denir."),
 _m("çok meşgul, çalışkan","as busy as a bee",["as good as gold","as old as the hills","safe and sound"],"Arı sürekli çalıştığı için kalıp çok meşgul olmayı anlatır."),
 Q('Mum has been as busy as a bee all morning. What does “as busy as a bee” mean here?',
   'She has had lots of things to do.',
   ['She has been annoyed and ready to bite.', 'She has been making a buzzing noise.'],
   'Deyim çalışkanlık ve meşguliyettir; sinirlilik ya da vızıltı değil.')]
QX["safe and sound"]=[
 _q("A boy was missing in the mountains for a night. Rescuers found him unhurt. What could you say?","The missing boy was found safe and sound.",["The missing boy was found as good as gold.","The missing boy was found as old as the hills.","The missing boy was found as busy as a bee."],"Zarar görmeden kurtulan kişi için 'safe and sound' denir."),
 _m("sağ salim","safe and sound",["black and white","odds and ends","ups and downs"],"'Safe and sound' hiç zarar görmeden demektir."),
 Q('The climbers came back safe and sound. What does “safe and sound” mean here?',
   'They returned without being hurt.',
   ['They returned without making a noise.', 'They returned feeling sure of themselves.'],
   "'sound' burada sağlam/sağlıklı demektir; 'ses' değil.")]
QX["odds and ends"]=[
 _q("You open an old drawer in the kitchen and find a few small, unrelated things: string, batteries, a key. What could you say?","The drawer is full of odds and ends.",["The drawer is full of ups and downs.","The drawer is full of safe and sound.","The drawer is full of black and white."],"Ufak tefek, karışık şeyler 'odds and ends' ile anlatılır."),
 _m("ufak tefek şeyler, karışık eşyalar","odds and ends",["safe and sound","ups and downs","through thick and thin"],"'Odds and ends' farklı türden küçük eşyaların toplamıdır."),
 Q('This drawer is full of odds and ends. What does “odds and ends” mean here?',
   'It has many small, different things.',
   ['It has many strange and unusual things.', 'It has many broken pieces to throw away.'],
   "Deyim ufak tefek karışık eşyadır; 'odd' (tuhaf) ya da çöp demek değil.")]
QX["ups and downs"]=[
 _q("Your friend asks about your first year in business. Some months were great and others were terrible. What could you say?","It had its ups and downs.",["It had its odds and ends.","It had its safe and sound.","It had its black and white."],"İyi ve kötü dönemler 'ups and downs' ile anlatılır."),
 _m("iniş çıkışlar","ups and downs",["odds and ends","safe and sound","black and white"],"'Ups and downs' iyi ve kötü dönemleri anlatır."),
 Q('Every marriage has its ups and downs. What does “ups and downs” mean here?',
   'There are good times and bad times.',
   ['There are people who go up and down stairs.', 'There are times when one person is in charge.'],
   'Deyim iniş çıkışlar, iyi ve kötü dönemlerdir.')]
QX["black and white"]=[
 _q("Two people disagree, and both have good reasons. Someone asks if it is easy to say who is right. What could you answer?","No, things are rarely black and white.",["No, things are rarely safe and sound.","No, things are rarely odds and ends.","No, things are rarely ups and downs."],"Net, bir tarafı açıkça doğru olan durum 'black and white' ile anlatılır."),
 _m("net, kesin; siyah-beyaz","black and white",["ups and downs","odds and ends","safe and sound"],"'Black and white' ara tonu olmayan, net demektir."),
 Q('The rules are there in black and white. What does “in black and white” mean here?',
   'They are written down very clearly.',
   ['They are printed without any colour.', 'They are either very good or very bad.'],
   "Burada yazılı ve net demektir. 'see things in black and white' (keskin yargı) ya da renksiz baskı kastedilmiyor.")]
QX["through thick and thin"]=[
 _q("Your wife stayed beside you in both the good and the very bad years of your life. What could you say?","My wife has supported me through thick and thin.",["My wife has supported me as good as gold.","My wife has supported me as old as the hills.","My wife has supported me as busy as a bee."],"Hem iyi hem kötü günlerde yanında olmak 'through thick and thin' ile anlatılır."),
 _m("iyi günde kötü günde","through thick and thin",["odds and ends","safe and sound","as old as the hills"],"'Thick and thin' zor ve kolay zamanları birlikte anlatır."),
 Q('Jo stood by me through thick and thin. What does “through thick and thin” mean here?',
   'She supported me in good and bad times.',
   ['She followed me through a crowded forest.', 'She stayed with me while I lost weight.'],
   'Deyim her koşulda yanında olmaktır; kilo ya da orman anlamı yok.')]
QX["actions speak louder than words"]=[
 _q("A man promises to help you every week but never does anything. You say that what people do matters more than what they say. What could you say?","He promises a lot, but actions speak louder than words.",["He promises a lot, but better late than never.","He promises a lot, but practice makes perfect.","He promises a lot, but don't judge a book by its cover."],"Yapılanın söylenenden önemli olduğunu anlatmak için 'actions speak louder than words' denir."),
 _m("icraat sözden daha çok konuşur","actions speak louder than words",["practice makes perfect","better late than never","every cloud has a silver lining"],"Kalıp, davranışın sözden daha çok şey anlattığını söyler."),
 Q('He keeps promising to help, but actions speak louder than words. What does “actions speak louder than words” mean here?',
   'What he does matters more than what he says.',
   ['He should speak up more when he wants to help.', 'People who work make more noise than talkers.'],
   'Atasözü icraatın sözden değerli olduğunu söyler; ses yüksekliğiyle ilgisi yok.')]
QX["better late than never"]=[
 _q("A friend finally returns your book after a whole year. You accept it with a smile. What could you say?","You finally brought it back? Better late than never.",["You finally brought it back? Practice makes perfect.","You finally brought it back? Actions speak louder than words.","You finally brought it back? Don't judge a book by its cover."],"Geç de olsa yapılan şey için 'better late than never' denir."),
 _m("hiç yoktan geç olsun","better late than never",["practice makes perfect","actions speak louder than words","don't judge a book by its cover"],"Kalıp, geç yapmanın hiç yapmamaktan iyi olduğunu söyler."),
 Q("You've finally sent the photos! Better late than never. What does “better late than never” mean here?",
   "It's good that it happened at last.",
   ['It would be better if you never sent them.', "It's always best to do things late."],
   'Söz geç de olsa yapılmasını olumlu karşılar; geç kalmayı övmez.')]
QX["practice makes perfect"]=[
 _q("Your friend is sad about his mistakes on the piano. You tell him that repeating something again and again makes you good at it. What could you say?","Don't give up; practice makes perfect.",["Don't give up; better late than never.","Don't give up; actions speak louder than words.","Don't give up; don't judge a book by its cover."],"Tekrarla ustalaşmak 'practice makes perfect' ile anlatılır."),
 _m("pratik mükemmelleştirir","practice makes perfect",["better late than never","every cloud has a silver lining","don't judge a book by its cover"],"'Practice' pratik/alıştırma demektir."),
 Q('I played that song badly again. Oh well, practice makes perfect. What does “practice makes perfect” mean here?',
   "If I keep trying, I'll get good at it.",
   ['I have practised, so now I play it perfectly.', 'Only perfect players should practise it.'],
   'Atasözü tekrarın geliştirdiğini söyler; şu an kusursuz olduğunu değil.')]
QX["every cloud has a silver lining"]=[
 _q("You lost your job, but now you spend much more time with your children. You want to say that bad situations have a good side. What could you say?","I lost my job, but every cloud has a silver lining.",["I lost my job, but practice makes perfect.","I lost my job, but better late than never.","I lost my job, but don't judge a book by its cover."],"Kötü durumun iyi tarafını görmek 'every cloud has a silver lining' ile anlatılır."),
 _m("her kötülükte bir hayır vardır","every cloud has a silver lining",["better late than never","practice makes perfect","actions speak louder than words"],"Bulutun gümüş kenarı, kötü olayın iyi yanıdır."),
 Q('I lost my job, but every cloud has a silver lining: now I can study. What does “every cloud has a silver lining” mean here?',
   'Something good can come from a bad event.',
   ['Every bad event brings some money with it.', 'Cloudy days are often followed by rain.'],
   "Atasözü kötüde de iyi bir yan olduğunu söyler; 'silver' para anlatmaz.")]
QX["don't judge a book by its cover"]=[
 _q("A restaurant looks old and shabby from outside, but your friend says the food is wonderful. What could he say?","It looks old, but don't judge a book by its cover.",["It looks old, but better late than never.","It looks old, but practice makes perfect.","It looks old, but actions speak louder than words."],"Dış görünüşe bakıp karar vermemek için 'don't judge a book by its cover' denir."),
 _m("kitabı kapağına bakıp yargılama","don't judge a book by its cover",["actions speak louder than words","practice makes perfect","every cloud has a silver lining"],"Kalıp, görünüşün insanı ya da şeyi tam anlatmadığını söyler."),
 Q("He looks strange, but don't judge a book by its cover. What does “don't judge a book by its cover” mean here?",
   "Don't decide what he's like from his looks.",
   ["Don't buy a book before you read a review.", "Don't give your opinion about him to others."],
   'Atasözü dış görünüşe göre yargılamamayı söyler; gerçek kitaptan söz edilmiyor.')]
