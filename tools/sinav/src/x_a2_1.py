# -*- coding: utf-8 -*-
# A2 Sınav 1
# Odak kelimeleri (core.js, A1/A2; 190):
#   welcome check above across adult also always animal arrive ask bad beautiful because behind
#   best bike black book boot bread breakfast bus cake camera card cat chicken choose city class
#   clean climb close clothes concert cost course day desk different dinner dog door drink
#   during easy eat end enjoy ever expensive face family far fat feel few flat flower food
#   friend fruit garden glass great green half help high home hospital hotel hour island job
#   keep language large later laugh leave leg love machine many market meat month mountain music
#   never old open own partner people place pound price problem quiet real red restaurant school
#   see sell shop short sleep special stand star start station still street sugar swim talk tea
#   terrible think together town train travel very visit wait walk watch water wear week word
#   work world write year july stairs rabbit from can they seven alone already bit borrow
#   carefully crowd drop empty expect fair field gate grass guest hill hold hole inside lift
#   light loud middle passenger pet plate pull rock sale shout smile stair step store suddenly
#   surprise usual wave wet wide yet duck pea barber
def q(sc,qu,right,wrong,tg,e,**kw):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e,**kw)
    if sc:d['sc']=sc
    return d
def l1(n,sc,qu,right,wrong,tg,e):
    # right/wrong: (şık, resim adı)
    return q(sc,qu,right[0],[w[0] for w in wrong],tg,e,im={o:'xa21-n1%s-%s'%(n,f) for o,f in [right]+wrong})

X={'id':'a2-1','lv':'A2','t':'Sınav 1','duzen':2,
'L1':[
l1('a',[('F',"Do your hens still live next to the pond?"),('M',"No, the ground there is always wet, and they hated it. Dad wanted to put them near the gate, but cars go past all day. So he built them a new house next to the barn.")],
   'Where is the hen house now?',('next to the barn','barn'),[('next to the pond','pond'),('near the gate','gate')],'detail','Göletin yanı hep ıslaktı, kapının önünden arabalar geçiyor: "a new house next to the barn".'),
l1('b',[('F2',"Leo, I heard about your fall. Did you hurt your head again?"),('M3',"No, that was last winter, on the ice. Yesterday I fell off a ladder. My foot was bad at first, but I can walk on it now. It's my arm. I can't use it for a month.")],
   'What is the problem with Leo today?',('his arm','arm'),[('his head','head'),('his foot','foot')],'detail','Başını geçen kış vurmuştu, ayağının üstüne basabiliyor; bugünkü sorun kolu: "I can\'t use it for a month".'),
l1('c',[('M',"Wow, you look so different!"),('F',"I know! I wanted lots of curls, like my sister, but that takes three hours. The hairdresser told me to keep my long plait. But I swim every day, and it never gets dry. So now it's shorter than yours!")],
   "What is the woman's hair like now?",('very short','short'),[('full of curls','curls'),('in a long plait','plait')],'inference','Bukle üç saat sürüyormuş, uzun örgü hiç kurumuyormuş; artık erkeğinkinden bile kısa: "it\'s shorter than yours".'),
l1('d',[('M2',"Did you get some fish at the market?"),('F2',"The fish man wasn't there today. There were some lovely flowers, but they were too expensive. Then I saw these big green melons. This one is really heavy! Can you take it into the kitchen, please?")],
   'What did the woman buy at the market?',('a melon','melon'),[('some fish','fish'),('some flowers','flowers')],'inference','Balıkçı gelmemiş, çiçekler pahalıymış; mutfağa taşınacak ağır şey kavun: "This one is really heavy!".'),
l1('e',[('M3',"Hi, Grandma. I'm at the bus station, and my bus is an hour late. I wanted to wait in the café, but it closed at six. There are only two benches here, and they're both full. But don't worry about me. My suitcase is strong, so I'm sitting on that.")],
   'Where is the boy waiting?',('on his suitcase','suitcase'),[('in the café','cafe'),('on a bench','bench')],'detail','Kafe altıda kapanmış, banklar dolu: "My suitcase is strong, so I\'m sitting on that".'),
l1('f',[('M',"Was the boat trip nice? Did you see the little island?"),('F3',"No, I was asleep then! Later my brother shouted, 'Look, a whale!' But it was only a big dark rock. The best part was in the evening. Four dolphins swam next to us and jumped out of the water.")],
   'What did the girl see from the ship?',('some dolphins','dolphins'),[('a small island','island'),('a big whale','whale')],'detail','Adayı uyurken kaçırmış, balina sanılan şey kayaymış: "Four dolphins swam next to us".'),
l1('g',[('F',"What did your class paint on the school wall?"),('M3',"We wanted fish and the sea, but the little children already have that in their room. Our teacher liked rockets, but nobody could draw one. So in the end, we did a big tree with birds.")],
   'What is on the school wall now?',('a tree with birds','tree'),[('fish in the sea','fish'),('a rocket in the sky','rocket')],'detail','Balıklar küçüklerin sınıfında var, roketi kimse çizememiş: "in the end, we did a big tree with birds".'),
l1('h',[('F2',"Is Uncle Dario going to play his guitar at the wedding?"),('M2',"He wanted to, but it's broken. And he can't carry the plates, because he has a bad back. So Aunt Rosa gave him her new camera. We're all going to look terrible in the pictures!")],
   'What is Uncle Dario going to do at the wedding?',('take photos','camera'),[('play the guitar','guitar'),('carry plates','plates')],'inference','Gitar bozuk, tabakları düşürür; ona fotoğraf makinesi verilmiş: "Aunt Rosa gave him her new camera".'),
],
'L2':[
q([('M3',"Mum, my tooth doesn't hurt now. We can go home."),('F',"It hurt all night, Theo. The dentist is very kind, and it only takes ten minutes. I'll sit next to you."),('M3',"Will you hold my hand?")],
  'How does the boy feel?','He is afraid of the dentist.',['He is angry with his mother.','He is bored of waiting there.'],'attitude','Eve gitmek ve annesinin elini tutmak istiyor, yani korkuyor: "Will you hold my hand?".'),
q([('M',"Hello, I live upstairs. My name's Viktor."),('F2',"Oh, hello! Is my music too loud?"),('M',"No, I like it! But I need to change a light, and I can't reach it. Do you have a ladder?"),('F2',"Yes, just a moment.")],
  "Why did the man come to the woman's door?",'to borrow something from her',['to ask her to turn down her music','to help her to change a light'],'purpose','Müzik sorun değil; merdiven istiyor: "Do you have a ladder?".'),
q([('F',"Try this soup. Is it all right?"),('M2',"It's a bit too salty for me. It doesn't need more meat. Just add a glass of water and cook it for five more minutes. My mother always does that.")],
  'What does the man tell the woman to do?','put some water in the soup',['put some more meat in the soup','ask his mother about the soup'],'purpose','Tuzlu çorbaya su eklemesini söylüyor: "Just add a glass of water".'),
q([('M',"How's your new job at the hotel?"),('F3',"I'm on my feet all day, and I go to bed at nine! But the guests are friendly, and I've learned so many things. I don't want to go back to my old office.")],
  'What does the woman say about her new job?','She is tired, but she likes it.',['She wants to go back to the office.','She has problems with the guests.'],'attitude','Yoruluyor ama eski işine dönmek istemiyor: "I don\'t want to go back to my old office".'),
q([('F2',"Good afternoon, shoppers. We have a little girl here at the information desk. She's about four, and she's wearing a yellow coat and red shoes. Her name is Mia. She's fine, but she'd like to see her dad. Please come quickly.")],
  'Why is the woman speaking?','to find the father of a child',['to sell coats and shoes for children','to look for a child who is lost'],'purpose','Çocuk danışmada bulunmuş, aranan babası: "she\'d like to see her dad".'),
q([('F',"The film starts at eight. Shall we eat before it?"),('M3',"I finish work at half past seven, so there isn't time. And after the film, everything will be closed."),('F',"Then I'll make some sandwiches, and we can eat them on the way.")],
  'What are they going to do about dinner?','eat something that the woman makes',['go to a restaurant after the film','have dinner before the man finishes work'],'gist','Önce vakit yok, sonra her yer kapalı; kadın sandviç yapacak: "I\'ll make some sandwiches".'),
q([('F',"Your Spanish is really good! Did you live in Spain?"),('M',"Never! I took a course once, but I stopped after two weeks. I just love Spanish songs. I read the words and sing them in the car every day.")],
  'How did the man learn Spanish?','by singing songs in that language',['by living in Spain for some time','by going to a course every week'],'detail','İspanya\'da yaşamamış, kursu iki haftada bırakmış: "sing them in the car every day".'),
q([('M2',"Excuse me, I left my umbrella on your bus this morning."),('F2',"Which one? We've got twelve here!"),('M2',"It's black. Oh, they're all black. But mine has a small hole near the top."),('F2',"This one? Here you are.")],
  "How does the woman find the man's umbrella?",'There is a hole in it.',['It has a different colour.','His name is written on it.'],'detail','Hepsi siyah; onunkinin üstünde delik var: "mine has a small hole near the top".'),
],
'L3':dict(sc=[
('M',"Today I'm at the Blue Star Circus with Ines, who jumps and turns high above our heads every night. Ines, how did it all start?"),
('F',"My father drove a bus, but he knew lots of circus stories, and he told them at bedtime. I had gymnastics at school, too. I liked both, but I never thought about this job before my aunt took me to a real circus. The next day I told everybody, 'I'm going to do that!'"),
('M',"What was circus school like?"),
('F',"People think I missed my family there, but I phoned them every night. The training was hard, and I loved it. But we had the same grey soup every day. It was terrible!"),
('M',"How does your day begin?"),
('F',"My friends drink coffee, and some of them run round the field. I can't do anything before I check my ropes. I look at each one and pull it hard. Then I have breakfast."),
('M',"Are you ever afraid up there?"),
('F',"Not of falling, because there's a net under me. And I love a big crowd. But sometimes the music stops suddenly, and I don't know when to jump. I hate that."),
('M',"You work with Luca. Is he a good friend?"),
('F',"Well, he talks too much, and we don't like the same films. But he's never late, and his hands are always there when I need them. That's the important thing."),
('M',"What's the best part of travelling?"),
('F',"We go to beautiful cities, but I usually see them only through a window. And nobody gets rich here! For me, it's the children. They wait for us after the show and ask a hundred questions."),
('M',"What will you do when you stop?"),
('F',"My brother wants me to work in his café, and my friends say, 'Write a book!' But I already teach some young acrobats on Sundays. I'd like to do that every day.")],
q=[
q(None,'What gave Ines the idea of working in a circus?','a visit to a circus with her aunt',['the stories that her father told','the gymnastics lessons at school'],'detail','Hikayeleri ve jimnastiği de seviyormuş ama "I never thought about this job before my aunt took me to a real circus".'),
q(None,'What did Ines not like at the circus school?','the food that they had there',['the training that they did there','the long time without her family'],'inference','Antrenmanı sevmiş, ailesini her gece aramış; kötü olan çorba: "the same grey soup every day. It was terrible!".'),
q(None,'What does Ines do first in the morning?','She looks at her ropes carefully.',['She has coffee with her friends.','She goes for a run in the field.'],'detail','Kahve içen ve koşan arkadaşları; "I can\'t do anything before I check my ropes".'),
q(None,'What makes Ines afraid during a show?','a problem with the music',['a fall from a high place','a large number of people'],'detail','Altında ağ var, kalabalığı seviyor: "sometimes the music stops suddenly ... I hate that".'),
q(None,'What does Ines say about her partner Luca?','She can trust him when they work.',['She enjoys watching films with him.','She wants him to come on time.'],'inference','Aynı filmleri sevmiyorlar, Luca hiç geç kalmıyor; önemli olan "his hands are always there when I need them".'),
q(None,'What does Ines like most about travelling with the circus?','talking to children after the show',['walking around beautiful cities','getting a lot of money for her work'],'detail','Şehirleri yalnızca pencereden görüyor, kimse zengin olmuyor: "For me, it\'s the children".'),
q(None,'What does Ines want to do in the future?','give lessons to young acrobats',['write a book about the circus',"work in her brother's café"],'detail','Kafe kardeşinin, kitap arkadaşlarının fikri; o ders vermek istiyor: "I\'d like to do that every day".'),
]),
'L4':dict(title='A visit to Green Hill Farm',sc=[('F2',"Good morning, everybody, and welcome to Green Hill Farm. I'm Hanna, and I'm going to show you round today. My grandfather bought this farm in 1950. At that time he had only three cows. Now we've got forty. Come and look at them. They're eating grass now, but they drink a lot, too. On a warm day, one cow drinks about seventy litres of water! After the cows, we'll go to the small building over there. Our baby animals are in there, and children can hold a little duck. Please be careful, because it's only a week old. Then we'll walk across the field. You can take photos there, but please don't run near the horses. They're friendly, but they don't like surprises. Before lunch, everyone must wash their hands. The bathroom is behind the white door. For lunch, there's hot soup and our own bread. After that, you can go into the garden and pick some pears. You can take one bag home, and it's free. We've also got a small shop with milk, eggs and cheese. It's open today, but please remember that it's closed on Tuesdays. All right, has everyone got their boots on? Good! Let's go and say hello to the cows.")],
 notes=[
('The family bought the farm in ___.',['1950'],'"My grandfather bought this farm in 1950".',['1915','1960']),
('One cow drinks about ___ litres of water on a warm day.',['seventy'],'"one cow drinks about seventy litres of water".',['seventeen','sixty']),
('Children can hold a baby ___.',['duck'],'"children can hold a little duck".',['dog','dove']),
('Do not run near the ___.',['horses'],'"please don\'t run near the horses".',['houses','holes']),
('The bathroom is behind the ___ door.',['white'],'"The bathroom is behind the white door".',['wide','right']),
('Free to take home: one bag of ___',['pears'],'"pick some pears ... You can take one bag home".',['peas','peaches']),
('The farm shop is closed on ___.',['Tuesdays'],'"it\'s closed on Tuesdays".',['Thursdays','Wednesdays']),
]),
'L5':dict(ins='Beş kişi ilk kez yüzdükleri günü ya da yüzmeyi nasıl öğrendiklerini anlatıyor. Her konuşmacı için en uygun cümleyi seç.',speakers=[
('F',"Grandpa took me to the lake every Sunday. I was sure that I couldn't learn. He always held me with one hand. That day I shouted, 'Don't let go!' and he didn't answer. So I looked back. He was standing far behind me with his hands in the air, and he was laughing!",
 'I was already swimming, but I did not know it.','Dedesi onu çoktan bırakmış ve uzakta, elleri havada duruyor; o ise hâlâ tuttuğunu sanıyor: "He was standing far behind me".'),
('M',"I was forty-one, and my teacher was younger than my son! Some people in the pool laughed, but that was OK. My little girl loves the sea. For years I just sat on the sand and looked at her. Now we both go in, and she's always faster.",
 'I learned so that I could be with somebody.','Yıllarca kumda oturup kızına bakmış; öğrenme nedeni onunla suya girmek: "Now we both go in".'),
('F2',"I didn't sleep the night before. I wanted to swim like a dolphin! But the teacher put us in a tiny pool, and the water only came up to my knees. We held the wall and moved our legs for an hour. I looked at the clock a lot.",
 'The day was less exciting than I expected.','Dalga ve balık hayal etmiş, küçücük havuzda duvara tutunmuşlar: "I looked at the clock a lot".'),
('M3',"My big brother was a great swimmer, and I watched him all summer. Arms, legs, arms, legs. 'I can do that,' I told my friends, and I jumped in. Two seconds later, he had to pull me out! My mum found a teacher for me the next day.",
 'I thought it was easy, but I was wrong.','İzleyince basit sanmış, atlayınca kardeşi çıkarmış: "he had to pull me out".'),
('F3',"The lessons were long, and it took me months. Then one day I swam from one end of the pool to the other! I felt like a fish. I looked for Mum, but she was buying ice cream. My teacher was talking on the phone. So I told them the story later, twice.",
 'I did something great, but nobody saw it.','Havuzu baştan başa yüzdüğü anda annesi dondurma alıyor, öğretmeni telefonda: "So I told them the story later".'),
]),
'R1':[
q(None,"Mr Lee wants to pay less for his son's haircut. The boy is seven. What should Mr Lee do?",'bring him in the morning',['pay with his bank card','bring him on a Monday'],'inference','10 yaş altı öğleden önce yarı fiyat; kart geçmiyor ve pazartesi kapalı.',x="MARCO'S BARBER SHOP\nTuesday to Saturday, 9 – 6\nChildren under 10: half price before noon\nNo cards. Please pay in cash.",xi='xa21-t1',xk='door',xc="L('M26 6 L58 28 M26 28 L58 6 M12 4 a7 7 0 1 0 14 0 a7 7 0 1 0 -14 0 M12 30 a7 7 0 1 0 14 0 a7 7 0 1 0 -14 0')"),
q(None,'Nora parked here for twenty minutes. What can she do now?','leave without paying anything',['pay two pounds at the machine','ask for a ticket at the hospital'],'inference','İlk 30 dakika ücretsiz, o 20 dakika kalmış: "First 30 minutes: free".',x='HOSPITAL CAR PARK\nFirst 30 minutes: free\nEvery hour after that: £2\nPay at the machine before you go back to your car.',xi='xa21-t2',xk='board'),
q(None,'What can people do here at four in the afternoon?','walk as far as the lake',['start walking to the top','buy some water at the lake'],'inference','Tepeye giden yol 15.00\'te kapanıyor, göl yolu açık; su satılmıyor, yanında götürmek gerekiyor.',x='MOUNTAIN PATH\nTo the lake: 20 minutes\nTo the top: 2 hours\nThe path to the top closes at 3 pm.\nTake water with you.',xi='xa21-t3',xk='post',xc="L('M4 42 L28 8 L42 28 L52 16 L76 42z M21 18 l6 5 l7 -5')"),
q(None,'What can a passenger do on this bus at eight in the evening?','travel with a bike',['sit anywhere in the bus','buy a ticket for a bike'],'inference','Bisiklet 19.00\'dan sonra serbest ve ücretsiz; ön koltuklar yaşlılar için.',x='CITY BUS 14\nChildren under 6 travel free.\nFront seats: for older people only\nBikes: only after 7 pm, no ticket needed',xi='xa21-t4',xk='train'),
q(None,'Kim plays the violin in this concert. What time must she be there?','at half past five',['at half past six','at half past seven'],'inference','Konser 18.30\'da, çalanlar bir saat önce gelmeli: "one hour earlier".',x='SCHOOL CONCERT\nFriday 12 June, 6.30 pm, in the big hall\nParents: free. Other guests: £3\nAre you playing? Please come one hour earlier.',xi='xa21-t5',xk='paper',xc="L('M30 34 V6 L54 2 V30 M30 13 L54 9 M18 35 a6 5 0 1 0 12 0 a6 5 0 1 0 -12 0 M42 31 a6 5 0 1 0 12 0 a6 5 0 1 0 -12 0')"),
q(None,'Omar wants to take three of these books. What should he do?','put £1 in the box by the door',['give £1.50 to someone at the desk','bring three old books from home'],'inference','Üç kitap alan iki kitap parası verir: iki kez 50p, yani £1; para kutuya konur.',x='OLD BOOKS FOR SALE\n50p each\nTake three books and pay for two.\nPut your money in the box by the door.\nPlease do not bring us your old books.',xi='xa21-t6',xk='library'),
q(None,'A hotel guest is hungry at half past twelve. Which floor should he go to?','the seventh floor',['the first floor','the second floor'],'inference','Kahvaltı 10\'da bitiyor, çatı kafesi öğlen açılıyor: "Roof café, open from noon".',x='HOTEL LIFT\nFloor 1: breakfast, 7 – 10 am\nFloors 2 – 6: rooms\nFloor 7: roof café, open from noon\nLarge bags? Please use the lift on the left.',xi='xa21-t7',xk='lift'),
],
'R2':dict(title='The long story of ice cream',p=[
 'Hundreds of years ago, people already liked cold, sweet things. In winter, they collected snow and ice and (1) ______ it under the ground. In summer, they mixed it (2) ______ fruit or honey. Only a few rich people had (3) ______ money for it.',
 'Real ice cream, with milk and sugar, came much (4) ______. It was hard work. Then, in 1843, an American woman called Nancy Johnson had a great idea. In her small machine, there was cream in the middle and ice and salt around it. Then you (5) ______ the handle. Now families could make ice cream (6) ______ home.',
 'In some cities, people bought ice cream in the street in small glasses. After they finished, they gave the glass back, and the next person used it. The glasses were not always (7) ______, and some people became ill. A cone is a much (8) ______ answer, because you can eat it! Many people saw one for the first time at a big fair in the USA in 1904. Today there are hundreds of kinds of ice cream, but vanilla is (9) ______ a favourite all over the world.'],
 gaps=[
 dict(right='kept',wrong=['stayed','lived','waited'],tg=['vocab'],e="Karı yer altında saklamak: \"kept it under the ground\". Diğer fiiller nesne almaz."),
 dict(right='with',wrong=['by','of','at'],tg=['collocation'],e="Kalıp: \"mix something with something\"."),
 dict(right='enough',wrong=['many','too','very'],tg=['vocab'],e="\"enough money\": yeterince para. \"many\" sayılamayan isimle kullanılmaz."),
 dict(right='later',wrong=['late','last','latest'],tg=['comparatives-superlatives'],e="\"much\" karşılaştırma biçimini güçlendirir: \"much later\"."),
 dict(right='turned',wrong=['went','drove','became'],tg=['collocation'],e="Kolu çevirmek: \"turn the handle\"."),
 dict(right='at',wrong=['on','to','in'],tg=['collocation'],e="Kalıp: \"at home\"."),
 dict(right='clean',wrong=['cleaning','cleans','cleanly'],tg=['vocab'],e="\"were not always\" ardından yalın sıfat gelir: \"clean\"."),
 dict(right='better',wrong=['best','good','well'],tg=['comparatives-superlatives'],e="\"a much\" ardından karşılaştırma gelir: \"a much better answer\"."),
 dict(right='still',wrong=['yet','ever','any more'],tg=['vocab'],e="Bugün de sürdüğünü anlatır: \"is still a favourite\"."),
]),
'R3':dict(title='My first week at the bakery',p=[
 "My name is Samir, and I'm seventeen. Last July I started work at Mrs Novak's bakery. There are bigger shops in our town, but only Mrs Novak makes walnut bread, and I wanted to learn how. On Monday I got up at three in the morning. The streets were dark and empty, and I walked to work like a king.",
 "But I didn't touch any bread that day. I washed bowls, carried heavy bags and cleaned the floor. 'When can I bake?' I asked. 'When you know where everything is,' she said.",
 "On Wednesday she let me make the sweet rolls. They looked beautiful, and I quickly put one in my mouth. Oh no! There was no sugar in them. I had used salt! I wanted to run home. Mrs Novak tried one too, and her face went red. Then she began to laugh. 'In my first week,' she said, 'I forgot a cake in the oven, and the fire engine came.'",
 "The next day I wrote SALT and SUGAR on two pieces of paper and put them on the boxes. Mrs Novak looked at them and said nothing. But on Friday there was a name on every box in the kitchen, and it was her writing. On Saturday we made walnut bread together. My hands did most of the work.",
 "On Saturday my father came in and bought a loaf. He ate a piece in the shop. 'Nobody makes bread like you, Mrs Novak,' he said. She looked at me and smiled. I was so tired that I couldn't feel my legs, but I didn't want to go home."],
 q=[
 dict(q="Why did Samir choose Mrs Novak's bakery?",right='He wanted to learn to make a special bread.',wrong=['It was bigger than the other shops in town.','It was the only bakery near his home.','His father worked there when he was young.'],tg=['detail'],e="Cevizli ekmeği yalnızca o yapıyor: \"I wanted to learn how\"."),
 dict(q='How did Samir feel on his way to work on Monday?',right='proud',wrong=['afraid','bored','angry'],tg=['attitude'],e="Boş sokaklarda kral gibi yürümüş: \"I walked to work like a king\"."),
 dict(q='What did Samir have to do before he could bake?',right='learn where everything in the shop was',wrong=['buy some new bowls and bags','clean the shop for a whole week','read a book about making bread'],tg=['detail'],e="Mrs Novak her şeyin yerini öğrenmesini istiyor: \"When you know where everything is\"."),
 dict(q="What was wrong with Samir's sweet rolls?",right='They had the wrong thing in them.',wrong=['They were in the oven for too long.','They did not look very nice.','They were too small to sell.'],tg=['detail'],e="Şeker yerine tuz koymuş: \"I had used salt!\"."),
 dict(q='Why did Mrs Novak tell Samir about the cake in the oven?',right='to make him feel better',wrong=['to teach him how to make cakes','to tell him to be more careful','to show him that the oven was old'],tg=['purpose'],e="Samir kaçmak isterken gülüp kendi hatasını anlatıyor: \"In my first week ... I forgot a cake in the oven\"."),
 dict(q="What did Mrs Novak think of Samir's two pieces of paper?",right='They were a good idea.',wrong=['They were difficult to read.','They were in the wrong place.','They were not important.'],tg=['inference'],e="Bir şey dememiş ama aynısını bütün kutulara yapmış: \"there was a name on every box in the kitchen\"."),
 dict(q='Why did Mrs Novak smile at Samir on Saturday?',right="His father did not know who made the bread.",wrong=["His father paid a lot of money for the bread.",'Samir was so tired that he could not stand.','Samir asked her if he could go home early.'],tg=['inference'],e="Ekmeğin çoğunu Samir yapmıştı ama babası Mrs Novak'ı övüyor: \"Nobody makes bread like you, Mrs Novak\"."),
]),
'R4':[
 dict(ins='Üç kişi ya da grubun her biri için en uygun kahvaltı yerini bul. Bir yer fazladır.',people=[
  ('The Haddad family: The Haddads want a hot breakfast together on a Sunday. The two small children cannot sit still, so they need a place to play. Their grandfather uses a wheelchair, so he cannot go up any stairs.','The Green Gate',"Pazar açık, sıcak kahvaltı, salıncaklı bahçe ve basamak yok: {X}. Rose Café pazar kapalı ve üst katta, Hill House'a merdivenle çıkılıyor."),
  ('Yuki: Yuki starts work at seven every morning, from Monday to Friday. She wants to get something and eat it on the train. She does not eat meat, and she does not want to pay more than five pounds.','Early Bird',"Hafta içi 5.30'da açık, etsiz sandviç ve £3: {X}. Rose Café 8'den önce açılmıyor."),
  ('A walking club: These nine friends walk five miles every Saturday morning, so they arrive very hungry and with dirty boots. They want to sit at one table, and they would like to eat a lot for one price.','Hill House',"Büyük masa, tek fiyata sınırsız kahvaltı, kirli bot sorun değil: {X}. The Green Gate kalabalık grup almıyor.")],
  texts=[
  ('The Green Gate','Start your weekend with eggs, warm bread and fresh orange juice. We are open on Saturdays and Sundays from half past eight. There are no stairs, and all our tables look out on a garden with swings. Every plate is made when you ask for it, so it can take twenty minutes. Our tables are small, and we cannot take groups of more than six.'),
  ('Early Bird','Are you always in a hurry? Come to our little window next to the station. We open at half past five from Monday to Friday and close at ten. We have hot coffee and tea, and six different sandwiches. Four of them have no meat. Everything costs three pounds. There are no tables or chairs, so take your breakfast with you!'),
  ('Hill House','Climb the fifteen steps to our door, sit down at a long table for ten and forget about lunch! You pay nine pounds and then eat as much as you like: eggs, meat, cheese, fruit and hot pancakes. We are open every Saturday and Sunday from seven to eleven. Do not worry about your clothes or shoes. Our floor is made of stone.'),
  ('Rose Café','This quiet café is above the flower shop. Our cook uses no meat, and people love her hot apple pancakes. There is a box of toys in the corner, and children under five eat for half price. A big breakfast costs seven pounds. We open at eight o\'clock from Monday to Saturday. The stairs are next to the shop door.')]),
 dict(ins='Bir hayvan barınağındaki üç kişi ya da aile için en uygun hayvanı bul. Bir hayvan fazladır.',people=[
  ('Mr Osman: Mr Osman is seventy-four and lives alone in a small flat. He is at home nearly all day, and he wants a quiet friend. He likes walking to the shop, but he cannot walk very far.','Daisy',"Sakin, dairede yaşayabilen ve kısa yürüyüş yeten köpek: {X}. Smoky bahçe istiyor, Max uzun yürüyüş."),
  ('The Lindgren family: This family has a large garden and three children who love playing outside. Somebody is always at home. They already have an old cat, so the new animal must be friendly with her.','Max',"Büyük bahçe, çocuklarla oyun ve kedilerle büyümüş: {X}. Smoky ile Daisy çocuk istemiyor, tavşanlar kedilerden korkuyor."),
  ('Ana and Felix: These two students are out from eight to five every day. They live on the third floor and have no garden. They do not have much money, so they cannot buy a lot of things for a pet.','Salt and Pepper',"Gündüz yalnız kalabilir, içeride yaşar, kafesi ücretsiz verilir: {X}. Smoky yalnız kalabilir ama bahçe ister.")],
  texts=[
  ('Daisy','Daisy is ten years old, and she is a very calm dog. She goes out twice a day, but only for ten minutes. Then she sleeps next to your chair. She does not need a garden. She cries when people leave her alone for a long time. Children are too loud for her, so she needs a home with adults only.'),
  ('Max','Max is a brown dog, and he is only one year old. He can run all day! He needs a big garden, long walks and people who play with him. Children are his favourite friends. He grew up in a house with two cats, and he slept in their bed. Please do not leave him alone, because he eats shoes.'),
  ('Salt and Pepper','These two rabbits are sisters, and they must stay together. They are happy without people in the day, because they have each other. They live inside, in a big cage, and we will give you the cage for free. Their food is cheap, too. They are afraid of cats and dogs, so please do not take them if you have one.'),
  ('Smoky','Smoky is a beautiful grey cat. He is three years old, and he is very quiet. He sleeps all day, so you can go to work and he will not miss you. But at night he wants to go out, and he must have a garden. He does not like other cats, and he runs away from children.')]),
],
'R5':dict(title='The cat with two names',parts=[
 dict(p=["Olive is a small grey cat with one white foot. She lives with Kemal and his sister Lara in a house near the river. She always comes home at six o'clock, because that is dinner time. (1) ______ The children called her name in the garden and looked under every car in the street. It was raining hard, and soon it was too dark to see anything. (2) ______ In the morning, Lara found a good photo of Olive and made fifty posters. Kemal put them in shop windows and at bus stops. (3) ______ It was a woman from the other side of town. She had a grey cat in her kitchen, she said, and it was eating her fish! The whole family got into the car. But this cat was old and fat, and all its feet were grey. They drove home and did not say a word."],
  gaps=[("But one Tuesday in October, her food stayed in the bowl.","\"But\" her akşam altıda gelmesiyle karşıtlık kurar; \"her food\" önceki \"dinner time\"a bağlıdır, ardından aramaya başlarlar."),
        ("They went back inside, but nobody slept well that night.","\"They\" bahçede arayan çocuklardır; ardından \"In the morning\" gelir."),
        ("Two days later, the phone rang.","Sonraki \"It was a woman\" telefondaki kişiyi anlatır.")],
  extra="That is why Lara never wanted to have a cat."),
 dict(p=["After ten days, most people stopped looking for Olive, but Lara did not. Every afternoon she took a different way home from school. (1) ______ There was a big window next to the door, and an old man with white hair was sitting behind it. (2) ______ Lara ran inside. \"That's Olive!\" she shouted. \"No, that's Duchess,\" said the man. His name was Mr Baptiste, and he told Lara the story. On the night of the rain, the cat came in through the window, wet and hungry. He gave her some chicken, and she slept on his bed. (3) ______ Lara saw that all the old people loved the cat. Then she had an idea. Olive went home that evening, but every Thursday Lara takes her back to see her friends. So now the cat has two names, and on Thursdays she has two dinners."],
  gaps=[("One day she walked past a home for old people.","Sonraki \"the door\" ve \"a big window\" bu binaya aittir."),
        ("On his lap was a grey cat with one white foot.","\"his\" penceredeki yaşlı adamdır; Lara kediyi görünce içeri koşar."),
        ("\"Since then, she has visited every room here,\" he said.","\"Since then\" yağmurlu geceyi, \"she\" kediyi gösterir; ardından bütün yaşlıların onu sevdiği söylenir.")],
  extra="It was the first time that the cat saw the sea.")]),
}
