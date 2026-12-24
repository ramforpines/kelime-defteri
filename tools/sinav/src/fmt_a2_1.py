# A2 Sınav 1'i hocanın formatına çevirir
import os,copy
from fmt import Q,CL,nm,pictures,speaking
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
def D(name,line,q,o,e):return Q(name,q,o,e,sc=[(name_v,line_t) for name_v,line_t in line]+[(line[0][0],q)])
PIC={'l1a':{'7.15':'7:15','7.00':'7:00','8.45':'8:45'},'l1b':{'headphones':'🎧','some new CDs':'💿💿','a T-shirt':'👕'},
 'l1c':{'on foot':'🚶','in his car':'🚗','by bus':'🚌'},'l1d':{'in his bag':'🎒📱','on the sofa':'🛋️📱','on the kitchen table':'🍽️📱'},
 'l1e':{'rainy':'🌧️','sunny':'☀️','cloudy':'☁️'},'l1f':{'an apple':'🍎','a banana':'🍌','an orange':'🍊'},
 'l1g':{'bus number 6':'🚌6','bus number 16':'🚌16','bus number 60':'🚌60'},'l1h':{'swimming':'🏊','cycling':'🚲','running':'🏃'}}
L1=[D('l1f',[('F',"Would you like an apple with your lunch?"),('M',"No thanks, I had one at breakfast. Have we got any oranges?"),('F',"No, sorry, only bananas."),('M',"OK, I'll have a banana then.")],
      'What will the boy eat with his lunch?',['a banana','an apple','an orange'],'Portakal yok; muz alacağını söylüyor.'),
    D('l1g',[('M',"Excuse me, does the number six bus go to the museum?"),('F',"It used to, but not now. You need the sixteen. Don't take the sixty – that goes to the airport.")],
      'Which bus goes to the museum?',['bus number 16','bus number 6','bus number 60'],"'You need the sixteen'."),
    D('l1h',[('M',"Are you going swimming on Saturday, Jenny?"),('F',"The pool's closed this week. I thought about going for a run, but my knee hurts, so I'm going to ride my bike.")],
      'What is the girl going to do on Saturday?',['cycling','swimming','running'],'Havuz kapalı, dizi ağrıyor: bisiklete binecek.')]
L2=[D('l4f',[('F',"I wanted to buy those blue trainers, but when I went back to the shop, they only had very big sizes. So I didn't get anything.")],
      "Why didn't the woman buy the trainers?",['They did not have her size.','They were too expensive.','She did not like the colour.'],'Sadece büyük numaralar kalmıştı.'),
    D('l4g',[('M',"Hi Lucy, it's Dan. I'm at the station, but my train is half an hour late. Don't wait for me outside – go into the café and I'll find you there.")],
      'What does Dan want Lucy to do?',['wait for him in a café','meet him at the station','catch a later train'],"'Go into the café'."),
    D('l4h',[('F',"How was the museum?"),('M',"The paintings were OK, but the best part was the science room. You could touch everything and try things yourself.")],
      'What did the boy like most at the museum?',['the science room','the paintings','the museum shop'],"'the best part was the science room'.")]
L3=[Q('l3f','Why does Tom not want to use their house for the party?',['It is not big enough.','It is too expensive.','Their dad will be there.'],"Kate: 'Our house is too small'."),
    Q('l3g','Who is going to make the sandwiches?',['their mum','their grandma','Kate'],"'Mum can bring some sandwiches'.")]
NOTE_SC=[('F',"One more thing. Lessons are in the small pool, and the first lesson is on the sixth of September. Parents can watch from the café upstairs.")]
L5=dict(ins='Beş kişi hafta sonunda ne yaptığını anlatıyor. Her konuşmacı için bir etkinlik seç. Her harf bir kez kullanılır.',
  sc=[('M','Speaker one.'),('M',"On Saturday I got up early and went to the river with my dad. We sat there all morning, but we only caught two small fish."),
      ('F','Speaker two.'),('F',"I stayed at home and made a big cake for my friend's birthday. It took three hours, but it looked great."),
      ('M2','Speaker three.'),('M2',"My bedroom looked terrible, so I spent Sunday putting my clothes away and cleaning the floor."),
      ('F2','Speaker four.'),('F2',"We took the train to the city and looked at lots of shops. I bought a new jacket and some socks."),
      ('F3','Speaker five.'),('F3',"I had an important test on Monday, so I sat at my desk and read my maths book nearly all weekend.")],
  opts=[['A','went fishing'],['B','did some cooking'],['C','tidied a room'],['D','went shopping'],['E','studied for a test']],
  q=[{'q':'Speaker %d'%i,'a':a,'tg':['detail'],'e':e} for i,(a,e) in enumerate([('A','Nehirde balık tuttu.'),('B','Arkadaşına pasta yaptı.'),('C','Odasını topladı.'),('D','Şehirde alışveriş yaptı.'),('E','Sınava çalıştı.')],1)])
R1=Q('r1g','What must people do if they want to join the art club?',['give their name to Mrs Lee','come to Room 4 on Friday','pay some money this week'],'Katılmak için adını Mrs Lee’ye vermek gerekiyor.',x='ART CLUB\nStarts next Friday in Room 4.\nWant to join? Give Mrs Lee your name this week. It is free.')
# cloze: (mevcut 3 şıkka eklenen D)
EXTRA4=['pass','close','at','be','work','from']
CL2=' Baby pandas cannot see when they are born, and their eyes open (7) ______ about six weeks. Young pandas love to play, and they are very good at (8) ______ trees. If you want to help them, you can (9) ______ some money to a group that looks after their forests.'
CL2N=[(['after','since','for','until'],'after about six weeks = yaklaşık altı hafta sonra.'),(['climbing','climb','climbed','climbs'],'good at + -ing.'),(['give','take','do','put'],'give money to = bağış yapmak.')]
R3X=['a sports reporter','He saw a friend doing it.','They were too salty.','It was short and very cheap.','move to another country']
R3N=[Q('r3f','Why did Daniel stay at home for two months?',['He had a broken leg.','He was tired of school.','His college was closed.','He was studying for exams.'],"'He broke his leg in a match'."),
     Q('r3g','What is the writer doing in this text?',["telling us about a brother's job",'explaining how to cook a meal','asking people to visit Manchester','describing a day at a college'],'Metin kardeşinin mesleğini anlatıyor.')]
def people(n,rng,opts,qs):
    return dict(k='R4',ti='Reading Part 4',ty='match',pl='Metinler (A–D)',nm=nm('Okuma',4,rng,' (%d. bölüm)'%n),ins='Üç kişinin her biri için en uygun seçeneği bul. Bir seçenek fazladır.',
      opts=opts,q=[{'q':q,'a':a,'tg':['detail'],'e':e} for q,a,e in qs])
S1=people(1,'59–61',[['A','Green Park Club','We play football and tennis outside every Saturday morning. You don\'t need your own things. Free for under 16s.'],
    ['B','City Art Room','Learn to paint and draw on Wednesday evenings. Small classes. We give you paper and colours.'],
    ['C','Blue Pool','Swimming lessons for beginners on Sunday afternoons. Bring a towel. The water is warm.'],
    ['D','Star Music','Guitar and piano lessons after school from Monday to Friday. You can borrow a guitar for free.']],
  [('Ela: Ela wants to learn an instrument, but she doesn\'t have one at home.','D','Müzik dersi ve ücretsiz ödünç gitar: D.'),
   ('Ben: Ben loves being outside and can only go out on Saturdays.','A','Cumartesi sabahı açık havada spor: A.'),
   ('Sofia: Sofia cannot swim and she is free on Sundays.','C','Pazar günü yeni başlayanlara yüzme: C.')])
S2=people(2,'62–64',[['A','Sunny Café','Big breakfasts and fresh juice. Open from 7 a.m. to 2 p.m. We have a garden for children.'],
    ['B','Pizza Corner','Cheap pizzas to eat here or take home. Open late every night until midnight.'],
    ['C','Green Table','All our food is made without meat. Quiet room upstairs. Closed on Mondays.'],
    ['D','Sea House','Fresh fish and a lovely view of the beach. Book a table before you come.']],
  [('Mr Kaya: Mr Kaya finishes work at 11 p.m. and wants to take some food home.','B','Gece yarısına kadar açık ve paket servisi: B.'),
   ('Nina: Nina does not eat meat and wants a quiet place.','C','Etsiz yemek ve sessiz oda: C.'),
   ('The Brown family: They want to eat early in the morning with their small children.','A','Sabah 7’de açık, çocuklar için bahçe: A.')])
def gap(n,rng,title,ps,opts,ans,es):
    return dict(k='R5',ti='Reading Part 5',ty='gap',title=title,nm=nm('Okuma',5,rng,' (%d. bölüm)'%n),ins='Metindeki boşluklara uyan cümleleri seç. Bir cümle fazladır.',
      p=ps,opts=[['ABCD'[i],t] for i,t in enumerate(opts)],a=ans,tg=[['coherence']]*3,e=es)
G1=gap(1,'65–67','Our school garden',['Last year our class started a small garden behind the school. (1) ______ First we cleaned the ground and took away all the old stones.',
    'Then our teacher brought some seeds. (2) ______ We wrote the name of each one on a small piece of wood.',
    'The plants needed water every day. (3) ______ In June we ate our first tomatoes.'],
  ['We planted tomatoes, carrots and beans.','Before that, nobody used this place.','So we made a list and took turns.','The library opens at nine o\'clock.'],['B','A','C'],
  ['Bahçeden önce orayı kimse kullanmıyordu.','Tohumlar → neler ektikleri.','Her gün sulama → sırayla yapmak.'])
G2=gap(2,'68–70','Our school garden',['This year more students want to help. (1) ______ Now there are two groups, one on Mondays and one on Thursdays.',
    'We also have a new problem. (2) ______ We put a net over the plants to stop them.',
    'At the end of the summer we are going to have a party. (3) ______ Everyone can taste the soup we make.'],
  ['Our parents are invited, too.','The garden was too small for everybody at once.','Birds like our vegetables very much.','My favourite subject is history.'],['B','C','A'],
  ['Çok öğrenci → iki grup.','Yeni sorun: kuşlar; ağ gerdiler.','Parti → aileler de davetli.'])
def apply(X):
    old={p['k']:copy.deepcopy(p) for k in 'LR' for p in X['sec'][k]['parts']}
    l1=old['L1'];l1['q']+=L1
    for q in l1['q']:pictures(q,[PIC[q['id']][o] for o in q['o']],ROOT,'a21')
    l1.update(nm=nm('Dinleme',1,'1–8'),ins='Kısa kayıtları dinle ve doğru resmi işaretle. Her kaydı iki kez dinleyebilirsin.')
    l2=old['L4'];l2['q']+=L2;l2.update(k='L2',nm=nm('Dinleme',2,'9–16'),ins='Sekiz kısa durum dinleyeceksin. Her biri için doğru seçeneği işaretle.')
    l3=old['L3'];l3['q']+=L3
    for q in l3['q']:q.setdefault('id','')
    l3.update(nm=nm('Dinleme',3,'17–23'),ins='Konuşmayı dinle ve her soru için doğru seçeneği işaretle.')
    l4=old['L2'];l4['p']+='\nLessons are in the (6) ______ pool.\nParents can watch from the (7) ______ upstairs.'
    l4['sc']=list(l4['sc'])+NOTE_SC;l4['a']+=[['small'],['café','cafe']];l4['tg']+=[['detail']]*2;l4['e']+=["'in the small pool'.","'from the café upstairs'."]
    l4.update(k='L4',nm=nm('Dinleme',4,'24–30'),ins='Kaydı dinle. Her boşluğa bir ya da iki kelime (ya da sayı) yaz.')
    l5=dict(L5,k='L5',id='l5f',ty='match',nm=nm('Dinleme',5,'31–35'),ti='Listening Part 5',pl='Seçenekler (A–E)',uniq=True)
    r1=old['R1'];r1['q'].append(R1);r1.update(nm=nm('Okuma',1,'36–42'),ins='Her kısa metni oku ve doğru seçeneği işaretle.')
    r2=old['R4'];r2['p']=list([r2['p']] if isinstance(r2['p'],str) else r2['p'])+[CL2.strip()]
    r2['o']=[CL([o[0][o[1]]]+[v for i,v in enumerate(o[0]) if i!=o[1]]+[x],None,seed='a21')[:2]+tuple(o[2:]) for o,x in zip(r2['o'],EXTRA4)]
    for o,e in CL2N:r2['o'].append(CL(o,e,seed='a21'));r2['e'].append(e)
    r2.update(k='R2',nm=nm('Okuma',2,'43–51'),ins='Metni oku ve her boşluk için doğru seçeneği işaretle.')
    r3=old['R3']
    for i,(q,x) in enumerate(zip(r3['q'],R3X)):
        at=(i*3+1)%4;r=q['o'][q['a']];q['o']=list(q['o']);q['o'].insert(at,x);q['a']=q['o'].index(r)
    r3['q']+=R3N;r3.update(nm=nm('Okuma',3,'52–58'),ins='Metni oku ve her soru için doğru seçeneği işaretle.')
    X['sec']={'L':{'min':35,'parts':[l1,l2,l3,l4,l5]},'R':{'min':45,'parts':[r1,r2,r3,S1,S2,G1,G2]},'S':X['sec']['S']}
    X['v']=2
    img=[['🏖️','Resim 1: Güneşli bir günde kumsalda dört kişilik bir aile kumdan kale yapıyor.','pet/sp-beach.jpg','A family of four are making a big sandcastle on a sunny beach.'],
         ['⛄','Resim 2: Karlı dağlarda iki kişi kardan adamın yanında.','pet/sp-snow.jpg','Two people are standing next to a snowman in the snowy mountains.']]
    speaking(X,'a2x',
     "Hello, my name is Elif and I'm fifteen years old. I'm from Turkey and I live in Bursa with my family. There are four people in my family: my mother, my father, my little brother and me. My mother is a nurse and my father works in a bank. I'm a student and my favourite subject is English, because I like learning new words. In my free time I like playing basketball and listening to music. At the weekend I usually meet my friends, and we go to the park or watch a film. I also help my mother in the kitchen sometimes. In the future I want to be a doctor, because I like helping people.",
     img,"Look at the two pictures. Say what you can see. Then say which place you would like to visit, and why.",
     "In the first picture I can see a family on a beach. There are two adults and two children, and they are making a big sandcastle. The sun is shining and the sea is blue. They are wearing hats, and there are some buckets on the sand. In the second picture there are two people in the mountains. There is a lot of snow and there is a big snowman between them. They are wearing hats and warm jackets because it is cold. In both pictures people are having fun outside. But the first place is hot and the second place is very cold. I would like to go to the beach, because I love swimming. I can also play games with my friends on the sand. Snow is beautiful, but I don't like cold weather and my hands always get cold.",
     "Which is better for your free time: doing things alone or doing things with friends? Why?",
     "I think doing things with friends is better. First, it is more fun, because we can talk and laugh together. For example, I don't like going to the cinema alone, but I love going with my friends. Second, friends can help you learn new things. My friend Ayse taught me how to ride a bike. It is also good for sport, because you need other people to play basketball or football. But sometimes I like being alone too. When I am tired, I read a book or listen to music in my room, and then I feel better. So both are good, but I prefer being with my friends.")
