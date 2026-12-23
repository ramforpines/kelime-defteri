# B2 Sınav 3: Tarih ve keşif. Odak (B2) kelimeleri:
# being county via mass actual fund session upper steel era strike advance aircraft display crisis struggle
# reserve register accurate assume revolution existence origin relief rid barely rush harm shock silence flash
# reveal whereas crack delay vital pace valid hook heritage extraordinary gorgeous sum trap satellite courage
# darkness bat recover spare passage tunnel wound dig wealthy patience cave beside preserve trace cancel restore
# bare spray treasure scratch urgent lean peer dive unfortunate brass shallow magnificent differ chapel helmet
# clerk dock expose delight rub wreck polar float impress coral lively decay deliberate spoil telescope torch
# upright stain gradual miner archaeology blur numb coastline glamorous blurred bead clumsy newcomer kneel snore
# scribble
def _q(q,right,wrong,tg,e,**kw):return dict(q=q,right=right,wrong=wrong,tg=tg.split(),e=e,**kw)
def _im(n,*names):return {t:'xb23-l1%s-%s'%(n,f) for t,f in (x.split(':') for x in names)}

L1=[
 _q('What did the girl find in the attic?','a compass',['a telescope','a map'],'detail',
    "Harita yokmuş, dürbün sandığı şey de başka çıkmış: \"a little brass compass, and the needle still moves\".",
    sc=[('F',"You'll never guess what was in Grandpa's attic. I was hoping for a treasure map, but no luck."),('M',"Was it that telescope he always talked about?"),('F',"I thought so when I saw the round metal case, but it's a little brass compass, and the needle still moves!")],
    im=_im('a','a compass:compass','a telescope:telescope','a map:map')),
 _q('Which object did the man find most interesting?','a necklace',['a helmet','a clay pot'],'detail attitude',
    "Miğfer hayal kırıklığı, çömlek sıradan; asıl etkileyen \"the necklace\".",
    sc=[('F',"So, what was the highlight of the museum? The famous helmet?"),('M',"To be honest, it was smaller than I'd expected. And I've seen plenty of clay pots before. But there was a necklace made of tiny blue beads, and I couldn't stop looking at it.")],
    im=_im('b','a necklace:necklace','a helmet:helmet','a clay pot:pot')),
 _q('How will the students get to the ruins?','by boat',['by bicycle','on foot'],'detail',
    "Bisiklet iptal, yürüyüş yolu kapalı: \"we're going across the lake by boat\".",
    sc=[('M2',"Listen, everyone. I know we planned to cycle to the ruins, but the bike shop can't supply enough bikes. The footpath is closed after the storm, so walking there isn't possible either. Instead, we're going across the lake by boat.")],
    im=_im('c','by boat:boat','by bicycle:bike','on foot:walk')),
 _q('What is the problem at the excavation today?','strong wind',['heavy rain','great heat'],'detail',
    "Yağmur dün gece durmuş, sıcak değil; sorun rüzgar: \"the wind keeps blowing sand back into the trenches\".",
    sc=[('F2',"How's the dig going? I heard it poured there."),('M',"That was last night, and the ground's dry already. It isn't even very hot today. The trouble is that the wind keeps blowing sand back into the trenches we've just cleared.")],
    im=_im('d','strong wind:wind','heavy rain:rain','great heat:heat')),
 _q('Where did the woman find the old letter?','inside a book',['under the floor','in a coat pocket'],'detail',
    "Döşemenin altında yalnızca toz, ceket cepleri boş; mektup \"between the pages of a cookery book\".",
    sc=[('M',"Did the builders find that letter when they lifted your floorboards?"),('F',"No, all they found there was dust. And I'd already checked the pockets of my great-aunt's coats. It dropped out from between the pages of a cookery book while I was packing.")],
    im=_im('e','inside a book:book','under the floor:floor','in a coat pocket:coat')),
 _q('What time will the castle tour start today?','11.15',['10.00','10.30'],'detail numbers-dates-time',
    "Normalde 10.00, rehber 10.30 sanmıştı; bugün \"a quarter past eleven\".",
    sc=[('F',"Welcome to the castle. The tour normally begins at ten, and I'd hoped to start at half past today, but our guide's train has been delayed. We'll now set off at a quarter past eleven, so do enjoy the gardens meanwhile.")],
    im=_im('f','11.15:1115','10.00:1000','10.30:1030')),
 _q('What does the old photograph show his grandmother doing?','riding a motorbike',['riding a horse','rowing a boat'],'detail',
    "At ailede anlatılan hikaye, kürek çeken ise kardeşi; fotoğrafta \"she's on an enormous motorbike\".",
    sc=[('M3',"I've found a wonderful photo of my grandmother, aged about twenty. We'd always heard she rode horses, and her sister was the one who loved rowing. But in this picture she's on an enormous motorbike, grinning straight at the camera!")],
    im=_im('g','riding a motorbike:motorbike','riding a horse:horse','rowing a boat:rowing')),
 _q('What has the man forgotten to bring into the cave?','his gloves',['his torch','his notebook'],'detail',
    "Fener elinde, defter cebinde; eldivenler \"still lying on the kitchen table\".",
    sc=[('F',"Right, before we go into the cave: have you got your torch?"),('M2',"Yes, with new batteries. And my notebook's in my pocket. Oh no. My gloves are still lying on the kitchen table."),('F',"Don't worry, I've got a spare pair.")],
    im=_im('h','his gloves:gloves','his torch:torch','his notebook:notebook')),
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
 ('F',"Not at all. I was studying ancient history, and I could hardly swim. A friend needed someone to make drawings of objects that divers had brought up, and I took the job for the money. Holding a sailor's wooden spoon changed everything. I kept wondering who had eaten with it, and what had happened to him. I signed up for diving lessons that same month."),
 ('M',"People imagine you spend your days finding treasure."),
 ('F',"If only they could see us! For every hour under water, we spend weeks at a desk or in the laboratory, cleaning, measuring and writing. The dive is just the beginning, and if we skip the rest, we've simply disturbed the site."),
 ('M',"What is the hardest thing about working on the seabed?"),
 ('F',"Outsiders usually guess it's the cold, or the fear of sharks. For me it's the clock. At thirty metres you may only have twenty minutes, so every movement has to be planned in advance. I practise it in my head on the boat, and if something goes wrong, we come up and try again another day."),
 ('M',"Is there a discovery that means a lot to you?"),
 ('F',"We once found a small merchant ship with hardly anything valuable on board. But there was a child's leather shoe, carefully repaired three times. Gold tells you about kings. That shoe told me about a family that couldn't afford to throw things away."),
 ('M',"Yet you don't always bring objects to the surface. Why not?"),
 ('F',"Because the sea has often looked after them for centuries. Once wood or leather comes up, it starts to fall apart unless it gets expensive treatment. If we can't guarantee that, we record the object, cover it with sand and leave it where it is."),
 ('M',"Has technology made divers unnecessary?"),
 ('F',"Robots are extraordinary. They can survey an area in a morning that would have taken us a whole summer, and they reach depths where no person could go. But when something delicate has to be freed from the mud, I still want a trained hand. So they've changed our job rather than taken it."),
 ('M',"Finally, what advice would you give a young person who is keen to follow you?"),
 ('F',"Learn to dive, of course, but don't start there. Get a solid training in archaeology or conservation first. I can teach a good archaeologist to dive much more quickly than I can teach a good diver to think like an archaeologist.")],
 q=[
 _q('How did Ines first become involved in underwater archaeology?','She was paid to draw objects from wrecks.',['She joined a friend on a diving holiday.','She wrote about a wooden spoon for a course.'],'detail',
    "Para için çizim işi almış: \"make drawings of objects\"."),
 _q('What does Ines say about the image of her job?','Most of the work happens on dry land.',['Treasure is found less often than before.','Laboratory work is done by other people.'],'gist inference',
    "Su altındaki her saat için haftalarca masa ve laboratuvar işi: \"weeks at a desk or in the laboratory\"."),
 _q('What does Ines find most difficult under water?','the limited time available',['the low temperature','the danger from sea animals'],'detail',
    "Soğuk ve köpekbalığı başkalarının tahmini; ona göre \"it's the clock\"."),
 _q('Why was the shoe important to Ines?','It revealed something about ordinary lives.',["It proved how wealthy the ship's owner was.",'It was the oldest object she had found.'],'inference',
    "Üç kez onarılan ayakkabı yoksul bir aileyi anlatıyor: \"couldn't afford to throw things away\"."),
 _q('When does Ines leave an object on the seabed?','when it cannot be preserved properly',['when it is too deeply buried to be moved','when it has already started to fall apart'],'detail unless-provided',
    "Pahalı bakım garanti edilemiyorsa yerinde bırakılıyor: \"If we can't guarantee that\"."),
 _q("What is Ines's opinion of underwater robots?",'They help greatly but cannot replace divers.',['They are too clumsy to be used near any wreck.','They will soon make her profession disappear.'],'attitude',
    "Hızlı ve derine iniyorlar ama hassas iş için hâlâ insan eli istiyor: \"changed our job rather than taken it\"."),
 _q('What does Ines advise young people to do first?','study a related academic subject',['take as many diving courses as possible','volunteer on a diving boat'],'detail',
    "Önce arkeoloji ya da koruma eğitimi: \"Get a solid training in archaeology or conservation first\"."),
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
 ('Salt preserves food because it removes ___ from it.',['water'],"\"salt draws water out of food\"."),
 ("At Hallstatt, salt has preserved tools and bits of the miners' ___ .",['clothing','clothes'],"\"pieces of their clothing\"."),
 ('Slabs of salt were taken across the Sahara by ___ .',['camels'],"\"long lines of camels\"."),
 ("Salzburg's name means 'salt ___'.",['castle'],"\"means salt castle\"."),
 ("The word 'salary' comes from the ___ word for salt.",['Latin'],"\"the Latin word for salt\"; askerlere tuzla ödeme yapıldığı ise kanıtlanmamış."),
 ("Gandhi's protest march of 1930 lasted ___ days.",['24','twenty-four','twenty four'],"\"It lasted 24 days\"."),
 ('Deep in the Wieliczka mine there is a ___ made of salt.',['chapel'],"\"a whole chapel carved out of salt\"."),
 ])

L5=dict(ins='Beş kişi ailesinden kalan bir eşyayı ve onun kendisi için anlamını anlatıyor. Her konuşmacı için doğru seçeneği seç.',speakers=[
 ('F',"I've got my grandmother's sewing machine. It's worth very little, and I can't even sew a button on properly. But she arrived in this country with nothing and fed four children by making clothes at night. When I feel like giving up on something difficult, I look at it and think, she didn't have the luxury of stopping. Then I go back and have another try.",
  'It encourages me not to give up.',"Makine ona devam etme gücü veriyor: \"When I feel like giving up\"."),
 ('M',"My father left me his watch. People assume it must remind me of him, and it does, but what I value is the habit that came with it. Every Sunday evening he wound it, slowly, at the kitchen table. Now I do the same, and for those two minutes I stop rushing about. Nothing else in my week is as calm as that.",
  'It makes me slow down.',"Saati kurmak ona durup sakinleşme fırsatı veriyor: \"I stop rushing about\"."),
 ('F2',"It's a recipe book, falling apart and covered in stains. The dishes themselves are nothing special. The treasure is in the margins, where my great-grandmother, my grandmother and my mum have all scribbled notes, sometimes arguing with each other about the amount of sugar. It's like hearing three generations chatting in one room, and I've started adding my own comments.",
  'It lets me hear different generations talking.',"Kenar notları üç kuşağın sohbeti gibi: \"three generations chatting\"."),
 ('M2',"My grandfather's accordion lives in my flat. As a child I was told he was a quiet, serious bank clerk. Then my aunt gave me the instrument and explained that he'd played at weddings every weekend and made people dance till dawn. It completely changed my picture of him. I'd had him all wrong. I can't play a note yet, but I'm taking lessons.",
  'It showed me a new side of a relative.',"Akordeon dedesinin hiç bilmediği yönünü göstermiş: \"I'd had him all wrong\"."),
 ('F3',"We have a ring that's supposed to have been a present from a sea captain. My uncle had it examined, and it turns out the stone is glass, and it was made long after the captain died. We were a bit shocked, and then we couldn't stop laughing. I wear it to remind myself not to believe every good story.",
  'It reminds me to question family stories.',"Kaptan hikayesi yanlış çıkmış: \"not to believe every good story\"."),
 ])

R1=[
 _q('What should visitors to this room do?','keep large bags outside',['leave their coats at home','ask before using a pencil'],'detail',
    "Sırt çantaları girişteki dolaplara; kurşun kalem serbest: \"Backpacks must be left in the lockers\".",
    x='ARCHIVE READING ROOM\nBackpacks must be left in the lockers by the entrance. Only pencils may be used for taking notes. Coats may be hung on the hooks inside.',xs='sign'),
 _q('Why is Leo writing to Maya?','to change the day of their visit',['to cancel their visit to the fort','to ask her to book the tickets'],'purpose',
    "Cumartesi kapalı olduğu için pazarı öneriyor: \"Can we do Sunday instead?\".",
    x="Maya, I've just checked and the fort is shut on Saturday for repairs. Can we do Sunday instead? I've already got the tickets, and they're valid all weekend. Leo",xs='msg'),
 _q('What does the notice say about the guided walk?','Places must be reserved in advance.',['It is cancelled if the weather is wet.','Children have to pay the full price.'],'detail',
    "Önceden kayıt zorunlu; yağmurda da yapılıyor: \"Booking is essential\".",
    x='HIDDEN HARBOUR WALK\nEvery Friday at 6 pm, rain or shine. Booking is essential, as all groups are limited to fifteen. Under-twelves go free.',xs='sign'),
 _q('What is Dr Amin asking the volunteers to do?','label each find before moving on',['wash the objects as soon as they are found','stop digging until she returns'],'detail',
    "Her buluntu torbaya konup hemen etiketlenmeli: \"before you start on the next square\".",
    x="Volunteers: yesterday some bags had no labels, so we can't tell where the pieces came from. Please bag and label each find before you start on the next square. Don't wash anything. Dr Amin",xs='msg'),
 _q('What has changed at the museum?','Visitors must use stairs to reach the top.',['The top floor is closed to all visitors.','The map collection has moved downstairs.'],'detail inference',
    "Asansör bozuk, harita galerisi açık ama merdivenle: \"still open via the stairs\".",
    x="LIFT OUT OF ORDER\nThe map gallery on the top floor is still open via the stairs. If you can't manage them, staff at the desk will show you the maps on a screen.",xs='sign'),
 _q('What does Sam want Priya to do?','send him a photo she took',['lend him her history notes','come with him to the old mill'],'detail',
    "Kendi fotoğrafları bulanık, onunkini istiyor: \"Could you send me yours\".",
    x="Priya, my pictures of the old mill are all blurred and our project is due on Monday. Could you send me yours of the water wheel? I'll write the caption. Sam",xs='msg'),
 _q('What is the purpose of this announcement?','to ask the public for material',['to sell pictures of the town','to advertise a photography class'],'gist purpose',
    "Kasabadan eski fotoğraf ödünç istiyor: \"Lend us your old photographs\".",
    x='DOES YOUR FAMILY ALBUM SHOW OUR TOWN BEFORE 1970?\nLend us your old photographs for a new exhibition. We will scan them while you wait and give them straight back.',xs='sign'),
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
  ("Marta: Marta wants to find out who lived in her house a century ago. She works during the week, so she can only visit at the weekend, and she would like someone to show her how to begin.",
   'County Record Office',"e: {X}. Cumartesi açık, eski ev kayıtları var ve görevli ilk adımları gösteriyor. City Library hafta sonu kapalı."),
  ("Kofi: Kofi is writing about a factory strike of the 1960s. He wants to hear from people who were there, and he is happy to give up some time in return.",
   'Voices Project',"e: {X}. Eski işçilerle yapılan kayıtlar var ve gönüllü olarak yazıya dökme karşılığında dinlenebiliyor."),
  ("Lena: Lena is trying to trace a great-grandfather who emigrated. She lives abroad and needs to search from home, without paying a subscription.",
   'Harbour Lists Online',"e: {X}. Yolcu listeleri çevrim içi ve ücretsiz. Diğer yerlere bizzat gitmek gerekiyor."),
 ],texts=[
  ('County Record Office',"Old maps, tax books and house records, some going back three hundred years. Open Tuesday to Saturday. Newcomers are welcome: an archivist is on hand to guide your first steps. Documents must be read on the premises, as very few have been copied. Bring proof of your home address when you register."),
  ('City Library',"Our local history room holds newspapers, street directories and photographs showing how neighbourhoods have changed. Staff are delighted to help beginners find their way around. Visits are free, and no appointment is needed. Opening hours are Monday to Friday, nine to five. A small charge is made for printing and copying."),
  ('Voices Project',"We have recorded hundreds of hours of interviews with former dock, mill and factory workers about their daily lives and struggles. Members of the public may listen in our office once they have joined as volunteers, which involves typing up one recording a month. Evening sessions are available for those in work."),
  ('Harbour Lists Online',"Search the names of more than a million passengers who left our port between 1850 and 1950. The website costs nothing to use and can be visited from anywhere in the world. Please note that our small team cannot answer individual questions or carry out research on your behalf."),
 ]),
 dict(people=[
  ("Jonas: Jonas wants a book about a real journey of exploration that is told by someone who took part in it. He enjoys humour and does not want a long read.",
   'Frozen Feet',"e: {X}. Sefere katılan aşçının günlüğü, komik ve kısa. The Long White Silence de tanık anlatımı ama ağır ve uzun."),
  ("Aisha: Aisha is looking for a present for her nephew, aged ten. She wants true stories with plenty of pictures, including explorers who are not usually mentioned.",
   'Who Else Was There?',"e: {X}. Çocuklar için, resimli, gerçek ve adı unutulan rehberlerle hamalları anlatıyor."),
  ("Victor: Victor is interested in how old maps were made. He wants an expert's explanation that assumes no previous knowledge.",
   'Lines on Paper',"e: {X}. Harita tarihçisi temelden anlatıyor. Diğer kitaplar haritaların nasıl yapıldığını anlatmıyor."),
 ],texts=[
  ('Frozen Feet',"This is the diary of a ship's cook who sailed to the far south. While the officers wrote solemnly about courage, he complained about frozen potatoes and the captain's snoring. I laughed out loud again and again. At barely a hundred and twenty pages, it can be finished in an evening."),
  ('Who Else Was There?',"Every child has heard of the famous names, but who carried the bags and found the path? This collection brings local guides, translators and porters into the light. The true accounts are short and lively, with a large colourful illustration on almost every page. Ideal for readers of eight to twelve."),
  ('Lines on Paper',"A historian of maps explains, step by step, how people measured coastlines and mountains before there were aircraft or satellites. Technical words are introduced gently, and clear diagrams help. You need no background at all, only curiosity. I will never look at an atlas in the same way."),
  ('The Long White Silence',"The leader of a polar expedition describes, in his own words, the two winters his team spent trapped in the ice. It is a serious, detailed and often moving record, running to over six hundred pages. Do not expect light relief, but the patient reader will be rewarded."),
  ]),
]
R5=dict(title='Raising the Vasa',parts=[
 dict(p=["In August 1628, the Swedish warship Vasa set out on its first voyage. Crowds gathered in Stockholm to admire the king's magnificent new ship, with its many guns and painted sculptures. (1) ______ Water poured in through the open gun ports, and the ship sank after travelling only about 1,300 metres.",
         "The problem was in the design. The upper part of the ship was too heavy for the narrow body below the water. (2) ______ Most of the valuable bronze cannons were recovered by divers a few decades later, but the ship itself was gradually forgotten.",
         "In the 1950s, a researcher called Anders Franzén became determined to find it. He spent years studying documents and searching the harbour from a small boat. His tool was a simple weighted tube that cut small samples from whatever lay on the bottom. (3) ______ Divers soon confirmed that he had found the Vasa, standing upright in the mud."],
  gaps=[("Yet it had barely left the quay when a gust of wind made it lean sharply to one side.","(1): \"Yet\" hayranlıkla zıtlık kurar; sonraki cümlede içeri dolan su bu yana yatmanın sonucu."),
        ("As a result, even a moderate breeze was enough to put it in danger.","(2): \"As a result\" üst kısmın fazla ağır olmasının sonucunu verir."),
        ("One day in 1956, it came up holding a piece of blackened oak.","(3): \"it\" örnek alan boruyu, meşe parçası da batığı gösterir.")],
  extra="Similar problems are rare in modern shipbuilding."),
 dict(p=["Finding the ship was one thing; lifting it was another. Over two years, divers dug six tunnels under the hull, working in cold water where they could see almost nothing. (1) ______ These were attached to two large floating platforms on the surface, and in 1959 the ship was moved, stage by stage, into shallower water.",
         "On 24 April 1961, the Vasa finally broke the surface, 333 years after it had sunk. The wood was remarkably well preserved, partly because the water of the Baltic contains little salt. (2) ______",
         "However, the ship could not simply be left to dry, or the timber would have shrunk and cracked. For seventeen years it was sprayed with a chemical called polyethylene glycol, which slowly took the place of the water inside the wood. (3) ______ Today the Vasa has its own museum, where more than a million people a year come to see it."],
  gaps=[("Through these passages they pulled thick steel cables.","(1): \"these passages\" tünelleri gösterir; sonraki \"These\" halatlardır."),
        ("This means that the worms which usually destroy wooden wrecks cannot live there.","(2): \"This\" sudaki az tuzu, \"there\" Baltık'ı gösterir."),
        ("Only then could the long process of drying it begin.","(3): \"Only then\" kimyasal işlemin bitmesinden sonrasını anlatır.")],
  extra="This is why so many museums are built near the sea."),
 ])

S=dict(intro="Hello, my name is Elif and I come from Çanakkale, a city by the sea with a very long history. At the moment I am in my final year at university, where I study tourism. I chose it because I have always enjoyed meeting people and explaining things to them. At weekends I work as a volunteer guide at a small local museum, which has taught me to speak in front of strangers without feeling nervous. In my free time I like walking, taking photographs of old doors and windows, and reading novels set in the past. I am not very sporty, but I am trying to swim twice a week. As for the future, I would love to lead cultural tours, although I know that the competition is strong. Before that, I plan to improve my English and perhaps learn some Italian, so that I can work with visitors from different countries. My family think this is a sensible plan, although my brother says I will simply be paid to talk all day. I would also like to travel more, because I believe that seeing places with your own eyes is quite different from reading about them.",
 pics=[('xb23-s-1','Bir müzede bir grup, rehber eşliğinde cam vitrindeki eserlere bakıyor.','A group of visitors in a museum listening to a guide beside objects in glass cases.'),
       ('xb23-s-2','Açık havada iki kişi arkeolojik kazıda toprağı temizliyor.','Two people working outdoors at an archaeological dig, uncovering pottery in the ground.')],
 pic_q='Look at the two pictures. They show two ways of learning about the past. Describe them. Then say which one you would prefer for a school trip, and why.',
 pic_model="Both pictures show people who are discovering something about the past, but they are doing it in very different ways. In the first picture, a small group is standing in a museum while a guide explains some objects in glass cases. It looks calm and comfortable, and the visitors can learn a lot in a short time. In the second picture, two people are kneeling on the ground at an archaeological dig. They are using small tools to uncover a broken pot, so they are actually touching history, whereas the museum visitors can only look. For a school trip, I would choose the dig, because students usually remember what they have done themselves. It would also show them how much patience is needed to find even one small piece. However, it might be difficult if the weather were bad or if the class were very large.",
 op_q='Some people say that money spent on studying the past should be spent on solving today\'s problems instead. What is your opinion?',
 gq=['What can the past teach us about problems today?','Who should pay for museums and research?','Is there anything from your area that should be protected?'],
 op_model="In my opinion, we should not have to choose one or the other. It is true that hospitals, schools and housing are more urgent than an old wall or a few coins, and when a country is in crisis, research may have to wait. On the other hand, the past often helps us to understand the present. For example, by studying how earlier societies dealt with floods or disease, we can avoid repeating some of their mistakes. Heritage also gives people a sense of where they belong, and it brings visitors who support local businesses. That is why I think governments should keep funding it, although they could share the cost with private sponsors and ticket sales. To sum up, looking after the past is not a luxury, provided that basic needs are met first.")

X={'id':'b2-3','lv':'B2','t':'Sınav 3','L1':L1,'L2':L2,'L3':L3,'L4':L4,'L5':L5,'R1':R1,'R2':R2,'R3':R3,'R4':R4,'R5':R5,'S':S}
