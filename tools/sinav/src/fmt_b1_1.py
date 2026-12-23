# B1 Sınav 1'i hocanın formatına çevirir (mevcut sorular korunur, eksikler eklenir)
import copy,os
from fmt import nm,Q,CL,pictures
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
# L1 resimli şıklar: her soru için {şık metni: sahne}
PIC={'l1a':{'£9.20':'£9.20','£12.50':'£12.50','£9.50':'£9.50'},'l1b':{'a scarf':'🧣','a book':'📗','some flowers':'💐'},
 'l1c':{'10.15':'10:15','10.45':'10:45','10.30':'10:30'},'l1d':{'sunny':'☀️','windy':'💨🌳','rainy':'🌧️'},
 'l1e':{'outside the café':'☕🚪','in the park':'🌳🌳','at the station':'🚉'},'l1f':{'print the project':'🖨️📄','finish writing the text':'✍️📄','find some photos':'🔍🖼️'},
 'l1g':{'the guitar':'🎸','the piano':'🎹','the violin':'🎻'},'l1h':{'a sandwich':'🥪','a salad':'🥗','some soup':'🍲'}}
from fmt import GQ
def apply(X):
    old={p['k']:copy.deepcopy(p) for k in 'LR' for p in X['sec'][k]['parts']}
    # ---- DİNLEME 1–35 ----
    l1=old['L1'];l1['q'].append(Q('l1h','What did the girl have for lunch?',['some soup','a sandwich','a salad'],'Sandviç bitmişti, salata da istemedi; çorba aldı.',
        sc=[('M','Did you get a sandwich at lunch?'),('F',"I wanted one, but they'd all gone. There was salad, but it was such a cold day that I had a bowl of soup instead."),('M','What did the girl have for lunch?')]))
    for q in l1['q']:pictures(q,[PIC[q['id']][o] for o in q['o']],ROOT,'b11')
    l1.update(nm=nm('Dinleme',1,'1–8'),ins='Kısa kayıtları dinle ve doğru resmi işaretle. Her kaydı iki kez dinleyebilirsin.')
    l2=old['L2'];l2['q']+=[
     Q('l2g','What does the man say about his new flat?',["It's close to where he works.","It's bigger than his old one.","It's cheaper than he expected."],'Daha küçük ve kirası yüksek, ama işe yürüyerek gidiyor.',
       sc=[('F',"How's the new flat?"),('M',"Well, it's smaller than the old one, and the rent's quite high. But I can walk to the office in five minutes now, so I'm not complaining."),('F','What does the man say about his new flat?')]),
     Q('l2h','Why did the woman stop going to the dance class?',['The time no longer suited her.','She found the steps too hard.','The teacher left the school.'],'Ders saati değişti, o saatte çalışıyor.',
       sc=[('M','Are you still doing that dance class?'),('F',"No. I loved it, and I was finally getting the steps. Then they moved it to Wednesday afternoons, and I'm always at work then."),('M','Why did the woman stop going to the dance class?')])]
    l2.update(nm=nm('Dinleme',2,'9–16'),ins='Sekiz kısa durum dinleyeceksin. Her biri için doğru seçeneği işaretle.')
    l3=old['L4'];l3['q'].append(Q('l4g','Who first took Emma to a climbing wall?',['her uncle','her father','her friend Lisa'],"'my uncle took me to a climbing wall'."))
    for q in l3['q']:q.setdefault('id','')
    l3.update(k='L3',nm=nm('Dinleme',3,'17–23'),ins='Emma Price ile yapılan röportajı dinle ve her soru için doğru seçeneği işaretle.')
    l4=old['L3'];l4['p']=l4['p']+'\nLost something? Go to the (7) ______ desk.';l4['a'].append(['information','information desk']);l4['tg'].append(['detail']);l4['e'].append("'go to the information desk'.")
    l4.update(k='L4',nm=nm('Dinleme',4,'24–30'),ins='Müze tanıtımını dinle. Her boşluğa bir ya da iki kelime (ya da sayı) yaz.')
    l5=dict(k='L5',id='l5f',ty='match',nm=nm('Dinleme',5,'31–35'),ti='Listening Part 5',pl='Seçenekler (A–E)',uniq=True,
      ins='Beş kişi neden bisiklete binmeye başladığını anlatıyor. Her konuşmacı için bir neden seç. Her harf bir kez kullanılır.',
      sc=[('M','Speaker one.'),('M',"The bus to my office got more expensive twice in one year. I added up what I was paying, bought a second-hand bike, and it had paid for itself by the summer."),
          ('F','Speaker two.'),('F',"My doctor told me I needed to move more. I'm not keen on gyms, so riding to the shops and back seemed the easiest way to do it."),
          ('M2','Speaker three.'),('M2',"Honestly, it was my neighbours. Three of them go out together every Sunday, and they kept asking me along until I couldn't say no. Now I'd miss them if I didn't go."),
          ('F2','Speaker four.'),('F2',"I used to sit in traffic for nearly an hour, and I was often late. On a bike I get to college in twenty minutes, whatever the roads are like."),
          ('F3','Speaker five.'),('F3',"I read a lot about the air in our city, and I felt bad driving such a short distance every day. It's a small thing, but it's one car fewer.")],
      opts=[['A','to save money'],['B','to protect the environment'],['C','to improve their health'],['D','to spend less time travelling'],['E','to join other people']],
      q=[{'q':'Speaker %d'%i,'a':a,'tg':['detail'],'e':e} for i,(a,e) in enumerate([('A','Otobüs pahalandı, bisiklet parasını çıkardı.'),('C','Doktor daha çok hareket etmesini söyledi.'),('E','Komşuları birlikte gitmeye çağırdı.'),('D','Trafikte bir saat yerine yirmi dakika.'),('B','Şehrin havası için bir araba eksik.')],1)])
    # ---- OKUMA 36–70 ----
    r1=old['R1'];r1['q']+=[
     Q('r1f','What does this notice tell library users?',['They must ask before using a study room.','They can no longer study in the library.','They have to pay to use a study room.'],'Oda kullanmadan önce resepsiyondan yer ayırtmak gerekiyor.',x='LIBRARY STUDY ROOMS\nPlease book at the front desk before use. No charge for members.'),
     Q('r1g','Why has Nina sent this message?',['to change the place where they will meet','to say that she will arrive later than planned','to ask Jo to buy the tickets for both of them'],'Saat aynı, buluşma yeri gişeden kapıya değişti.',x="Jo, the queue at the ticket office is huge and I've already got our tickets online. Let's meet at the side gate instead, same time.\nNina")]
    r1.update(k='R1',nm=nm('Okuma',1,'36–42'),ins='Her kısa metni oku ve doğru seçeneği işaretle.')
    r2=old['R5'];r2['p']=list([r2['p']] if isinstance(r2['p'],str) else r2['p'])
    r2['p'].append("On Sunday morning the weather was much better, so we (7) ______ a small boat and went fishing. Nobody caught anything, but we did not (8) ______. Before we left, we took lots of photos to (9) ______ us of the trip.")
    for o,e in [(['hired','owed','lent','rented out'],"hire a boat = tekne kiralamak."),(['mind','matter','care of','worry of'],"we did not mind = umursamadık."),(['remind','remember','recall','memorise'],"remind sb of sth.")]:
        r2['o'].append(CL(o,e,seed='r2'));r2['e'].append(e)
    r2.update(k='R2',nm=nm('Okuma',2,'43–51'),ins='Metni oku ve her boşluk için doğru seçeneği işaretle.')
    r3=old['R3'];r3['q']+=[
     Q('r3f','What do we learn about some of the hotel guests?',['They returned to the hotel year after year.','They helped the young workers with their jobs.','They complained to the manager about him.'],"'Some of them came back every year'."),
     Q('r3g','How does the writer use what he learned today?',['It helps him in his work as a teacher.','It helps him manage a hotel of his own.','It helps him train the new hotel staff.'],"'I still use those lessons today in my job as a teacher.'",tg='inference')]
    r3.update(k='R3',nm=nm('Okuma',3,'52–58'),ins='Metni oku ve her soru için doğru seçeneği işaretle.')
    r=old['R2'];O={o[0]:o for o in r['opts']};qs=r['q']
    def sec(n,rng,letters,q):
        lab='ABCD';mp={l:lab[i] for i,l in enumerate(letters)}
        return dict(k='R4',ti='Reading Part 4',ty='match',pl='Metinler (A–D)',nm=nm('Okuma',4,rng,' (%d. bölüm)'%n),
          ins='Üç kişinin her biri için en uygun kursu seç. Bir kurs fazladır.',opts=[[mp[l]]+O[l][1:] for l in letters],q=[dict(x,a=mp[x['a']]) for x in q])
    elena={'q':'Elena: Elena has climbed a few times and wants to spend one day practising. She does not want to bring her own food.','a':'H','tg':['detail'],'e':'Deneyimli yetişkinler için tek gün, öğle yemeği dahil.'}
    s1=sec(1,'59–61',['E','A','F','B'],qs[:3]);s2=sec(2,'62–64',['H','G','D','C'],[qs[3],qs[4],elena])
    g=old['R4'];paras=g['p'] if isinstance(g['p'],list) else g['p'].split('\n');S=dict((o[0],o[1]) for o in g['opts'])
    def gap(n,rng,ps,order,ans,es,tg):
        return dict(k='R5',ti='Reading Part 5',ty='gap',title=g['title'],nm=nm('Okuma',5,rng,' (%d. bölüm)'%n),
          ins='Metindeki boşluklara uyan cümleleri seç. Bir cümle fazladır.',p=ps,opts=[['ABCD'[i],S[x]] for i,x in enumerate(order)],
          a=['ABCD'[order.index(x)] for x in ans],tg=[[tg]]*3,e=es)
    tail=paras[-1].split('(5) ______')
    p1=paras[:2]+[paras[2].replace('(3) ______','(3) ______')]
    p2=[paras[3].replace('(4) ______','(1) ______'),tail[0]+'(2) ______'+tail[1],
        'Other towns in the region are now asking for advice. (3) ______ Its mayor says the most important thing is to listen to people before making any changes.']
    S['X']='Last month, two of them sent groups to see how Lindhaven did it.'
    g1=gap(1,'65–67',p1,['A','D','C','B'],['C','A','B'],['"They were worried" ile bağlanır.','"difficult" → "But after a year".','Otoparktan otobüsle merkeze.'],'coherence')
    g2=gap(2,'68–70',p2,['E','G','X','F'],['F','E','X'],['"more shops" → çoğu kafe.','Yaşlıların sorunu → teslimat.','"Other towns ... asking for advice" → heyet gönderdiler.'],'coherence')
    X['sec']={'L':{'min':40,'parts':[l1,l2,l3,l4,l5]},'R':{'min':45,'parts':[r1,r2,r3,s1,s2,g1,g2]},'S':X['sec']['S']}
    sp=X['sec']['S']['parts'];s2img=next(p for p in sp if p['id']=='b1x-s2')['img']
    X['sec']['S']={'min':X['sec']['S'].get('min',8),'parts':[
     {'id':'b1x-f1','p':1,'t':'Part 1 · Kendini tanıtma (6 puan)','ins':'Hazırlık süresi yok. Yaklaşık 2 dakika kendini tanıt.','prep':0,'q':[
       ["Introduce yourself. Say where you are from, what you do, what you like doing in your free time and what your plans are for the future.",120,['my name is','I come from','in my free time','in the future','because'],
        "Hello, my name is Deniz and I come from Izmir, a city by the sea in the west of Turkey. I'm a university student and I'm studying engineering. I chose it because I have always enjoyed maths and I like finding out how things work. I live with two friends in a small flat near the campus. On weekdays I'm usually busy with lessons and homework, but at the weekend I have more free time. I love playing volleyball, and I'm in a team which practises every Saturday morning. In the evenings I often cook with my flatmates or watch a film. I'm also trying to improve my English, so I read short stories and listen to podcasts on the bus. In the future I'd like to work for a company that produces clean energy, because I think it's important to protect the environment. Before that, I hope to spend a few months abroad to learn how people live in another country."]]},
     {'id':'b1x-f2','p':2,'t':'Part 2 · İki resim: karşılaştır, seç, gerekçelendir (12 puan)','ins':'1 dakika hazırlan, sonra yaklaşık 2 dakika konuş.','prep':60,'img':s2img,'q':[
       ["Describe and compare the two pictures. Then say which way of having a meal you would choose and explain why.",120,['in the first picture','whereas','both','I would choose','because'],
        "Both pictures show people enjoying food, but in very different places. In the first picture, three young people are cooking together in a kitchen. One of them is making a pizza, another is preparing a salad and the third is checking the oven. They're wearing aprons and they're smiling, so I think they're having a good time. In the second picture, two people are sitting at a table in a restaurant. There are plates of food in front of them and a waiter in a black uniform is standing next to their table. It looks calm and more formal than the kitchen. If I had to choose, I would go for cooking at home with friends. First of all, it's much cheaper than eating out, which matters a lot when you're a student. Secondly, you can decide exactly what goes into your food. Most importantly, cooking is something you do together, so you talk and laugh more. A restaurant is nice for a special occasion, because you don't have to wash the dishes, but for an ordinary evening I prefer the kitchen."]]},
     {'id':'b1x-f3','p':3,'t':'Part 3 · Görüş bildirme (12 puan)','ins':'1 dakika hazırlan, sonra yaklaşık 2 dakika konuş. Görüşünü neden ve örneklerle destekle. Takılırsan alttaki üç soru yol gösterir; hepsini cevaplaman gerekmez.','prep':60,'gq':GQ['b1-1'],'q':[
       ["Do you think it is easy to make new friends at a new school or university? Give your opinion with reasons and examples.",120,['in my opinion','for example','on the other hand','that is why','to sum up'],
        "In my opinion, making new friends at a new school is not easy at the beginning, but it gets easier if you make an effort. The main problem is that many people already know each other, so you may feel that there is no place for you. For example, when I started high school, I spent the first week eating lunch alone because I was too shy to sit with a group. On the other hand, a new school also gives you a fresh start. Most new students feel the same way, and they are happy when somebody says hello. I think clubs and sports teams are the best way to meet people, because you already have something to talk about. That is what helped me: I joined the drama club and after a month I had several good friends. Technology can help too, since classmates often have group chats, although I don't think messages can replace real conversations. To sum up, it may be hard during the first few weeks, but if you are friendly and join activities, you will soon find people you like."]]}]}
    X['v']=2
