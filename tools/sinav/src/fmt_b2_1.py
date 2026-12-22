# B2 Sınav 1'i hocanın formatına çevirir
import os,copy,re
from fmt import Q,CL,nm,pictures,speaking
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
PIC={}
def P(id,line,q,opts,e):
    """opts: [(seçenek, emoji)], doğru olan ilk"""
    PIC[id]=dict(opts);return Q(id,q,[o for o,_ in opts],e,sc=list(line)+[(line[0][0],q)])
L1=[
 P('l1p1',[('F',"I was going to take the train to the conference, but the line's closed for repairs. A colleague offered to drive me, although he's not leaving until noon, so I've booked a seat on the early coach.")],
   'How will the woman get to the conference?',[('by coach','🚌'),('by train','🚆'),('by car','🚗')],'Hat kapalı, arkadaşı geç çıkıyor: otobüs bileti aldı.'),
 P('l1p2',[('M',"We looked at the modern flat near the station, and the old cottage by the river. In the end, though, it was the top-floor flat with the roof terrace that won us over, even with all those stairs.")],
   'Where have they decided to live?',[('a top-floor flat','🏢🌿'),('a riverside cottage','🏡🌊'),('a flat by the station','🏢🚉')],"'the top-floor flat ... won us over'."),
 P('l1p3',[('F',"Do you still play the violin?"),('M',"I gave it up years ago. My sister's trying to teach me the drums, but my heart isn't in it. It's the piano I practise every evening now.")],
   'Which instrument does the man play regularly now?',[('the piano','🎹'),('the violin','🎻'),('the drums','🥁')],'Her akşam piyano çalışıyor.'),
 P('l1p4',[('F',"The forecast promised sunshine all week, and yesterday it was lovely. Today, though, you can hardly see the other side of the street, and they say the snow won't arrive before Friday.")],
   'What is the weather like today?',[('foggy','🌫️'),('snowy','🌨️'),('sunny','☀️')],'Karşı kaldırım görünmüyor: sisli.'),
 P('l1p5',[('M',"I'd bought her a necklace, but then I noticed she already had one very like it, so I took it back. A scarf seemed a bit dull. So I got two tickets for the theatre instead.")],
   'What present has the man chosen?',[('theatre tickets','🎭🎟️'),('a necklace','📿'),('a scarf','🧣')],'Sonunda tiyatro bileti aldı.'),
 P('l1p6',[('F',"You look tired. Did you go to the gym again?"),('M',"No, it's closed. I spent the whole afternoon painting the kitchen. I meant to work in the garden too, but I never got that far.")],
   'What did the man do this afternoon?',[('painted a room','🎨🧱'),('exercised at a gym','🏋️'),('did some gardening','🌱🧤')],'Spor salonu kapalıydı; mutfağı boyadı.'),
 P('l1p7',[('F',"Your table for Saturday is confirmed. We couldn't give you one by the window, I'm afraid, and the garden is closed in winter, but we've found you a nice spot next to the fireplace.")],
   'Where will the customer sit?',[('by the fireplace','🔥🍽️'),('by the window','🪟🍽️'),('in the garden','🌳🍽️')],"'next to the fireplace'."),
 P('l1p8',[('M',"I've been so careful with my laptop, and it's fine. My keys turned up in the door, where I'd left them. It's my wallet that I really can't find, and it's got all my cards in it.")],
   'What has the man lost?',[('his wallet','👛'),('his keys','🔑'),('his laptop','💻')],'Anahtarlar bulundu; kayıp olan cüzdan.')]
R1=[Q('r1a','What are members being told?',['They should book before coming to evening classes.','Evening classes will cost more from next month.','Classes are now open to people who are not members.'],'Yer sınırlı olduğu için akşam derslerine önceden yer ayırtmak gerekiyor.',x='FITNESS CENTRE\nOwing to high demand, places in evening classes can no longer be guaranteed to members who have not reserved them in advance.'),
    Q('r1b','Why is Priya writing?',['to ask a colleague to take her place at a meeting','to tell a colleague that a meeting has been moved','to ask a colleague to send her some sales figures'],'Toplantıya kendisi gidemiyor; yerine gitmesini istiyor.',x='Sam, my flight has been delayed and I won\'t land until three. Any chance you could sit in for me at the two o\'clock meeting? The sales figures are on the shared drive. Priya'),
    Q('r1c','What does the notice tell residents?',['The water will be off for part of the morning.','The water will be unsafe to drink all day.','The repairs will not affect the top floors.'],'09.00–12.00 arası su kesik.',x='NOTICE TO RESIDENTS\nEssential repairs on Tuesday mean there will be no water supply between 9 a.m. and noon. Please fill what you need beforehand.'),
    Q('r1d','What must a customer do to get their money back?',['show proof of purchase within the time limit','return the item in a shop rather than by post','keep the item unopened in its original box'],'14 gün içinde fişle getirmek gerekiyor.',x='Unwanted items may be returned for a full refund within 14 days, provided you have your receipt. After that we can only offer an exchange.'),
    Q('r1e','What is the purpose of this message?',['to apologise for a mistake and offer a solution','to complain about an order that arrived late','to advertise a new range of kitchen chairs'],'Yanlış renk gönderildiği için özür ve çözüm.',x='We are sorry that you received grey chairs instead of white ones. The correct set will be delivered on Monday, and the driver will take the others away.'),
    Q('r1f','What can we learn from this announcement?',['Students can still apply, but only for one course.','All the summer courses have now been filled.','The closing date for applications has been extended.'],'Sadece fotoğrafçılık kursunda yer kaldı.',x='SUMMER SCHOOL: With the exception of photography, all courses are now full. Applications for the remaining places close on Friday.'),
    Q('r1g','What is Leo asking his flatmate to do?',['let a repair person into the flat','pay the bill for the washing machine','ring the company to change the visit'],'Tamirci geldiğinde kapıyı açmasını istiyor.',x='The washing machine engineer is coming between 10 and 12 and I\'ve got a lecture. You\'re in then, aren\'t you? Could you open the door to him? Leo')]
CL2=' Perhaps the greatest benefit, though, is that children who help to grow vegetables are often more willing to (9) ______ them.'
CL2N=(['taste','sense','prove','flavour'],'taste vegetables = sebzeleri tatmak.')
R3N=Q('r3g','What would be the best title for this text?',['What losing taught me','The day I became a champion','Why children should avoid competition','My life as a professional player'],'Metin yenilgiden öğrenmeyi anlatıyor.')
def people(n,rng,opts,qs):
    return dict(k='R4',ti='Reading Part 4',ty='match',pl='Metinler (A–D)',nm=nm('Okuma',4,rng,' (%d. bölüm)'%n),ins='Üç kişinin her biri için en uygun seçeneği bul. Bir seçenek fazladır.',
      opts=opts,q=[{'q':q,'a':a,'tg':['detail'],'e':e} for q,a,e in qs])
Q1=[('Ana: Ana gives up easily when she is criticised. She wants to learn from someone who found that a kind teacher made all the difference.','A','Öğretmeni onu hiç aptal hissettirmemiş: Helen (A).'),
    ('Ben: Ben has planned his practice with an app but feels he has stopped improving. He wants to hear from someone who had the same problem.','B','Altı ay sonra tıkanmış: Raj (B).'),
    ('Carla: Carla is shy about playing in front of people. She would like to hear from someone who was worried about this and found it was fine.','D','Başkalarının önünde çalmaktan çekinmiş: Tom (D).')]
O2=[['A','Evening Studio','Weekly photography classes in the city centre, taught by a working photographer. Cameras can be borrowed. Each class ends with students discussing one another\'s pictures.'],
    ['B','Weekend Intensive','Two full days that cover the basics of cooking from around the world. There is no follow-up, but you take home a detailed recipe book.'],
    ['C','Online Academy','Recorded language lessons that you can watch at any time and repeat as often as you like. A tutor marks your written work within a week.'],
    ['D','Community Garden','Learn to grow food by working alongside experienced volunteers. There is no fee, no timetable and no formal teaching; you simply turn up and help.']]
Q2=[('Dan: Dan works night shifts that change every week. He wants to study something seriously and receive feedback on it.','C','İstediği zaman izleyebileceği dersler ve ödev değerlendirme: C.'),
    ('Elif: Elif has very little money and dislikes classrooms. She learns best by doing things with other people.','D','Ücretsiz, ders yok, birlikte çalışarak: D.'),
    ('Marc: Marc would like a regular class where others give their opinion on what he has made, but he owns no equipment.','A','Haftalık ders, ödünç kamera ve ortak yorum: A.')]
def gap(n,rng,title,ps,opts,ans,es):
    return dict(k='R5',ti='Reading Part 5',ty='gap',title=title,nm=nm('Okuma',5,rng,' (%d. bölüm)'%n),ins='Metindeki boşluklara uyan cümleleri seç. Bir cümle fazladır.',
      p=ps,opts=[['ABCD'[i],t] for i,t in enumerate(opts)],a=ans,tg=[['coherence']]*3,e=es)
def apply(X):
    old={p['k']:copy.deepcopy(p) for k in 'LR' for p in X['sec'][k]['parts']}
    l1=dict(old['L1'],q=L1,nm=nm('Dinleme',1,'1–8'),ins='Kısa kayıtları dinle ve doğru resmi işaretle. Her kaydı iki kez dinleyebilirsin.')
    for q in l1['q']:pictures(q,[PIC[q['id']][o] for o in q['o']],ROOT,'b21')
    l2=old['L1'];l2.update(k='L2',ti='Listening Part 2',nm=nm('Dinleme',2,'9–16'),ins='Sekiz kısa durum dinleyeceksin. Her biri için doğru seçeneği işaretle.')
    l3=old['L4'];l3.update(k='L3',ti='Listening Part 3',nm=nm('Dinleme',3,'17–23'),ins='Röportajı dinle ve her soru için doğru seçeneği işaretle.')
    for q in l3['q']:q.setdefault('id','')
    l4=old['L2'];keep=[1,2,3,5,6,8,10]
    lines=l4['p'].split('\n') if isinstance(l4['p'],str) else list(l4['p'])
    l4['p']='\n'.join(re.sub(r'\(\d+\)','(%d)'%(i+1),lines[g-1]) for i,g in enumerate(keep))
    for f in('a','tg','e'):
        if f in l4:l4[f]=[l4[f][g-1] for g in keep]
    l4.update(k='L4',ti='Listening Part 4',nm=nm('Dinleme',4,'24–30'),ins='Konuşmayı dinle. Her boşluğa bir ya da iki kelime (ya da sayı) yaz.')
    l5=old['L3'];L={o[0]:o[1] for o in l5['opts']};order=['D','B','A','G','C']
    l5['opts']=[['ABCDE'[i],L[x]] for i,x in enumerate(['A','B','C','D','G'])];mp={x:'ABCDE'[i] for i,x in enumerate(['A','B','C','D','G'])}
    for q in l5['q']:q['a']=mp[q['a']]
    l5.update(k='L5',ti='Listening Part 5',uniq=True,pl='Seçenekler (A–E)',nm=nm('Dinleme',5,'31–35'),ins='Beş konuşmacıyı dinle. Her biri için bir seçenek seç. Her harf bir kez kullanılır.')
    r1=dict(k='R1',ti='Reading Part 1',ty='mc',nm=nm('Okuma',1,'36–42'),ins='Her kısa metni oku ve doğru seçeneği işaretle.',q=R1)
    r2=old['R1'];r2['p']=list([r2['p']] if isinstance(r2['p'],str) else r2['p'])+[CL2.strip()]
    r2['o']=list(r2['o'])+[CL(CL2N[0],None,seed='b21')];r2['e']=list(r2['e'])+[CL2N[1]]
    r2.update(k='R2',ti='Reading Part 2',nm=nm('Okuma',2,'43–51'),ins='Metni oku ve her boşluk için doğru seçeneği işaretle.')
    r3=old['R5'];r3['q']=r3['q']+[R3N];r3.update(k='R3',ti='Reading Part 3',nm=nm('Okuma',3,'52–58'),ins='Metni oku ve her soru için doğru seçeneği işaretle.')
    S1=people(1,'59–61',old['R7']['opts'],Q1);S2=people(2,'62–64',O2,Q2)
    g=old['R6'];ps=list([g['p']] if isinstance(g['p'],str) else g['p']);T={o[0]:o[1] for o in g['opts']}
    assert len(ps)==1
    par=ps[0].split('\n');cut=next(i for i,t in enumerate(par) if '(4)' in t)
    second=[re.sub(r'\(([456])\)',lambda m:'(%d)'%(int(m.group(1))-3),t) for t in par[cut:]]
    T['X']='Forests also provide homes for a huge number of birds and animals.'
    def mk(n,rng,text,keys,ans,es):return gap(n,rng,g['title'],['\n'.join(text)],[T[k] for k in keys],['ABCD'[keys.index(a)] for a in ans],es)
    G1=mk(1,'65–67',par[:cut],['C','G','B','E'],['B','C','E'],g['e'][:3])
    G2=mk(2,'68–70',second,['F','A','X','D'],['A','F','D'],g['e'][3:6])
    X['sec']={'L':{'min':40,'parts':[l1,l2,l3,l4,l5]},'R':{'min':60,'parts':[r1,r2,r3,S1,S2,G1,G2]},'S':X['sec']['S']}
    X['v']=2
    pics=next(p for p in X['sec']['S']['parts'] if p['id']=='b2x-s2')['img']
    speaking(X,'b2x',
     "Hello, my name is Elif and I come from Bursa, a large city in the north-west of Turkey which is well known for its mountain and its green spaces. I'm twenty-one and I'm in the third year of a computer engineering degree. I chose it because I've always been curious about how things work, and I enjoy solving problems, even when they keep me up at night. In my free time I like hiking with a group of friends, which is a good way to forget about screens for a while. I've also recently started learning to cook, although with mixed results. After graduating, I'd like to work for a company that develops software for hospitals, because I want my work to make a practical difference to people. In the longer term, I hope to spend a year or two abroad, both to improve my English and to see how other teams work.",
     pics,"Compare the two photographs. Then say which of these places you would prefer to work in, and why.",
     "Both photographs show people at work, but the settings could hardly be more different. In the first one, a young woman is working at a computer in a busy office, whereas in the second, a farmer is standing in a field next to his tractor. The office worker is probably part of a team, so she can ask for help and share ideas, although the noise might make it hard to concentrate. The farmer, on the other hand, seems to work alone for long periods. That must be peaceful, but it is also physically demanding and depends a great deal on the weather. Personally, I would rather work in the office. The main reason is that I enjoy learning from the people around me, and I like having a clear timetable. Having said that, I can see the attraction of working outdoors, especially on a sunny morning, because you can see the results of your work growing in front of you, which is something office workers rarely experience.",
     "Some people say that technology has made young people less active. Do you agree?",
     "To some extent I agree, but I don't think technology is the only thing to blame. It is certainly true that many young people spend hours sitting in front of a screen. For example, instead of meeting to play football, friends often play online from their own bedrooms, and streaming services make it very easy to stay on the sofa all evening. On the other hand, technology can also encourage people to move. There are apps that count your steps, videos that teach you how to exercise at home, and websites where you can find a running group nearby. In my view, what matters most is the opportunities people have. If a town has safe parks, cheap sports centres and cycle paths, young people will use them, with or without a phone in their pocket. So rather than simply criticising technology, I think schools and local governments should make being active easier and more enjoyable. To sum up, technology can make us lazy, but only if we let it.")
