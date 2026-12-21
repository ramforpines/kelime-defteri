# B1 Sınav 2'yi hocanın formatına çevirir
import os
from fmt import Q,b1,speaking
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
def sc(a,x,b,y,q):return [(a,x),(b,y),(a,q)]
SPEC={
 'pic':{'l1a':{'an aisle seat':'🚶💺','a window seat':'🪟💺','seat 24':'24'},'l1b':{'in the kitchen':'🍳🫖','on a chair':'🪑','in her coat':'🧥📱'},
   'l1c':{'The surgery is closed on Wednesday.':'🏥🔒','The doctor is not available in the morning.':'👩‍⚕️🚫🌅','The appointment has been moved to Thursday.':'📅➡️'},
   'l1d':{'the heating':'🔥🌡️','the landlord':'🧔🔑','a leak':'💧🛁'},'l1e':{'rainy':'🌧️','windy':'💨🌳','sunny':'☀️'},'l1f':{'curry':'🍛','fish':'🐟','pasta':'🍝'},
   'l1g':{'£20':'£20','£30':'£30','£45':'£45'},'l1h':{'by bus':'🚌','on foot':'🚶','by bike':'🚲'}},
 'l1':Q('l1h','How did the boy get to school today?',['on foot','by bus','by bike'],'Bisikletin lastiği patlaktı, otobüsü de kaçırdı; yürüdü.',
     sc=sc('F',"You're late! Was the bus stuck in traffic again?",'M',"No. I was going to cycle, but my tyre was flat, and then I missed the bus by a second, so I walked the whole way.",'How did the boy get to school today?')),
 'l2':[Q('l2g','What does the woman say about her new phone?',['The battery lasts longer than before.','The camera is better than she expected.','The screen is easier to read outside.'],'Kamera ve ekran aynı gibi; fark pilde.',
          sc=sc('M',"Are you pleased with your new phone?",'F',"The camera's much the same as my old one, and so is the screen, really. But I only have to charge it every two days now, which is great.",'What does the woman say about her new phone?')),
       Q('l2h','Why did the man leave the film early?',['He had to catch the last train.','He found the story rather boring.','He felt too ill to keep watching.'],'Filmi beğendi ama son tren 10.40’taydı.',
          sc=sc('F',"Did you enjoy the film? I didn't see you at the end.",'M',"I did, very much. It's just that it was nearly three hours long, and my last train was at twenty to eleven, so I had to run.",'Why did the man leave the film early?'))],
 'l3':Q('l4g','What did Priya study at university?',['music','computing','film'],"'I studied music at university'."),
 'l4':('Problem with a bike? Press the (7) ______ button at the station.',['red'],"'press the red button'."),
 'l5':dict(ins='Beş kişi neden yeni bir dil öğrendiğini anlatıyor. Her konuşmacı için bir neden seç. Her harf bir kez kullanılır.',
   sc=[('M','Speaker one.'),('M',"My company opened an office in Madrid, and they said anyone who could speak Spanish might be sent there. I signed up for a course the same week."),
       ('F','Speaker two.'),('F',"My son married a woman from Japan. Her parents don't speak much English, and I didn't want to just smile at them for the rest of my life."),
       ('M2','Speaker three.'),('M2',"I've loved Italian films since I was a student. I got tired of reading the words at the bottom of the screen and missing what was on people's faces."),
       ('F2','Speaker four.'),('F2',"When I retired, the days felt very long. A friend told me that learning something difficult keeps your mind active, so I chose German."),
       ('F3','Speaker five.'),('F3',"We go to the same Greek island every summer. I wanted to be able to order food and ask for directions without pointing at everything.")],
   opts=[['A','to get a chance to work abroad'],['B','to talk to members of the family'],['C','to enjoy films without help'],['D','to keep the brain busy'],['E','to manage better on holiday']],
   q=[{'q':'Speaker %d'%i,'a':a,'tg':['detail'],'e':e} for i,(a,e) in enumerate([('A','Madrid ofisine gönderilme ihtimali.'),('B','Gelininin ailesiyle konuşmak.'),('C','Altyazı okumaktan yorulmuş.'),('D','Emeklilikte zihni canlı tutmak.'),('E','Her yaz gittikleri Yunan adası.')],1)]),
 'r1':[Q('r1f','What must people who want to swim on Sunday do?',['go to a different swimming pool','come earlier than on other days','buy their ticket before Sunday'],'Havuz pazar günü yarışma için kapalı; Park Road havuzu açık.',x='WEST SIDE POOL\nClosed this Sunday for a competition. Park Road Pool is open as usual.'),
       Q('r1g','Why has Deniz written to Mr Aydin?',['to ask for more time to finish some work','to explain why he will miss a lesson','to say that he has already sent his project'],'Projeyi pazartesi teslim etmek için izin istiyor.',x='Mr Aydin,\nMy computer broke last night and I have lost part of my project. Could I hand it in on Monday instead of Friday?\nDeniz')],
 'r2p':'The honey has become popular with parents too, and the jars usually (7) ______ out within a day. This year the school hopes to (8) ______ a second hive, and two other schools nearby are (9) ______ of starting bee projects of their own.',
 'r2':[(['sell','run','give','leave'],'sell out = tükenmek.'),(['add','grow','rise','join'],'add a second hive = ikinci kovan eklemek.'),(['thinking','planning','deciding','wishing'],'think of doing sth.')],
 'r3':[Q('r3f','Why did the writer start learning sign language?',['She wanted to communicate with Arda.','Her mother wanted her to learn something.','She had to study it for a school course.'],"'I wanted to be able to talk to him'."),
       Q('r3g','What does the writer say about her signing now?',['She can have real conversations in it.','She is now as fast as Arda is at signing.','She only uses it with Arda and his mother.'],"'I can hold a proper conversation'.")],
 'm1':['C','G','E','B'],'m2':['F','A','H','D'],
 'person':{'q':'Ken: Ken has to do a school project about a famous ruler. He would like short episodes that are exciting to listen to.','a':'F','tg':['detail'],'e':'Ünlü hükümdarlar, kısa ve heyecanlı bölümler, okul projeleri için.'},
 'sx':'Last spring, the library moved to a bigger room to make space for them.',
 'g1':([ 'In the town of Kelby, there is a library where you can\'t borrow a single book. Instead, its shelves are full of drills, tents, sewing machines and even a popcorn maker. (1) ______',
        'The idea came from a group of neighbours who realised how many things in their homes were hardly ever used. "Most people use a drill for about fifteen minutes in its whole life," says organiser Ruth Hale. (2) ______',
        'Membership costs £10 a year, and members can borrow up to three items for a week. (3) ______ If something comes back broken, volunteers try to repair it before it goes back on the shelf.'],
       ['C','E','D','B'],['B','D','E'],['Raflardaki eşyalar → hepsi yerel halktan.','Matkap örneği → her ailenin alması saçma.','Ödünç alınan eşya → güvenli kullanım etiketi.']),
 'g2':([ 'The library has become more than a place to borrow things. (1) ______ On Saturday mornings, people bring broken lamps and toasters, and experienced volunteers show them how to fix them.',
        'Ruth hopes other towns will copy the idea. (2) ______ "You just need some space, a few volunteers and neighbours who are happy to share."',
        'The number of members has already grown from twenty to more than three hundred. (3) ______'],
       ['F','H','A','X'],['A','F','X'],['Ücretsiz atölyeler → tamir sabahları.','Başlamak sanıldığı kadar zor değil.','Üye sayısı arttı → daha büyük odaya taşındı.'])}
def apply(X):
    b1(X,SPEC,ROOT,'b12')
    pics=next(p for p in X['sec']['S']['parts'] if p['id']=='b1x2-s2')['img']
    speaking(X,'b1x2',
     "Hi, I'm Elif and I come from Bursa, a green city with a big mountain next to it. I'm twenty years old and I'm studying to be a primary school teacher. I've always enjoyed spending time with children, so it felt like the right choice for me. I live with my parents and my younger sister, and it takes me about half an hour to get to university by bus. In my free time I like drawing, and I also go swimming twice a week. At the weekend I often meet my friends in the town centre, where we drink tea and talk for hours. Last summer I volunteered at a summer camp, which was tiring but really good fun. In the future I want to teach in a small village school, because the classes are smaller and you can get to know every child. I'd also love to visit Japan one day, because I'm very interested in how schools work there.",
     pics,"Describe the two pictures. Then say whether you would repair an old bicycle or buy a new one, and explain why.",
     "In the first picture, a man and a woman are repairing a red bicycle together in the street. A little girl in a yellow dress is standing next to a red toolbox, and she seems to be watching them carefully. In the second picture, we are inside a bicycle shop. An assistant is helping a customer, and there is a row of new bikes behind them. Both pictures are about bicycles, but the first one shows people solving a problem themselves, whereas the second shows someone who may be going to spend money. I would choose to repair my old bike. The main reason is the price, because a new bicycle can be very expensive, while a new tyre or chain costs very little. It's also better for the environment if we don't throw things away so quickly. Finally, I think it's useful to learn how to fix things. However, if the bike were very old and dangerous, I would buy a new one, because safety is more important than saving money.",
     "Do you think it is better to live in a big city or a small town when you are young? Give your opinion with reasons and examples.",
     "In my opinion, a big city is usually better for young people, although small towns have their good points too. The most important reason is that a city offers more choice. For example, there are more universities and more kinds of jobs, so you don't have to move away to do what you want. There are also concerts, museums and sports clubs, and public transport makes it easy to get around without a car. You meet people from many different places, which teaches you to understand other ways of thinking. On the other hand, life in a city is expensive, and it can be noisy and crowded. In a small town, rents are lower, the air is cleaner and people know their neighbours, so you may feel safer and less lonely. That is why I think it depends on what you need at that moment. To sum up, I would choose a big city while I am studying and starting my career, and perhaps move somewhere quieter later, when I want a calmer life.")
