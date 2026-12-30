# -*- coding: utf-8 -*-
# A2 Sınav 3: Eski zamanlar ve eşyalar
# Odak kelimeleri (core.js, A1/A2; 156):
#   from they can people also see think because very work year day still many never life world great
#   best love home always old help own game place school end feel keep family city real few different
#   however week start bad water music job far later open together black course talk often food
#   history large bit understand close class wait special ask leave watch short light red reason fun
#   behind quite market easy example word month cost board town hear beautiful project similar lead
#   inside middle stand football enjoy sign walk door modern hospital listen mark visit write text
#   station travel welcome tour sell clean train material opinion wear choose trip machine shop
#   advice camera library ride glass throw bus village wood dinner guide quarter clothes flat boat
#   terrible museum expensive exercise strange cycle bike wheel bread tower smell gate carefully
#   cooking bath desk boring ordinary repair nurse arrive delicious shake wooden climb boot stairs
#   bucket sew
def q(sc,qu,right,wrong,tg,e,**kw):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e,**kw)
    if sc:d['sc']=sc
    return d
def l1(n,sc,qu,right,wrong,tg,e):
    # right/wrong: (şık, resim adı)
    return q(sc,qu,right[0],[w[0] for w in wrong],tg,e,im={o:'xa23-n1%s-%s'%(n,f) for o,f in [right]+wrong})

X={'id':'a2-3','lv':'A2','t':'Sınav 3','duzen':2,
'L1':[
l1('a',[('F',"Is Grandpa's old clock still next to the door?"),('M',"No, people often hit it when they came in. I wanted to put it under the window, but the sun is bad for the wood. So now it stands next to the sofa.")],
   'Where is the old clock now?',('next to the sofa','sofa'),[('next to the door','door'),('under the window','window')],'detail','Kapının yanında insanlar çarpıyordu, pencerenin altında güneş tahtaya zarar verirdi: "now it stands next to the sofa".'),
l1('b',[('M2',"Did you find Gran's letters in that wooden box?"),('F2',"No, my uncle has got the letters. I hoped to see her old doll, but it isn't there. When I opened the box, there were only lots of old coins inside. Some are very big!")],
   'What was in the wooden box?',('some old coins','coins'),[('some old letters','letters'),('an old doll','doll')],'detail','Mektuplar amcasında, bebek kutuda yok: "there were only lots of old coins inside".'),
dict(sc=[('F',"Hurry up, or we'll miss the old steam train! It goes at quarter past two."),('M',"That was the summer timetable. Look at this new ticket."),('F',"Oh! Does it go at quarter past three now?"),('M',"No, it's quarter to three. We can get an ice cream first.")],
      q='What time does the train leave today?',right='2.45',wrong=['2.15','3.15'],
      im={'2.45':'xa23-l1c-245','2.15':'xa23-l1c-215','3.15':'xa23-l1c-315'},tg=['detail'],e='İkiyi çeyrek geçe yazlık saatti, üçü çeyrek geçe de değil: "it\'s quarter to three".'),
l1('d',[('M',"Grandma, did your mother have a washing machine?"),('F2',"Not before 1970. Some women in our village washed their clothes in the river, but that was too far from our house. So she washed everything in a big metal bath in the garden.")],
   "Where did the grandmother's mother wash clothes?",('in a metal bath in the garden','tub'),[('in a washing machine at home','machine'),('in the river near the village','river')],'detail','Çamaşır makinesi 1970\'ten önce yoktu, nehir uzaktı: "in a big metal bath in the garden".'),
l1('e',[('F',"Did you play football after school, Grandpa?"),('M2',"I wanted to, but we didn't have a ball. My friends often went fishing at the lake. I couldn't go with them, because our chickens were hungry. Feeding them was my job every afternoon.")],
   'What did the grandfather do after school?',('He gave food to the chickens.','chickens'),[('He played football with friends.','football'),('He went fishing at the lake.','fishing')],'detail','Top yoktu, arkadaşlarıyla balığa da gidemiyordu: "Feeding them was my job".'),
l1('f',[('M',"Can I ride Grandpa's old bike today?"),('F',"Not yet, I'm afraid. I found a new front wheel for it last week, and the basket is as good as new. But I still haven't got a seat, so you can't sit down!")],
   'What is missing from the old bike now?',('the seat','seat'),[('the front wheel','wheel'),('the basket','basket')],'detail','Ön tekerlek bulunmuş, sepet sağlam: "I still haven\'t got a seat".'),
l1('g',[('M3',"Was Grandma a teacher? She's in a classroom in this photo."),('F',"No, that was her brother's classroom. She was just visiting. She wanted to be a nurse, but the hospital was too far away. So her first job was at the baker's, where she made bread every morning.")],
   "What was Grandma's first job?",('a baker','baker'),[('a teacher','teacher'),('a nurse','nurse')],'inference','Sınıfta yalnızca kardeşini ziyaret ediyor, hastane uzak olduğu için hemşire olamamış: "she made bread every morning".'),
l1('h',[('M',"Are you wearing your grandmother's long dress to the party?"),('F3',"I tried it on, but it's much too big for me. Her black boots look great, but they hurt my feet. So I'm going to wear her hat with the flowers.")],
   "What is the girl going to wear from her grandmother's things?",('a hat','hat'),[('a long dress','dress'),('black boots','boots')],'detail','Elbise çok büyük, botlar ayağını acıtıyor: "I\'m going to wear her hat".'),
],
'L2':[
 dict(sc=[('F',"You're still using your father's old watch! Why don't you buy a new one?"),('M',"A new one can do more things, I know. But he gave me this when I started my first job.")],
      q='Why does the man use the old watch?',right='It was a present from his father.',wrong=['It can do many different things.','He cannot pay for a new one.'],tg=['inference'],e="Saati ona babası vermiş: \"he gave me this when I started my first job\"."),
 dict(sc=[('M2',"How was the history museum? Did you like the old kitchen?"),('F2',"The kitchen was closed, and the paintings were a bit boring. But we could try on old hats and coats. That was great fun!")],
      q='What did the girl enjoy at the museum?',right='putting on old clothes',wrong=['looking at the paintings','visiting the old kitchen'],tg=['detail'],e="Eski şapka ve paltoları denemek eğlenceliydi: \"we could try on old hats and coats\"."),
 dict(sc=[('F',"Dad, this letter is from 1975. I can't read it."),('M',"Let me see. Ah, it's your grandmother's writing. The words are very small. Get my glasses, and we can read it together.")],
      q='What are they going to do?',right='read an old letter together',wrong=['write a letter to Grandma','buy some new glasses'],tg=['gist'],e="Mektubu birlikte okuyacaklar: \"we can read it together\"."),
 dict(sc=[('M',"I want to sell my old records. Can you help me?"),('F',"Of course, but are you sure? You play them every Sunday. You could sell the books in your garage. You never open those.")],
      q='What is the woman telling the man to do?',right='sell something different',wrong=['play his records more often','start reading his old books'],tg=['purpose'],e="Plaklar yerine garajdaki kitapları satmasını öneriyor: \"You could sell the books in your garage\"."),
 dict(sc=[('F2',"My grandfather made this wooden box for my mum. It isn't very beautiful, and the top doesn't close well. But he made it himself, so I'll never throw it away.")],
      q='How does the woman feel about the box?',right='It is special to her.',wrong=['She thinks it is beautiful.','She wants a better one.'],tg=['attitude'],e="Güzel olmasa da asla atmayacak: \"I'll never throw it away\"."),
 dict(sc=[('M',"Good morning, class. Next week we're going to talk about life long ago. Please don't buy anything. Just ask an older person about a game they played as a child, and write it down.")],
      q='What must the students do?',right='ask someone about an old game',wrong=['buy a game from a long time ago','bring an old toy to the class'],tg=['purpose'],e="Yaşlı birine çocukken oynadığı bir oyunu soracaklar: \"ask an older person about a game\"."),
 dict(sc=[('F',"Is that a new sewing machine?"),('F2',"No, it's sixty years old! It was my aunt's. I took it to a repair shop, and now it works perfectly. I'm making curtains with it.")],
      q='What is true about the sewing machine?',right='It works well after a repair.',wrong=['The woman bought it last week.','Her aunt is making curtains on it.'],tg=['detail'],e="Dükkana götürmüş, şimdi çok iyi çalışıyor: \"now it works perfectly\"."),
 dict(sc=[('M3',"Grandpa, was life better when you were young?"),('M2',"Some things were. We knew all our neighbours. But winters were cold in our house, and washing clothes took my mother a whole day.")],
      q='What does the grandfather think about the past?',right='Some things were good and some were hard.',wrong=['Everything was better than it is today.','People did not know the families near them.'],tg=['attitude'],e="Komşuları tanımak güzeldi ama kışlar soğuktu: \"Some things were\", \"winters were cold\"."),
],
'L3':dict(sc=[
('F',"Today on Town Voices I'm in a small shop full of clocks. Mr Hallam, how did you get interested in them?"),
('M',"My parents had a bakery, so I often helped with the bread. My uncle sold watches, and I liked visiting him. But it all really started when I was ten. I opened our kitchen clock to look inside, and I couldn't put it together again!"),
('F',"So who taught you?"),
('M',"An old woman called Mrs Petrov had this shop. I came here every Saturday. I wanted to use her tools and talk to the customers, but for a whole year she only let me clean the floor."),
('F',"What do people bring you now?"),
('M',"Everybody thinks that I work on big old clocks all day. I get some, and a few alarm clocks. Most days, though, it's just ordinary watches, the kind you wear."),
('F',"What's the most difficult part of your job?"),
('M',"People ask about my eyes, because the pieces are so small. But my eyes are fine, and my hands don't shake yet. The hard thing is getting new parts. Some factories closed long ago, so sometimes I make a tiny wheel myself."),
('F',"Do you remember a special job?"),
('M',"A man brought me his grandmother's watch. It wasn't gold, and it was quite easy to repair. But when it started ticking again, he began to cry. I'll never forget that."),
('F',"People use their phones for the time now. Are you worried?"),
('M',"Some friends say that my shop will close soon, and it's true that fewer people wear watches. But people who still wear one really love it. So I'm not afraid. I've got enough work for many years."),
('F',"What do you do on your day off?"),
('M',"My wife wants me to paint our boat, and I've got some new books about clocks. But I usually just take the boat out on the lake and fish.")],
q=[
q(None,'What really made Mr Hallam interested in clocks?','opening a clock in his own home',['helping his parents to make bread','visiting an uncle who sold watches'],'detail','Fırın ve amcası da geçiyor ama "it all really started" mutfak saatini açtığı günü gösteriyor.'),
q(None,'What did Mr Hallam do in the shop in his first year?','He cleaned the floor there.',["He used Mrs Petrov's tools.",'He talked to the customers.'],'detail','Alet kullanmak ve müşterilerle konuşmak istiyordu ama "she only let me clean the floor".'),
q(None,'What does Mr Hallam repair on most days?','ordinary watches that people wear',['big clocks from very old houses','alarm clocks that children bring'],'detail','Büyük saatler ve çalar saatler ara sıra geliyor; "Most days, though, it\'s just ordinary watches".'),
q(None,'What is the most difficult thing for Mr Hallam?','finding the parts that he needs',['seeing all the very small pieces','stopping his hands from shaking'],'detail','Gözleri iyi, elleri titremiyor: "The hard thing is getting new parts".'),
q(None,"Why does Mr Hallam remember the man with his grandmother's watch?",'The man cried when it worked again.',['The watch was made of expensive gold.','The watch was very hard to repair.'],'inference','Saat altın değildi ve onarımı kolaydı; akılda kalan şey "he began to cry".'),
q(None,'How does Mr Hallam feel about people using phones for the time?','He is sure that he will still have work.',['He is afraid that his shop will close soon.','He is angry that people do not wear watches.'],'attitude','Kapanacağını söyleyen arkadaşları; kendisi "I\'m not afraid" diyor ve işi olduğunu belirtiyor.'),
q(None,'What does Mr Hallam usually do on his day off?','He goes fishing in his boat.',['He paints his boat for his wife.','He reads books about old clocks.'],'detail','Boya ve kitaplar bekliyor ama "I usually just take the boat out on the lake and fish".'),
]),
'L4':dict(title='Stonebridge Castle tour',sc=[('F2',"Hello, everyone, and welcome to Stonebridge Castle. My name is Nadia, and I'm your guide. Our tour takes fifty minutes. The oldest part of the castle is the north tower. It was built in 1286. We'll start in the great hall, where the family had their meals. Please don't touch the chairs, because they're very old. After that, we'll go down to the kitchen. You can smell fresh bread there, as our cook makes it every morning. Then we'll climb to the top of the tower. There are ninety steps, so please walk slowly. From the top, you can see the river. You can take photos everywhere except the library. The light from your camera is bad for the old books. At the end, visit our shop near the gate. Today children get a free postcard.")],
 notes=[
('The tour takes ___ minutes.',['fifty'],'"Our tour takes fifty minutes".',['fifteen','thirty']),
('The oldest part: the north ___',['tower'],'"The oldest part of the castle is the north tower".',['towel','flower']),
('First room: the great ___',['hall'],'"We\'ll start in the great hall".',['hole','wall']),
('In the kitchen you can smell fresh ___',['bread'],'"You can smell fresh bread there".',['bed','breath']),
('Number of steps to the top: ___',['ninety'],'"There are ninety steps".',['nineteen','eighty']),
('No photos in the ___',['library'],'"everywhere except the library".',['gallery','nursery']),
('Free for children today: a ___',['postcard'],'"Today children get a free postcard".',['poster','passport']),
]),
'L5':dict(ins='Beş kişi evlerindeki en eski eşyayı anlatıyor. Her konuşmacı için eşyanın bugünkü durumunu seç.',speakers=[
('F',"The oldest thing in our flat is my great-grandmother's cooking pot. It isn't pretty at all. My sister wanted to grow flowers in it, but Dad said no. Every Friday he makes soup for six people in it, and no new pot is as good.",
 'It still does the same job as before.','Çiçek saksısı olmamış; tencerede hâlâ yemek pişiyor: "Every Friday he makes soup for six people in it".'),
('M',"We've got a sewing machine from about 1920. It's really pretty, but that isn't why Mum keeps it. Nobody can sew with it now. She put a big piece of glass on its table, and I sit there every evening and do my homework.",
 'It now has a different job in the house.','Artık dikiş dikmiyor, ödev masası olmuş: "I sit there every evening and do my homework".'),
('F2',"My grandpa's radio sits on a shelf in my bedroom. It's quite ugly, and it hasn't made a sound for years. Mum says I could use it as a box, but I don't want to change it. When I look at it, I remember him singing.",
 'It does not work, but it reminds someone of a person.','Sesi çıkmıyor, kutu da yapılmayacak; dedesini hatırlatıyor: "I remember him singing".'),
('M2',"There's an old map of our town in the hall. Dad's father drew it, and I've always loved looking at it. My parents think that everybody should see it, though, so a man from the town museum is coming to get it next month.",
 'It is going to leave the family home soon.','Harita gelecek ay müzeye gidecek: "a man from the town museum is coming to get it".'),
('F3',"Ours is a tall wooden clock by the front door. It still goes, but we never ask it the time, because it's always wrong. My aunt wanted to buy it, and Dad said no. He just loves seeing that dark wood when he comes home.",
 'People keep it mainly because they like looking at it.','Saat yanlış gösteriyor, satılmıyor da; babası görünüşünü seviyor: "He just loves seeing that dark wood".'),
]),
'R1':[
q(None,'Anna has a large bag and a small handbag. What must she do?','leave only the large one at the desk',['leave both of her bags at the desk','take both bags into the rooms'],'inference','Büyük çanta danışmaya bırakılır, küçük el çantası yanında kalabilir.',x='TOWN MUSEUM\nTuesday to Sunday, 10 – 5\nLarge bags: leave them at the front desk.\nSmall handbags can go with you.',xi='xa23-t1',xk='door',xc="L('M22 16 h36 v28 h-36z M31 16 q0 -13 9 -13 q9 0 9 13')"),
q(None,'It is a dry Sunday at half past eight. What can happen at the market?','Someone can put out things to sell.',['A visitor can start buying things.','A child can walk round and look.'],'inference','Satıcılar 8\'de, ziyaretçiler 9\'da geliyor; 8.30\'da yalnızca satıcılar içeride olabilir.',x='OLD THINGS MARKET\nSundays in the school car park\nSellers: from 8 am\nVisitors: from 9 am\nNo market when it rains.',xi='xa23-t2',xk='stand'),
q(None,'It is Saturday morning. What can you do at this shop?','get a new battery for your watch',['leave a broken clock to be repaired','come in again after lunch for your watch'],'inference','Cumartesi onarım alınmıyor ve dükkan 12\'de kapanıyor, ama pil hemen takılıyor: "ready in ten minutes".',x='HALLAM\'S WATCHES\nMon–Fri  9 – 5\nSaturday  9 – 12\nNew battery: ready in ten minutes\nWe take no repairs on Saturdays.',xi='xa23-t3',xk='door',xc="L('M18 22 a22 22 0 1 0 44 0 a22 22 0 1 0 -44 0 M40 22 V8 M40 22 H52')"),
q(None,'What may visitors do in this room?','take a photo without using a flash',['sit down on one of the old chairs','use a flash if they are near the window'],'detail','Fotoğraf serbest ama flaş yasak; eski sandalyelere oturulmaz.',x='PLEASE DO NOT SIT\nThese chairs are over 200 years old.\nUse the bench by the window.\nPhotos are fine, but no flash.',xi='xa23-t4',xk='board'),
q(None,'What is the school asking people to do?','lend some old things for a few weeks',['give some old toys to the school','sell their old books to the children'],'gist','Haziranda her şey geri verilecek, oyuncak istenmiyor: "You will get everything back".',x='HISTORY PROJECT\nWe need old school books and photos.\nBring them to Room 4 before 10 May.\nYou will get everything back in June.\nNo toys, please.',xi='xa23-t5',xk='paper'),
q(None,'What should a visitor do if he cannot climb to the toy room?','speak to someone at the desk',['wait by the shop for the lift','use the stairs next to the shop'],'purpose','Asansör bozuk, merdiven çıkamayan kişi yardım istemeli: "Ask at the desk".',x='LIFT NOT WORKING\nToy room: first floor\nStairs are next to the shop.\nNeed help? Ask at the desk.',xi='xa23-t6',xk='lift'),
q(None,'Ben wants to take this train with his dog one Sunday in May. What is true?','He does not pay for the dog.',['He can buy his ticket on the train.','He must travel on a Saturday.'],'inference','Köpekler ücretsiz; bilet trende değil peronda alınıyor ve tren pazar da çalışıyor.',x='OLD STEAM TRAIN\nSaturdays and Sundays, April–October\nLeaves at 11.00 and 2.00\nBuy tickets on the platform, not on the train.\nDogs travel free.',xi='xa23-t7',xk='train'),
],
'R2':dict(title='The story of the pencil',p=[
 'About five hundred years ago, people in the north of England (1) ______ a strange black material under the ground. It was soft and left dark lines, so farmers used it to (2) ______ their sheep. People thought it was a kind of lead. Today we know it is graphite, but we still (3) ______ the middle of a pencil the "lead".',
 'Graphite made your fingers dirty and it broke easily. (4) ______ this reason, people put string around it. Later, they put it inside wood.',
 'In 1795, a Frenchman called Nicolas-Jacques Conté had a new (5) ______. He mixed graphite powder with clay and then made it very hot. With more clay, the pencil was (6) ______. With less clay, it was softer and darker. We still make pencils in a (7) ______ way today.',
 'In 1858, an American, Hymen Lipman, put a pencil and a rubber (8) ______. Now people could write and correct mistakes with one thing. The pencil is cheap and simple, but it is still (9) ______ all over the world.'],
 gaps=[
 dict(right='found',wrong=['looked','knew','felt'],tg=['collocation'],e="Yer altında bir madde bulmak: \"found a strange black material\". \"looked\" nesne için \"at\" ister."),
 dict(right='mark',wrong=['show','write','sign'],tg=['vocab'],e="Koyunları işaretlemek: \"mark their sheep\". \"draw\" koyunun resmini çizmek olur, anlam vermez."),
 dict(right='call',wrong=['say','tell','speak'],tg=['collocation'],e="\"call + nesne + ad\" kalıbı: \"call the middle of a pencil the lead\"."),
 dict(right='For',wrong=['Because','From','By'],tg=['collocation'],e="Kalıp: \"For this reason\"."),
 dict(right='idea',wrong=['mind','advice','opinion'],tg=['collocation'],e="\"had a new idea\": yeni bir fikri vardı; arkasından yöntem anlatılıyor."),
 dict(right='harder',wrong=['hardly','hardest','more hard'],tg=['comparatives-superlatives'],e="Kısa sıfatın karşılaştırması: \"harder\"; sonraki cümlede \"softer\" var."),
 dict(right='similar',wrong=['same','like','equal'],tg=['vocab'],e="\"in a similar way\": benzer şekilde. \"same\" için \"the same\" gerekir."),
 dict(right='together',wrong=['both','each','between'],tg=['collocation'],e="\"put A and B together\": birleştirmek."),
 dict(right='used',wrong=['using','use','uses'],tg=['passive-voice'],e="Edilgen yapı: \"it is still used\"."),
]),
'R3':dict(title='A childhood without television',p=[
 "My name is Ruby, and last month I asked my grandmother, Jean, about her childhood. She grew up on a small farm, and her family didn't have a television until she was fifteen. I thought that sounded terrible. Grandma just laughed.",
 '"We were never bored," she said. "There was too much to do." Before school, she fed the chickens and carried water to the kitchen. She didn\'t like the water, because the bucket was heavy, but she loved the chickens. She gave each one a name.',
 'In the evenings, the whole family sat near the fire, because it was the only warm place in the house. Her mother repaired clothes, and her father told stories. Some of them were about people in the village, and some were about animals that could talk. Grandma says he often changed the ending, so the children always listened carefully.',
 'They had a radio, but they didn\'t use it much. It needed a big battery, and batteries were expensive. On Saturdays they listened to a music programme, and Jean and her brother danced around the table.',
 'When the television arrived, all the neighbours came to see it. Jean was excited at first. But after a few weeks, her father stopped telling stories. "That was the sad part," she told me.',
 "After our talk, I turned off my tablet and asked her for one of those stories. She remembered every word."],
 q=[
 dict(q='What did Ruby think at first about life without television?',right='It was probably very bad.',wrong=['It sounded quite exciting.','It was good for schoolwork.','It was easy to understand.'],tg=['attitude'],e="Ruby bunun korkunç olduğunu düşündü: \"I thought that sounded terrible\"."),
 dict(q='Why did Jean never feel bored?',right='She had a lot of things to do.',wrong=['She had many toys to play with.','She went to the village every day.','She liked all of her jobs.'],tg=['detail'],e="Yapılacak çok iş vardı: \"There was too much to do\"."),
 dict(q='What did Jean dislike?',right='carrying water',wrong=['feeding the chickens','naming the animals','going to school'],tg=['detail'],e="Kova ağırdı: \"She didn't like the water\"."),
 dict(q="Why did the children listen carefully to their father's stories?",right='The end was not always the same.',wrong=['The stories were about their school.','Their mother asked them questions later.','He spoke very quietly by the fire.'],tg=['inference'],e="Sonu sık sık değiştiriyordu: \"he often changed the ending\"."),
 dict(q='Why did the family not use the radio much?',right='It cost a lot to use it.',wrong=['It was often broken.','The children did not like music.','Their father did not want it.'],tg=['detail'],e="Pil gerekiyordu ve piller pahalıydı: \"batteries were expensive\"."),
 dict(q='What made Jean sad after the television arrived?',right='Her father did not tell stories any more.',wrong=['The neighbours stopped visiting the farm.','Her brother would not dance with her.','The family sold the old radio.'],tg=['detail'],e="Babası hikaye anlatmayı bıraktı: \"her father stopped telling stories\"."),
 dict(q='What is the best title for this text?',right='Evenings that Grandma still remembers',wrong=['How to repair an old radio','My first television programme','Why farm animals need names'],tg=['gist'],e="Metin büyükannenin televizyonsuz akşamlarına ve hâlâ hatırladığı hikayelere odaklanıyor: \"She remembered every word\"."),
]),
'R4':[
 dict(ins='Üç kişi ya da grubun her biri için en uygun müzeyi bul. Bir müze fazladır.',people=[
  ('Elif: Elif wants to see old cars and trains. She can only go out on Mondays. She is a student and does not want to pay for a ticket.','Wheels Hall',"e: Araçlar var, pazartesi açık ve giriş ücretsiz: {X}. Station Museum ücretli."),
  ('The Rossi family: The Rossis want to see how people lived at home long ago. Their small children always want to touch things. They would like to buy a hot lunch there.','Mill Farm House',"e: Eski ev, dokunmak serbest ve sıcak öğle yemeği: {X}. City Story House'ta eşyalara dokunulmuyor."),
  ('A history club: Ten people from a history club love old trains. They can only meet on Sundays, and they want a person to show them round and answer questions.','Station Museum',"e: Trenler, pazar açık ve soruları yanıtlayan rehber: {X}. Wheels Hall'da rehber yok.")],
  texts=[
  ('Wheels Hall','Come and see old cars, buses and steam trains in our big warm hall. We are open every day, and that includes Monday. You do not need a ticket, because entry is free. There are no guides, but there is a lot to read on the walls, and you can stay as long as you like.'),
  ('Station Museum','Climb into real old trains at the station where our first railway line began. A guide takes each group round at 11 and 2 and answers all your questions. We are open from Friday to Monday. Tickets are £6 for adults and £3 for children. There is a small shop next to platform one.'),
  ('Mill Farm House','Step into a family home from 1900. See the kitchen and the bedrooms, and try the old water pump in the yard. Children can touch and try everything. Our café serves hot lunches until three o\'clock. The house is open from Wednesday to Sunday, from ten to five. A family ticket costs £12.'),
  ('City Story House','How did city families live a hundred years ago? Walk through their rooms and see their beds, clocks and cups. Please look carefully, but do not touch. Our café is open all day. Entry is free, and there is a short talk on Saturdays. We are closed on Mondays, but open on all other days of the week.')]),
 dict(ins='Üç kişi ya da grubun her biri için en uygun geziyi bul. Bir gezi fazladır.',people=[
  ('Hana: Hana wants to see the old town from the water. She works all day, so she needs an evening trip. She must catch her bus home at half past eight.','Lantern Boat',"e: Sudan, akşam ve saat 8'de biten gezi: {X}. River Day Trip sabah başlıyor."),
  ('Tom: Tom is interested in the history of old buildings. His leg hurts at the moment, so he cannot walk far. He is only free in the mornings.','Red Bus Tour',"e: Sabah, yürümeden eski binaların tarihini anlatan tur: {X}."),
  ('Sofia and her cousin: These two love doing exercise. They want to visit the castle and see the rooms inside it. They are free only on Saturday afternoons.','Castle Bike Ride',"e: Bisiklet, cumartesi öğleden sonra ve kalenin odaları: {X}. Red Bus Tour kalenin yalnızca dışında duruyor.")],
  texts=[
  ('Lantern Boat','Float past the old houses on the river when the lights come on. We leave every evening at 7 p.m. and come back at 8. A guide tells funny stories about the town and the people who lived by the water. Warm drinks are included, but please bring a coat, because it can be cold.'),
  ('River Day Trip','Spend the whole day on the water! Our boat takes you from the old town to the lake villages, where you can walk around and visit small shops. We leave at 9 a.m. and return at 6 p.m. every day except Friday. Please bring your lunch, a warm coat and your camera.'),
  ('Red Bus Tour','Sit back and learn the history of our oldest buildings. A guide on the bus tells you who built them and who lived there. Tours start at 10 a.m. and 2 p.m. every day. We stop outside the castle so that you can take photos. You do not need to walk at all.'),
  ('Castle Bike Ride','Cycle six miles through woods and fields to the castle. The road is quiet, but there is one long hill. Your ticket includes a bike, a drink and a visit to the rooms inside the castle. We start at 1 p.m. on Saturdays and get back before dinner. Please wear comfortable shoes.')]),
],
'R5':dict(title="A museum full of toys",parts=[
 dict(p=["In the small town of Elmford there is an unusual museum. It has more than two thousand toys, and some of them are over a hundred years old. (1) ______ Her name was Mrs Ortiz, and she was a primary school teacher. One day she was cleaning her parents' house when she found her old doll in a box. It had only one eye, but she was very happy to see it. (2) ______ She also asked her friends for their old toys. Soon her small flat was full. There were bears on the chairs, trains under the bed and even boats in the bath! (3) ______ The town gave her an empty bank next to the park, and her students helped her to paint the walls."],
  gaps=[("Most of them once belonged to one woman.","\"Most of them\" oyuncakları gösterir, \"one woman\" ise ardından adı verilen Mrs Ortiz'dir."),
        ("After that, she began to look for toys in markets every weekend.","\"After that\" bebeği bulmasından sonrasını anlatır; \"She also asked\" toplamayı sürdürür."),
        ("So, in 1998, she asked the town for a bigger place.","Ev dolunca daha büyük yer istiyor; \"The town gave her\" bu isteğin cevabıdır.")],
  extra="Unfortunately, her students never wanted to hear about her hobby."),
 dict(p=["Today visitors can see dolls, trains, puzzles and games from many countries. The oldest toy is a small wooden horse in the first room. (1) ______ Its tail is broken and most of the paint has gone, but children still love it. Nearly all the toys are behind glass, because they are old and break easily. (2) ______ In that room, visitors can build towers, turn the wheels of a big wooden machine and sit on the floor with board games. Grandparents often enjoy it most. (3) ______ Then they sit down and show the children how to play them. Mrs Ortiz does not teach any more, but she still comes to the museum on Fridays. She likes talking to visitors. \"Every old toy has a story,\" she says, \"and I want to hear all of them.\""],
  gaps=[("A farmer made it for his son about 150 years ago.","\"it\" tahta atı gösterir; sonraki \"Its tail\" de aynı attır."),
        ("However, there is one room where you can touch everything.","\"However\" cam arkasındaki oyuncaklarla karşıtlık kurar; \"In that room\" bu odadır."),
        ("There they often find games from their own childhood.","\"they\" büyükanne ve büyükbabalardır; \"how to play them\" oyunlara döner.")],
  extra="You have to buy your ticket before you go in.")]),
'S':dict(intro="Hello, my name is Deniz and I come from Eskişehir, a city in Turkey. I am a student, and I am studying to be a nurse. In my free time, I like taking photos and visiting old places with my friends. At weekends, I often visit my grandmother. She has a lot of old things, and she tells me stories about them. My favourite thing is her old camera. In the future, I want to work in a hospital and travel to other countries. I also want to learn to cook my grandmother's food, because it is delicious and it reminds me of my childhood.",
 pics=[('xa23-s-1','Bir aile akşam radyo dinleyip birlikte kutu oyunu oynuyor.','A family in an old room. They are playing a board game together next to a big radio.'),
       ('xa23-s-2','Bir aile akşam herkes kendi ekranına bakarak oturuyor.','A family in a modern room. One person is watching television and the others are using a phone and a laptop.')],
 pic_q='Look at the two pictures. Say what you can see. Then say which evening you would prefer, and why.',
 pic_model="In the first picture, a family is sitting at a table and playing a board game. There is a big old radio near them. In the second picture, the people are in a modern room. They are using a phone, a laptop and a television. Both pictures show a family at home in the evening, whereas only the first family is doing something together. I would choose the first evening because I like talking and laughing with my family.",
 op_q='Do you think old things are important? Why or why not?',
 gq=['What old things does your family have?','Do you keep old things or throw them away?','What can we learn from old things?'],
 op_model="In my opinion, old things are important because they tell us about our family. For example, my father has his grandfather's watch. It does not work, but he loves it. On the other hand, we cannot keep everything, because our homes are small. Some old things can go to a museum or to people who need them. To sum up, I think we should keep a few special things. That is why I never throw away old family photos."),
}
