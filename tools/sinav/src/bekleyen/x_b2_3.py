# B2 Sınav 3: Tarih ve keşif. Odak (B2) kelimeleri:
# being county mass actual fund upper steel era strike aircraft display crisis accurate assume revolution existence
# origin relief rid barely rush harm shock silence flash reveal whereas crack vital pace valid heritage extraordinary
# gorgeous sum trap satellite courage darkness bat recover passage tunnel wound dig wealthy patience cave beside
# preserve restore bare spray treasure scratch urgent lean peer dive unfortunate shallow magnificent differ chapel
# dock expose delight wreck polar float impress coral lively decay deliberate spoil telescope torch upright stain
# gradual miner archaeology coastline glamorous clumsy newcomer kneel snore scribble
def _q(q,right,wrong,tg,e,**kw):return dict(q=q,right=right,wrong=wrong,tg=tg.split(),e=e,**kw)
def _im(n,*names):return {t:'xb23-l1%s-%s'%(n,f) for t,f in (x.split(':') for x in names)}

def _new(n,qu,right,wrong,tg,e,sc):
    # right/wrong: (şık, resim adı)
    return _q(qu,right[0],[w[0] for w in wrong],tg,e,sc=sc,im={o:'xb23-n1%s-%s'%(n,f) for o,f in [right]+wrong})

L1=[
 _new('a','Where is the new trench going to be?',('next to the finds tent','tent'),[('beside the river','river'),('next to the old tower','tower')],'detail',
    "Nehir kenarı su basıyor, kulenin yanı duvarlar yüzünden tehlikeli; sonunda buluntu çadırının yanı seçilmiş: \"right next to the finds tent\".",
    [('F',"Are we still opening the new trench down by the river? I've brought my boots."),('M',"You may not need them. The professor studied the records, and that bank floods almost every spring. She was tempted by the spot beside the old tower, where all that pottery turned up, but the walls aren't safe enough to dig under. So we're going to start right next to the finds tent, which at least means we won't have far to carry things.")]),
 _new('b','What did the divers bring up this morning?',('a ship\'s bell','bell'),[('a wooden chest','chest'),('a large anchor','anchor')],'detail',
    "Çapa fazla ağır olduğu için yerinde, sandık sanılan şey yalnızca bir tahta; güverteye çıkan çan: \"the bell is sitting on the deck\".",
    [('M',"Any luck this morning? Someone at the harbour said you'd found a treasure chest."),('F',"I wish! That was just a square piece of timber, and we left it where it was. We did see the anchor, which is enormous, but lifting it would take a much bigger boat than ours. Still, we haven't come back empty-handed. The bell is sitting on the deck in a tank of water, and with luck we'll find the ship's name on it.")]),
 _new('c','How will the team carry its equipment to the camp?',('on donkeys','donkeys'),[('in canoes','canoe'),('in a jeep','jeep')],'detail',
    "Köprü yıkıldığı için cip geçemiyor, nehir kano için fazla sığ; yükü eşekler taşıyacak: \"the donkeys will take the boxes\".",
    [('M2',"Before anyone asks about the jeep, I'm afraid the bridge was washed away last week, so it can't get us any further than the village. I did think about hiring canoes, but the river is far too shallow at this time of year. Luckily, a farmer has come to our rescue. We'll all walk, and the donkeys will take the boxes. They're slow, but they know the path much better than we do.")]),
 _new('d','What is still wrong in the new museum room?',('Water is coming through the ceiling.','leak'),[('A display case is still empty.','empty'),('A window has been broken.','window')],'detail inference',
    "Cam onarılmış, vitrin dün doldurulmuş; kalan sorun tavandan damlayan su: \"there's a bucket under the drip\".",
    [('F2',"So, can we open the new room on Saturday? Last time I looked, there was nothing in the big case."),('M',"The coins went in yesterday, and they look splendid. The glazier has been too, so you'd never know that window was cracked. But come and see this. It rained overnight, and there's a bucket under the drip in the middle of the floor. Until somebody has been up on the roof, I'm not letting the public in.")]),
 _new('e','What did the workmen discover behind the kitchen wall?',('a narrow staircase','stairs'),[('an old bread oven','oven'),('a painting of a ship','painting')],'detail',
    "Ekmek fırını beklemişler, gemi resmi ise tavan arasından çıkmış; duvarın arkasında merdiven var: \"a little staircase\".",
    [('M3',"How are the repairs going? Didn't you expect to find a bread oven behind that wall?"),('F',"That's what the neighbours told us, because theirs has one. When the workmen knocked through, though, there was nothing but darkness, and then their torch picked out some steps. It's a little staircase, hardly wide enough for one person. My husband's far more excited about it than about the painting of a ship we came across in the attic.")]),
 _q('What time will the castle tour start today?','11.15',['10.00','10.30'],'detail numbers-dates-time',
    "Normalde 10.00, müdür 10.30 ummuştu; rehberin treni geciktiği için \"a quarter past eleven\".",
    sc=[('F',"Good morning, everyone, and welcome to the castle. If you've read our leaflet, you'll be expecting the tour to leave at ten. We're always a little later on Sundays, and I'd hoped we could set off at half past, but I've just heard that our guide's train is stuck outside the city. She now expects to begin at a quarter past eleven, so do have a look round the gardens until then.")],
    im=_im('f','11.15:1115','10.00:1000','10.30:1030')),
 _new('g','What will the new statue in the harbour show?',('a woman holding a lantern','lantern'),[('a woman looking through a telescope','telescope'),('a woman studying a map','map')],'inference',
    "Teleskop fikri kaptana yakışır ama o yola çıkmamış, harita reddedilmiş; seçilen fener: \"the lantern got most votes\".",
    [('F',"I hear they've finally agreed on the statue of the lighthouse keeper's daughter."),('M2',"At last! The first design had her gazing through a telescope, which people said made her look like a sea captain. Then someone suggested showing her bent over a map, although she never travelled anywhere. In the end the lantern got most votes. She'll be holding it up high, just as she did on the night she guided those fishing boats home.")]),
 _new('h','What did the boy enjoy most at the history festival?',('grinding grain with stones','grind'),[('shooting with a bow','bow'),('building a stone wall','wall')],'inference',
    "Ok atmak için sıra uzun sürmüş, duvar örmek sıkıcı gelmiş; en çok un öğütmeyi sevmiş: \"I didn't want to stop\".",
    [('M',"So, what was the best bit of the festival? I bet it was the archery."),('F2',"You'd think so, wouldn't you? He'd talked about nothing else all week, but we queued for an hour and he only got three arrows. He helped to build a bit of wall, which he said was like homework. Then a lady showed him how to make flour between two stones, and he said, 'I didn't want to stop!' We had to drag him away.")]),
]

L2=[
 _q('How does the woman feel about the documentary?','disappointed by its lack of evidence',['impressed by its careful research','bored by its slow beginning'],'attitude',
    "Çekimler güzel ama iddialar kanıtsız: \"never showed us any proof\".",
    sc=[('M',"Did you watch that programme about the lost city last night?"),('F',"I did. It looked gorgeous, and it certainly got going quickly. But the presenter kept making enormous claims and never showed us any proof. By the end I felt I'd wasted an hour waiting for something solid.")]),
 _q('What is the librarian explaining?','why visitors must not touch the originals',['how visitors can borrow old newspapers','why some newspapers have been thrown away'],'gist purpose',
    "Kağıt kırılgan olduğu için yalnızca taranmış kopya: \"the paper is so fragile\".",
    sc=[('F2',"I understand you'd like to see the actual newspapers from 1890, and they haven't gone anywhere. The difficulty is that the paper is so fragile that it breaks when pages are turned. That's why we ask everyone to use the scanned copies on these computers, which you can search and print.")]),
 _q('What do the two friends agree about?','Family stories are worth recording.',['Family stories are usually accurate.','Old relatives dislike being recorded.'],'gist',
    "Doğruluk konusunda ayrılıyorlar ama ikisi de kaydetmek gerektiğini söylüyor: \"record them\".",
    sc=[('M',"My grandfather's war stories change every time. I doubt half of them happened."),('F',"Maybe not, but you should still record them. They show how he sees his life."),('M',"I agree with you there. The details may be wrong, but once he's gone, we can't ask. He'd love the attention, too.")]),
 _q('Why is the man calling?','to offer something for an exhibition',['to ask the value of some tools','to arrange a visit to a museum store'],'purpose',
    "Babasının aletlerini sergiye vermek istiyor: \"whether you'd like them for it\".",
    sc=[('M3',"Hello, I read that your museum is preparing a display about local fishing. My father made nets for forty years, and I've still got his tools in my garage. I'm not interested in selling them, but I wondered whether you'd like them for it. Could someone ring me back?")]),
 _q('What surprised the woman on her visit to the old mine?','the age of some workers',['how cold it was underground','how long the tunnels were'],'detail',
    "Soğuk ve uzun tüneller beklediği gibiydi; şaşırtan \"children of eight worked down there\".",
    sc=[('F',"We went down the old copper mine on Saturday."),('M2',"Was it freezing?"),('F',"Chilly, but they'd warned us, and I knew the tunnels went on for miles. What I hadn't realised was that children of eight worked down there, opening and closing doors in complete darkness.")]),
 _q('What is the teacher asking the students to do?','compare two accounts of the same event',['write their own account of a voyage','find out which sailor was lying'],'detail purpose',
    "İki günlüğü yan yana okuyup farkları açıklamaları isteniyor: \"side by side\".",
    sc=[('M',"For next week, I'd like you to read the captain's diary and the cook's diary side by side. Both describe the night the ship reached the island. I'm not asking you to decide who was telling the truth. Just note where they differ, and suggest why each man saw it that way.")]),
 _q("What does the man think about using a metal detector?",'It is fine if finds are reported.',['It does more harm than good.','It is a quick way to get rich.'],'attitude inference',
    "Kazdığı her şeyi bildirmek koşuluyla faydalı buluyor: \"as long as you tell the experts\".",
    sc=[('F',"Isn't your metal detector a bit controversial? Some archaeologists can't stand them."),('M',"I can see why, if people dig holes anywhere and keep quiet. But as long as you tell the experts what you've found and where, you're adding to what we know. And believe me, it's mostly bottle tops.")]),
 _q('What does the guide warn the visitors about?','not touching the walls',['not taking any photographs','not leaving the group'],'detail',
    "Fotoğraf flaşsız serbest, grup şart değil; uyarı duvarlara dokunmamak: \"keep your hands away\".",
    sc=[('F2',"Before we enter the tomb, a quick word. You're welcome to take pictures, provided the flash is off, and you can go round at your own pace. But please keep your hands away from the walls. The oil on your skin damages the paint, and it can't be repaired.")]),
]

L3=dict(sc=[
 ('M',"My guest today is Dr Ines Carvalho, who has spent eighteen years exploring wrecks as an underwater archaeologist. Ines, did you always want to do this?"),
 ('F',"Not at all. People assume I grew up by the sea, dreaming of sunken ships, but I was studying ancient history in a city, and I could hardly swim. I did once write a paper about trade routes, which was dull, I'm afraid. Then a friend mentioned that a museum needed someone to make drawings of things that divers had brought up, and I took the job purely for the money. I'd probably have left after the summer if I hadn't been handed a sailor's wooden spoon. I kept wondering who had eaten with it. I signed up for diving lessons that same month."),
 ('M',"People imagine you spend your days finding treasure."),
 ('F',"If only they could see us! We do find a coin now and then, and it's true there are far fewer untouched wrecks than there used to be. The bigger surprise, though, is that for every hour under water, we spend weeks at a desk or in the laboratory, cleaning, measuring and writing. And I don't hand that part over to anybody. The dive is just the beginning."),
 ('M',"What is the hardest thing about working on the seabed?"),
 ('F',"Outsiders usually guess it's the cold, and I won't pretend it's pleasant, but a good suit deals with most of that. Or they ask about sharks, which generally ignore us. For me it's the clock. At thirty metres you may only have twenty minutes, so every movement has to be planned on the boat beforehand. If something goes wrong, we come up and try again another day."),
 ('M',"Is there a discovery that means a lot to you?"),
 ('F',"We once found a small merchant ship with hardly anything valuable on board. It wasn't especially old, either. But there was a child's leather shoe, carefully repaired three times. Gold tells you about kings and wealthy owners. That shoe told me about a family that couldn't afford to throw things away."),
 ('M',"Yet you don't always bring objects to the surface. Why not?"),
 ('F',"Sometimes they're too heavy or buried too deeply, but that can usually be solved. The real question is what happens afterwards. The sea has often looked after things for centuries, and once wood or leather comes up, it starts to fall apart unless it gets expensive treatment. If we can't guarantee that, we record the object, cover it with sand and leave it where it is."),
 ('M',"Has technology made divers unnecessary?"),
 ('F',"Robots are extraordinary. They can survey an area in a morning that would have taken us a whole summer, and they reach depths where no person could go. I've seen one knock into a wall of timber, so they can be clumsy, but they're improving. When something delicate has to be freed from the mud, I still want a trained hand. So they've changed our job rather than taken it."),
 ('M',"Finally, what advice would you give a young person who is keen to follow you?"),
 ('F',"Learn to dive, of course, and by all means volunteer on a boat if you get the chance, but don't start there. Get a solid training in archaeology or conservation first. I can teach a good archaeologist to dive much more quickly than I can teach a good diver to think like an archaeologist."),
 ('M',"Ines Carvalho, thank you very much.")],
 q=[
 _q('According to Ines, what first led her towards a career in underwater archaeology?','handling an everyday object while doing a temporary job for a museum',['researching the routes of ancient traders as part of her history degree','spending her childhood by the sea and imagining what lay under it'],'inference',
    "Deniz kenarında büyümemiş, ödevi sıkıcıymış; dönüm noktası kaşık: \"if I hadn't been handed a sailor's wooden spoon\"."),
 _q('What does Ines say surprises people when they learn what her work is really like?','how much of her time is spent on tasks that are done on dry land',['how few wrecks are left which nobody else has explored before','how seldom the divers come across anything made of precious metal'],'gist inference',
    "Az batık kalması doğru ama asıl şaşırtıcı olan: \"for every hour under water, we spend weeks at a desk or in the laboratory\"."),
 _q('Which aspect of working on the seabed does Ines personally find the most difficult?','having so little time in which to do what she has planned',['staying warm enough to use her hands in freezing water','keeping calm when large sea creatures come close to the team'],'detail',
    "Soğuğu giysi çözüyor, köpekbalıkları ilgilenmiyor; \"For me it's the clock\"."),
 _q('Why does the child\'s shoe from the merchant ship matter so much to Ines?','It showed her how people with very little money managed their lives.',['It was far older than anything else she had recovered from a wreck.','It helped her to work out how rich the owner of the ship had been.'],'inference',
    "Üç kez onarılan ayakkabı yoksul bir aileyi anlatıyor: \"couldn't afford to throw things away\"."),
 _q('In what circumstances does Ines decide to leave an object where it is on the seabed?','when her team cannot be sure that it will be properly looked after',['when it is so heavy that the equipment on the boat cannot lift it','when the sea has already damaged it too badly for it to be studied'],'detail unless-provided',
    "Ağırlık genelde çözülüyor; belirleyici olan sonraki bakım: \"If we can't guarantee that\"."),
 _q('How does Ines feel about the use of robots in underwater archaeology?','She values what they can do but still thinks people are needed.',['She thinks they are too clumsy to be allowed close to any wreck.','She fears that they will soon leave divers like her without work.'],'attitude',
    "Hızlı ve derine iniyorlar ama hassas iş için insan eli istiyor: \"changed our job rather than taken it\"."),
 _q('What does Ines recommend that a young person should do first if they want her job?','become properly qualified in a subject that deals with the past',['take as many diving courses as they can while they are still young','gain practical experience by helping out on a boat without pay'],'detail',
    "Dalış ve gönüllülük iyi ama başlangıç değil: \"Get a solid training in archaeology or conservation first\"."),
 ])

L4=dict(title='A Short History of Salt',sc=[('F2',
 "Good morning. Today I'd like to talk about something you probably have on your kitchen table and rarely think about: salt. "
 "For most of history it was far more than a way of adding flavour. Before fridges, it was vital for keeping meat and fish through the winter, because salt draws water out of food, and the bacteria that spoil it find it much harder to grow. "
 "People went to great lengths to get it. At Hallstatt, in the mountains of Austria, miners were digging for salt more than three thousand years ago. The salt has preserved their tools and even pieces of their clothing, which is wonderful for archaeologists. "
 "In Africa, long lines of camels carried heavy slabs of salt across the Sahara to trading cities such as Timbuktu. "
 "Salt has also left its mark on the map. The name of the city of Salzburg means salt castle. "
 "And it's left a mark on language. The English word salary comes from the Latin word for salt. You may have heard that Roman soldiers were actually paid in salt, but historians have found no good evidence for that, so please don't repeat it in your essays. "
 "Because everyone needed salt, governments found it very easy to tax. The French salt tax was deeply hated in the years before the Revolution. Much later, in 1930, Gandhi led a march to the coast to protest against British control of salt in India. It lasted 24 days, and thousands of people joined along the way. "
 "Finally, if you'd like to see salt history for yourselves, visit the Wieliczka mine in Poland. It's been worked since the thirteenth century, and deep underground there's a whole chapel carved out of salt, lights and all.")],
 notes=[
 ('Salt preserves food because it removes ___ from it.',['water'],"\"salt draws water out of food\".",['warmth','wheat']),
 ("At Hallstatt, salt has preserved tools and bits of the miners' ___ .",['clothing'],"\"pieces of their clothing\".",['closets','clogs']),
 ('Slabs of salt were taken across the Sahara by ___ .',['camels'],"\"long lines of camels\".",['cattle','cannons']),
 ("Salzburg's name means 'salt ___'.",['castle'],"\"means salt castle\".",['cattle','council']),
 ("The word 'salary' comes from the ___ word for salt.",['Latin'],"\"the Latin word for salt\"; askerlere tuzla ödeme yapıldığı ise kanıtlanmamış.",['Latvian','satin']),
 ("Gandhi's protest march of 1930 lasted ___ days.",['24'],"\"It lasted 24 days\".",['34','21']),
 ('Deep in the Wieliczka mine there is a ___ made of salt.',['chapel'],"\"a whole chapel carved out of salt\".",['channel','chapter']),
 ])

L5=dict(ins='Beş kişi ailesinden kalan bir eşyayı ve onun kendisi için anlamını anlatıyor. Her konuşmacı için doğru seçeneği seç.',speakers=[
 ('F',"I've got my grandmother's sewing machine. It's worth next to nothing, and I can't even sew a button on properly, so don't imagine I'm carrying on a family skill. People told me it would make me sad, but it doesn't really. She arrived in this country with two suitcases and fed four children by making clothes at night. When a job application is rejected or an exam goes badly, I sit beside it for a minute, and then I have another try.",
  'finding the strength to carry on by remembering what another person managed',"Başarısızlık anında makinenin yanına oturup yeniden deniyor; büyükannesinin direnci ona güç veriyor: \"then I have another try\"."),
 ('M',"My father left me his watch. Everyone assumes it must remind me of him, and it does, but then so do plenty of things, like the smell of paint. It isn't even accurate. What I value is what I have to do with it. Every Sunday evening he wound it at the kitchen table, never in a hurry. Now I do the same, and for those few minutes I don't check my phone, answer anyone or think about Monday.",
  'being given a regular reason to stop rushing and enjoy a quiet moment',"Saati kurarken telefona bakmıyor, pazartesiyi düşünmüyor; yani düzenli bir durma anı: \"for those few minutes\"."),
 ('F2',"It's a recipe book, falling apart and covered in stains. Frankly, the dishes are nothing special, and some of the stories written beside them are certainly exaggerated. The treasure is in the margins, where my great-grandmother, my grandmother and my mum have all scribbled notes, often arguing about the amount of sugar. When I read it, they don't seem so far away. I've started adding my own comments underneath, usually to say that they're all wrong.",
  'feeling able to join in a discussion that has continued for many years',"Üç kuşak kenarlarda tartışmış, şimdi kendisi de not ekliyor: \"adding my own comments\"."),
 ('M2',"My grandfather's accordion lives in my flat. As a child I was told that he was a quiet, serious man who worked in a bank, and nobody had made that up, because he did. But when my aunt handed me the instrument, she mentioned that he'd played at weddings every weekend and kept people dancing till dawn. I've thought about him quite differently since. I can't play a note yet, although I'm taking lessons.",
  'realising there was much more to someone than had ever been mentioned',"Anlatılan yanlış değilmiş ama eksikmiş; düğünlerde çaldığını öğrenince dedesini farklı görüyor: \"quite differently\"."),
 ('F3',"We have a ring that's supposed to have been a present from a sea captain to some brave ancestor of ours. My uncle finally had it examined, and the stone turns out to be glass, made long after the captain died. We were a bit shocked, and then we couldn't stop laughing. I haven't thrown it away. I wear it to job interviews and on other days when someone's likely to tell me something wonderful.",
  'being reminded not to accept an attractive story without asking questions',"Kaptan hikayesi yanlış çıkmış; yüzüğü birinin harika bir şey anlatacağı günlerde takıyor: \"tell me something wonderful\"."),
 ])

R1=[
 _q('A visitor comes in at three o\'clock on a Wednesday. What can she do?','use the copies but not have any originals brought out',['order original papers to be brought to her before five','read original papers that she has ordered by email that day'],'inference',
    "Orijinaller 14.00'e kadar istenmeli, e-postayla sipariş en az bir gün önceden; salon 17.00'ye kadar açık: \"Copies on open shelves: any time\".",
    x='ARCHIVE READING ROOM\nTuesday to Saturday, 10 am – 5 pm\nOrder original papers before 2 pm\nor by email at least a day ahead.\nCopies on open shelves: any time',xi='xb23-t1',xk='door',
    xc="L('M40 8 q-18 -10 -36 0 v32 q18 -10 36 0 q18 -10 36 0 v-32 q-18 -10 -36 0 v32')"),
 _q('On a very windy day in August, what will a seven-year-old visitor be able to do?','see the view from the windows on the second floor',['climb to the roof while holding an adult\'s hand','climb to the roof if a guard goes up as well'],'inference',
    "Rüzgarda çatı kapalı; ayrıca 8 yaş altı çatıya çıkamıyor. İkinci kat açık: \"The second floor stays open then\".",
    x='CASTLE TOWER\nThe roof is closed in strong winds.\nThe second floor stays open then.\nNo children under 8 on the roof.\nLast climb 30 minutes before closing.',xi='xb23-t2',xk='post'),
 _q('What may a visitor do in the Painted Chamber?','make a drawing of the animals on the walls',['take photographs if the flash is turned off','stay behind to look after the group has left'],'detail',
    "Fotoğraf yalnızca giriş mağarasında; boyalı odada her türlü fotoğraf yasak ama çizim serbest: \"Sketching is welcome\".",
    x='CAVE TOURS\nEntrance Cave: photos allowed, no flash\nPainted Chamber: no photos of any kind\nSketching is welcome, pencils only.\nPlease stay with your guide.',xi='xb23-t3',xk='board'),
 _q('Who is allowed to hold the objects on a Saturday afternoon?','a person who has washed and dried both hands',['a person who is wearing clean cotton gloves','a person who has booked a morning lesson'],'detail inference',
    "Eldiven istenmiyor, eller yıkanıp kurutulmalı; sabahlar okul gruplarına ayrılmış: \"wash and dry your hands first\".",
    x='PLEASE DO TOUCH\nSaturdays, 1 pm – 4 pm\n(mornings are for school groups)\nNo gloves. Wash and dry your hands first.\nHold each object over the table.',xi='xb23-t4',xk='paper'),
 _q('It is windy today. How can a family who have not booked see the wreck?','by paying in cash for the ten o\'clock boat',['by booking online for the two o\'clock boat','by paying by card for the ten o\'clock boat'],'inference',
    "Rüzgarlı günde yalnızca 10.00 teknesi kalkıyor; teknede yalnızca nakit geçiyor, internetten satış bir önceki akşam bitiyor.",
    x='BOATS TO THE WRECK\nDaily at 10, 12 and 2\nWindy days: 10 o\'clock boat only\nBook online by 6 pm the day before.\nTickets on board: cash only',xi='xb23-t5',xk='pool'),
 _q('Which volunteer will be given a free lunch?','a student who works from nine until four',['a parent who helps only during the morning','a child of ten who comes with a relative'],'inference',
    "Öğle yemeği yalnızca tam gün çalışanlara veriliyor; 12 yaş altı kabul edilmiyor: \"Free lunch for full-day helpers only\".",
    x='DIG WITH US\nNo experience needed. Ages 12 and over.\nUnder-16s must bring an adult.\nHalf day: 9–12. Full day: 9–4.\nFree lunch for full-day helpers only.',xi='xb23-t6',xk='stand'),
 _q('What can a passenger with a day ticket do?','get off to visit a village and continue later',['bring a large dog without paying anything extra','use the ticket again on the following morning'],'detail',
    "Bilet gün boyu geçerli ve istasyonlarda inip binilebiliyor; köpek için £2 ödeniyor: \"hop on and off all day\".",
    x='OLD MINE RAILWAY\nDay tickets: hop on and off all day\nValid on the date of purchase only\nDogs £2. Assistance dogs free.\nLast train back: 5.30 pm',xi='xb23-t7',xk='train'),
]

def _g(r,w,tg,e):return dict(right=r,wrong=w,tg=tg.split(),e=e)
R2=dict(title='The Islands That Never Were',p=[
 "We tend to assume that every corner of the planet has been mapped. Yet for centuries, charts have (1) ______ islands that nobody could ever set foot on. Some were born from legend. Hy-Brasil, said to lie west of Ireland, (2) ______ on maps for hundreds of years, and several expeditions set (3) ______ to look for it.",
 "Other phantoms had more ordinary origins. A sailor might (4) ______ a low cloud or a floating mass of rock for land, or simply record the wrong position. Once an island had been printed, mapmakers usually copied it from one another, since it was risky to remove something that might (5) ______ a danger to ships.",
 "The most famous modern case is Sandy Island, in the Coral Sea. A whaling ship reported it in 1876, and it was (6) ______ shown on some maps well into the twenty-first century. In 2012, a team of Australian scientists noticed that their ship's charts did not agree (7) ______ other data, so they sailed to the spot. They found nothing but open ocean, more than a kilometre (8) ______. The news caused a sensation: in an age of satellites, an island had been (9) ______ out of existence by simply going to have a look."],
 gaps=[
 _g('displayed',['exposed','performed','appeared'],'collocation vocab',"Haritalar adaları \"gösterir\": \"charts have displayed islands\"."),
 _g('appeared',['entered','revealed','consisted'],'vocab verb-prepositions',"\"appear on a map\" haritada yer almak; \"revealed\" ve \"entered\" burada uymaz, \"consisted\" of ile kullanılır."),
 _g('sail',['road','travel','voyage'],'collocation',"Kalıp: \"set sail\" (denize açılmak)."),
 _g('mistake',['confuse','misunderstand','believe'],'collocation verb-prepositions',"Kalıp: \"mistake A for B\"; \"confuse\" ise with alır."),
 _g('represent',['stand','result','happen'],'vocab collocation',"Kalıp: \"represent a danger to\" (tehlike oluşturmak); diğer fiiller bu nesneyle kullanılmaz."),
 _g('still',['yet','already','ever'],'still-yet-already',"21. yüzyıla kadar süren durum: \"was still shown\"."),
 _g('with',['to','on','for'],'verb-prepositions',"Veriyle uyuşmak: \"agree with\"."),
 _g('deep',['depth','low','deeply'],'word-formation collocation',"Ölçü + sıfat: \"more than a kilometre deep\"."),
 _g('wiped',['cleaned','polished','brushed'],'collocation phrasal-types',"Kalıp: \"wipe something out of existence\"."),
 ])

R3=dict(title='Saving the Pictures That Moved',p=[
 "People are often disappointed when they visit my workshop. They expect velvet seats and a beam of light, and what they find is a cold room, a long table and a woman in cotton gloves peering at a strip of film through a magnifying glass. I have been restoring old films for twenty-three years. It is slow work, and on a good day I might repair a few metres. Nobody has ever applauded me for it, which suits me perfectly well.",
 "I came to it by accident. My first job was in the accounts office of a company that stored films for television. One afternoon I was sent downstairs with a form, and found a man about to throw out a rusty tin. It smelled strongly of vinegar, which I now know is a sign that the film inside is decaying. He told me it was beyond saving, but he let me unroll the first metre. There was a street, a tram and a girl in a white hat who turned and looked straight at me. I had no idea who she was, and I couldn't bear the thought that no one would ever see her again. I asked if I could keep the tin, and he seemed glad to be rid of it.",
 "Much of what was made in the silent era has already disappeared. Early film was printed on a material that could catch fire very easily, and studios saw little reason to keep pictures that had finished earning money. Some were destroyed deliberately, to recover the silver in them. So when a collector rings to say there are reels in his late aunt's barn, I put my coat on. Most of those trips end in disappointment, but not all of them.",
 "The hardest part of the job is not the damage itself but knowing when to stop. With modern software I could remove every scratch, sharpen every face and add colours that the original audience never saw. Clients sometimes ask for exactly that. I understand why, but I refuse. A film from 1915 should look like a film from 1915, well cared for. My task is to take away the harm that time has done, not to improve on the director.",
 "Last spring we showed a comedy that had been missing for ninety years, pieced together from two incomplete copies, one found in Argentina and one in a Norwegian school. I had watched it hundreds of times, frame by frame, and no longer found it remotely funny. Then, five minutes in, a boy behind me began to laugh so much that he got hiccups. I had to pretend there was something in my eye."],
 q=[
 _q('What does the writer suggest about her workshop?','It is much less glamorous than people imagine.',['It is too small for the number of visitors.','It was once used as a cinema.','It is where new films are first shown.'],'inference',
    "Beklenen kadife koltuklar yerine soğuk oda ve uzun masa: \"a cold room, a long table\"."),
 _q('Why was the writer first sent downstairs?','to deliver a document',['to throw away a damaged tin','to find out what was causing a smell','to help with repairing a film'],'detail',
    "Elinde bir formla gönderilmiş: \"sent downstairs with a form\"."),
 _q('What made the writer want to save the film?','a feeling that a stranger should not be forgotten',['the discovery that it showed a relative','the chance that it might be worth a lot of money','a wish to learn about old trams'],'attitude inference',
    "Tanımadığı kızı bir daha kimsenin görmeyeceği düşüncesine dayanamamış: \"no one would ever see her again\"."),
 _q('According to the third paragraph, one reason why films were lost is that','companies saw no further profit in them.',['audiences complained about their quality.','the silver on them slowly damaged them.','collectors refused to hand them over.'],'detail',
    "Para kazandırmayı bitiren filmleri saklamak için neden görmemişler: \"had finished earning money\"."),
 _q('What does the writer find hardest about her work?','deciding how far a restoration should go',['learning to use the latest software','repairing the worst kinds of damage','finding clients who are willing to pay'],'gist',
    "Zor olan hasar değil, nerede duracağını bilmek: \"knowing when to stop\"."),
 _q('When the writer says "not to improve on the director", she means that she','should not add things the original never had.',['should not criticise the way a film was made.','is not as talented as the people who made films.','needs permission before changing anything.'],'reference vocab',
    "Orijinalde olmayan renk ve keskinlik eklemeyi reddediyor: \"colours that the original audience never saw\"."),
 _q('How did the writer react at the screening last spring?','She was deeply moved by a child\'s enjoyment.',['She was annoyed by the noise behind her.','She found the comedy as funny as ever.','She was upset that the copy was incomplete.'],'attitude inference',
    "Çocuğun kahkahası onu ağlatacak gibi olmuş: \"something in my eye\"."),
 ])

R4=[
 dict(people=[
  ("The Demir family: The Demirs have recently moved into a house built around 1900 and are curious about who lived there before them. Both parents work from Monday to Friday. Their two children, aged eight and eleven, are keen to come along. As none of them has ever used old documents, they hope somebody will show them how to begin.",
   'County Record Office',"Cumartesi açık, ev kayıtları var, çocuklar kabul ediliyor ve arşivci ilk adımları gösteriyor: {X}. City Library hafta sonu kapalı."),
  ("A history club: Nine members of a club for retired people are preparing a booklet about the great dock strike of the 1960s. Newspaper reports are not enough for them; they want the memories of people who were there. They have more free time than money, so they are happy to give something in return. Two members cannot manage stairs.",
   'Voices Project',"Grevi yaşayan işçilerin kayıtları var, ücret yerine yazıya dökme isteniyor ve her şey zemin katta: {X}. City Library yalnızca basılı haber sunuyor."),
  ("Lena: Lena wants to discover when her great-grandfather left the country by ship, something her relatives have never agreed about. She now lives on the other side of the world, so a visit is out of the question. She can only search late at night, and she refuses to take out a monthly subscription just to look up one person.",
   'Harbour Lists Online',"Yolcu listeleri ücretsiz, dünyanın her yerinden ve her saatte aranabiliyor: {X}. Diğerlerine bizzat gitmek gerekiyor."),
 ],texts=[
  ('County Record Office',"Our strong rooms hold maps, tax books and house records, some going back three hundred years, which can often tell you who once slept under your roof. We open from Tuesday to Saturday. Newcomers of all ages are welcome, and an archivist is always on duty to guide your first steps. Children can try reading old handwriting at a special table while adults work. Documents are too delicate to leave the building, and very few have been copied, so you will need to come in person. The reading room is on the second floor, and unfortunately there is no lift."),
  ('City Library',"The local history room is a treasure for anyone curious about the past. Street directories list who lived at each address, and our newspaper collection covers every important event in the city, including fires, floods and strikes. Photographs show how whole neighbourhoods have changed. Staff are delighted to help beginners, and families are welcome to explore together. A lift takes you directly to the room. Visits are free and no appointment is needed, although a small charge is made for copies. We are open from nine to five, Monday to Friday, and closed all weekend."),
  ('Voices Project',"History is not only written down. We have recorded hundreds of hours of interviews with former dock and factory workers, many of whom describe the strikes they took part in. Anyone may listen in our ground-floor office after joining as a volunteer. There is no fee; instead, members are asked to type out one recording each month. We are open on weekday mornings and also on Saturdays, when tea is served and children are welcome. Recordings cannot be heard from home, since the speakers agreed that they should stay in the building."),
  ('Harbour Lists Online',"Was one of your relatives among the million passengers who sailed from our port between 1850 and 1950? Type in a name and you will see the ship, the date of departure and where it was going. The website never closes, can be visited from anywhere in the world and costs nothing to use. You will also find photographs of the docks as they once looked. Please understand that we are a very small team. We cannot answer individual questions or carry out research for you, and we hold no records about people who arrived."),
 ]),
 dict(people=[
  ("Jonas: Jonas would like a book about a real expedition, written by somebody who actually went on it. Serious accounts of suffering do not appeal to him, as he likes a story that makes him laugh. He reads on the bus on his way to work, so he wants something that he can finish within a week or two without carrying anything heavy.",
   'Frozen Feet',"Sefere katılan aşçının günlüğü, komik ve kısa: {X}. The Long White Silence tanık anlatımı ama ciddi ve çok uzun."),
  ("Aisha: Aisha is looking for a birthday present for her nephew, who is ten. He enjoys true stories but gives up quickly if he sees pages of solid text. She hopes to find something with plenty to look at, which also introduces him to people whose part in exploration is not usually mentioned in school lessons.",
   'Who Else Was There?',"Çocuklar için kısa, bol resimli, adı pek anılmayan kişileri anlatan gerçek hikayeler: {X}."),
  ("Victor: Victor has bought an old map at a market and now wants to understand how such things were made before modern technology. He would like the explanation to come from someone who has studied the subject. He knows nothing about mathematics or measuring, and he is not particularly interested in exciting tales of adventure.",
   'Lines on Paper',"Harita tarihçisi, ön bilgi gerektirmeden ölçüm yöntemlerini adım adım anlatıyor: {X}."),
 ],texts=[
  ('Frozen Feet',"Why should anyone care what a ship's cook thought? Read his diary and you will see. This young man sailed to the far south with a famous crew, and while the officers wrote solemnly about courage, he complained about frozen potatoes, leaking boots and the captain's snoring. His entries are short, rarely more than a page, and often very funny. The publisher has added a map and a few notes but has otherwise left his words alone. At barely a hundred and twenty pages, this small paperback slips easily into a coat pocket, and you will be sorry when it ends."),
  ('Who Else Was There?',"Everyone has heard of the great explorers, but who carried the bags, found the path and talked to the villagers? This lively collection brings local guides, interpreters and porters out of the shadows. Every account is true and takes up only two pages, most of which is filled with large colourful illustrations, maps and photographs of equipment. The author, a former teacher, explains difficult words as she goes along and ends each chapter with a question to think about. Ideal for readers of eight to twelve, it is also likely to teach their parents a thing or two."),
  ('Lines on Paper',"How did people draw coastlines and measure mountains before there were aircraft or satellites? A university historian who has spent thirty years among old maps answers this question step by step. Each method is introduced through a simple example, technical words are explained when they first appear, and clear diagrams show how the instruments worked. You need no background at all, only curiosity. Readers looking for shipwrecks and wild animals should look elsewhere, but those who want to know what lies behind the lines will never see an atlas in the same way again."),
  ('The Long White Silence',"The leader of a polar expedition describes, in his own words, the two winters that he and his men spent trapped in the ice. It is a serious, detailed and often deeply moving record of hunger, illness and patience, with tables of temperatures and a chapter on how the team's charts were drawn. There are some fine photographs, although they are grouped together in the middle. The book runs to more than six hundred large pages and weighs about as much as a small cat. Do not expect light relief, but the determined reader will be richly rewarded."),
  ]),
]

R5=dict(title='Raising the Vasa',parts=[
 dict(p=["In August 1628, the Swedish warship Vasa set out on its first voyage. Sweden was at war with Poland, and King Gustav II Adolf wanted a vessel that would show the world how powerful his country had become. Crowds gathered in Stockholm to admire his magnificent new ship, with its many guns and hundreds of sculptures, which were originally painted in bright colours. (1) ______ Water poured in through the open gun ports, and the ship sank after travelling only about 1,300 metres. Some of those on board lost their lives.",
         "An inquiry began almost at once. The captain was questioned, but in the end nobody was punished. The chief shipbuilder, who might have had much to explain, had died before the work was finished. Today the main cause is clear: the problem lay in the design. The upper part of the ship, which carried two rows of heavy guns, was too heavy for the narrow body below the water. (2) ______ There had even been a warning. According to the inquiry, sailors had tested the ship in the harbour by running from side to side, and the test was stopped because it rolled so badly.",
         "Most of the valuable bronze cannons were recovered by divers a few decades later, using a simple diving bell, but the ship itself was gradually forgotten. Then, in the 1950s, a researcher called Anders Franzén became determined to find it. He spent years studying old documents and searching the harbour from a small boat. His tool was a simple weighted tube that cut small samples from whatever lay on the bottom. (3) ______ Divers soon confirmed that he had found the Vasa, standing almost upright in the mud."],
  gaps=[("Yet it had barely left the quay when a gust of wind made it lean sharply to one side.","(1): \"Yet\" görkemli görünüşle zıtlık kurar; sonraki cümlede içeri dolan su bu yana yatmanın sonucu."),
        ("As a result, even a moderate breeze was enough to put it in serious danger.","(2): \"As a result\" üst kısmın fazla ağır olmasının sonucunu verir."),
        ("One day in 1956, it came up holding a piece of blackened oak.","(3): \"it\" örnek alan boruyu, meşe parçası da batığı gösterir.")],
  extra="Problems of this kind are very rare in modern shipbuilding."),
 dict(p=["Finding the ship was one thing; lifting it was quite another. Nobody had ever raised such a large and old wreck in one piece, and many people doubted that the timber was strong enough to survive the move. Over two years, divers dug six tunnels under the hull, working in cold, dirty water where they could see almost nothing. It was dangerous work, since thousands of tonnes of wood and mud lay directly above their heads. (1) ______ These were attached to two large floating platforms on the surface, and in 1959 the ship was moved, stage by stage, into shallower water.",
         "Before the final lift, divers had to close the holes left by the guns and by iron bolts that had rusted away. Then, on 24 April 1961, the Vasa broke the surface, 333 years after it had sunk. The wood was remarkably well preserved, partly because the water of the Baltic contains little salt. (2) ______ Inside the hull, archaeologists found clothes, tools, coins and the remains of some of the people who had sailed on it, all of which have revealed a great deal about daily life at the time.",
         "However, the ship could not simply be left to dry, or the timber would have shrunk and cracked. For seventeen years it was sprayed with a chemical called polyethylene glycol, which slowly took the place of the water inside the wood. (3) ______ Even now, experts check the ship carefully, because it is still slowly changing. It stands in its own museum, opened in 1990, where more than a million people a year come to see it."],
  gaps=[("Through these passages they then pulled thick steel cables.","(1): \"these passages\" tünelleri gösterir; sonraki \"These\" halatlardır."),
        ("This means that the worms which usually destroy wooden wrecks cannot live there.","(2): \"This\" sudaki az tuzu, \"there\" Baltık'ı gösterir."),
        ("Only when this treatment had ended could the long process of drying it begin.","(3): \"this treatment\" püskürtme işlemini gösterir; kurutma ondan sonra başlayabilir.")],
  extra="This is why so many maritime museums are built close to the sea."),
 ])

S=dict(intro="Hello, my name is Elif and I come from Çanakkale, a city by the sea with a very long history. At the moment I am in my final year at university, where I study tourism. I chose it because I have always enjoyed meeting people and explaining things to them. At weekends I work as a volunteer guide at a small local museum, which has taught me to speak in front of strangers without feeling nervous. In my free time I like walking, taking photographs of old doors and windows, and reading novels set in the past. I am not very sporty, but I am trying to swim twice a week. As for the future, I would love to lead cultural tours, although I know that the competition is strong. Before that, I plan to improve my English and perhaps learn some Italian, so that I can work with visitors from different countries. My family think this is a sensible plan, although my brother says I will simply be paid to talk all day. I would also like to travel more, because I believe that seeing places with your own eyes is quite different from reading about them.",
 pics=[('xb23-s-1','Bir müzede bir grup, rehber eşliğinde cam vitrindeki eserlere bakıyor.','A group of visitors in a museum listening to a guide beside objects in glass cases.'),
       ('xb23-s-2','Açık havada iki kişi arkeolojik kazıda toprağı temizliyor.','Two people working outdoors at an archaeological dig, uncovering pottery in the ground.')],
 pic_q='Look at the two pictures. They show two ways of learning about the past. Describe them. Then say which one you would prefer for a school trip, and why.',
 pic_model="Both pictures show people who are discovering something about the past, but they are doing it in very different ways. In the first picture, a small group is standing in a museum while a guide explains some objects in glass cases. It looks calm and comfortable, and the visitors can learn a lot in a short time. In the second picture, two people are kneeling on the ground at an archaeological dig. They are using small tools to uncover a broken pot, so they are actually touching history, whereas the museum visitors can only look. For a school trip, I would choose the dig, because students usually remember what they have done themselves. It would also show them how much patience is needed to find even one small piece. However, it might be difficult if the weather were bad or if the class were very large.",
 op_q='Some people say that money spent on studying the past should be spent on solving today\'s problems instead. What is your opinion?',
 gq=['What can the past teach us about problems today?','Who should pay for museums and research?','Is there anything from your area that should be protected?'],
 op_model="In my opinion, we should not have to choose one or the other. It is true that hospitals, schools and housing are more urgent than an old wall or a few coins, and when a country is in crisis, research may have to wait. On the other hand, the past often helps us to understand the present. For example, by studying how earlier societies dealt with floods or disease, we can avoid repeating some of their mistakes. Heritage also gives people a sense of where they belong, and it brings visitors who support local businesses. That is why I think governments should keep funding it, although they could share the cost with private sponsors and ticket sales. To sum up, looking after the past is not a luxury, provided that basic needs are met first.")

X={'id':'b2-3','lv':'B2','t':'Sınav 3','duzen':2,'L1':L1,'L2':L2,'L3':L3,'L4':L4,'L5':L5,'R1':R1,'R2':R2,'R3':R3,'R4':R4,'R5':R5,'S':S}
