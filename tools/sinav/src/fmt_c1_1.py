# C1 Sınav 1'i hocanın formatına çevirir
import os,copy,re
from fmt import Q,CL,nm,pictures,speaking
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
PIC={}
def S(id,line,q,opts,e):return Q(id,q,opts,e,sc=list(line)+[(line[0][0],q)])
def P(id,line,q,opts,e):
    """opts: [(seçenek, emoji)], doğru olan ilk"""
    PIC[id]=dict(opts);return S(id,line,q,[o for o,_ in opts],e)
L1=[
 P('l1p1',[('F',"We'd all but settled on the converted barn for the reunion, until someone pointed out how far it is from any station. The hotel wanted a fortune, so it's going to be the boathouse after all.")],
   'Where will the reunion be held?',[('at a boathouse','🛶🏠'),('at a converted barn','🌾🏚️'),('at a hotel','🏨🛎️')],"'it's going to be the boathouse after all'."),
 P('l1p2',[('M',"I packed the tripod, for once, and I even remembered the spare battery. What's sitting on the kitchen table, as we speak, is the one thing I can't improvise without: the memory card.")],
   'What has the man left at home?',[('a memory card','💾'),('a tripod','🎥📐'),('a spare battery','🔋')],'Mutfak masasında kalan şey hafıza kartı.'),
 P('l1p3',[('F',"You'd think the storm would have been the problem, but we'd flown round that. It was a fault with the baggage system at the other end that left us sitting on the runway for two hours.")],
   'What caused the delay?',[('a baggage system fault','🧳⚠️'),('bad weather','⛈️✈️'),('a problem with an engine','🔧✈️')],'Fırtınanın etrafından uçulmuş; sorun bagaj sistemi.'),
 P('l1p4',[('M',"My doctor suggested swimming, which I find unbearably dull, and cycling in this traffic is asking for trouble. So, somewhat to my own surprise, I've joined a rowing club.")],
   'Which activity has the man taken up?',[('rowing','🚣'),('swimming','🏊'),('cycling','🚴')],"'I've joined a rowing club'."),
 P('l1p5',[('F',"The sales chart climbed steadily until June, and then, rather than collapsing as we'd feared, it simply flattened out and has stayed there ever since.")],
   'Which chart is the woman describing?',[('a rise, then a level line','📈➖'),('a rise, then a sharp fall','📈📉'),('a fall, then a recovery','📉📈')],'Haziran’a kadar yükselmiş, sonra düz kalmış.'),
 P('l1p6',[('M',"People assume I'd want the corner office with the view. Frankly, it's like a greenhouse in there. Give me the little desk by the library shelves and I'm perfectly content.")],
   'Where does the man prefer to work?',[('next to the bookshelves','📚💻'),('in the corner office','🏙️🪟'),('in a greenhouse','🌿🏡')],"'the little desk by the library shelves'."),
 P('l1p7',[('F',"We had meant to give her the painting, but it wouldn't have fitted in her new flat, and she has enough vases to open a shop. A year's membership of the film society seemed just right.")],
   'What present did they choose?',[('a film society membership','🎬🎫'),('a painting','🖼️'),('a vase','🏺')],'Sinema kulübü üyeliği.'),
 P('l1p8',[('M',"I'd braced myself for rain, having seen the clouds gathering, but in the end it was the wind that stopped play. The umpires could barely stand up.")],
   'Why was the match stopped?',[('because of strong wind','💨🎾'),('because of heavy rain','🌧️🎾'),('because of poor light','🌘🎾')],'Oyunu rüzgâr durdurmuş.')]
L2X=[S('l2g',[('F',"I gather the committee turned down your proposal."),('M',"Not exactly. They liked the idea, but they want the figures broken down year by year before they'll commit a penny. Tedious, but fair enough.")],
       'What does the man say about the committee?',['It wants more detailed figures before deciding.','It has rejected his idea because of the cost.','It was unfair to ask him for extra work.'],'Fikri beğenmişler; yıl yıl rakam istiyorlar.'),
     S('l2h',[('M',"You've moved your mother in with you, haven't you? How's that going?"),('F',"Better than I'd dared to hope. I was dreading the loss of privacy, yet she's so busy with her new friends that I sometimes have to make an appointment to see her.")],
       'How does the woman feel about living with her mother?',['pleasantly surprised by how it has worked out','worried that her mother is lonely in the house','upset that she no longer has any time to herself'],"'Better than I'd dared to hope'.")]
L3X=Q('l3g','How has Helen changed the way she prepares a design?',['She observes how people use the school first.','She draws several versions before visiting it.','She asks head teachers to approve her ideas.'],"'I now spend weeks in schools before I draw anything'.")
R1=[Q('r1a','What does the notice tell researchers?',['Some material must be requested a day in advance.','Rare books may no longer be consulted by the public.','Photography is allowed only with written permission.'],'Depodaki eserler bir gün önceden istenmeli.',x='ARCHIVE READING ROOM\nItems held in off-site storage cannot be produced on demand. Requests received by 3 p.m. will be available the following working day.'),
    Q('r1b','Why has Rosa written to her colleague?',['to warn him that a deadline has effectively moved','to ask him to take over the writing of a report','to complain that the client has changed the brief'],'Müşteri raporu cuma yerine çarşamba görecek.',x='Ivan, the client now wants to see the draft on Wednesday. I know we told you Friday, but could you treat Tuesday night as your cut-off? Rosa'),
    Q('r1c','What is the writer of this review saying?',['The book is stronger on anecdote than on analysis.','The book is too technical for the general reader.','The book offers a convincing and original theory.'],'Hikâyeler güzel, çözümleme zayıf.',x='The author is a marvellous storyteller, and the anecdotes alone repay the price. Readers hoping to learn why any of it happened, however, will close the book none the wiser.'),
    Q('r1d','What can we learn about the parking permits?',['Existing holders will not receive one automatically.','They will cost more for residents from January.','Visitors will no longer be able to apply for them.'],'Eski izinler kendiliğinden yenilenmeyecek.',x='Current parking permits lapse on 31 December. Holders wishing to continue must reapply, as renewal will not take place automatically.'),
    Q('r1e','What is the purpose of this email?',['to decline an invitation while leaving a door open','to accept an invitation subject to certain conditions','to apologise for failing to attend a recent event'],'Bu yıl katılamıyor, gelecek yıl istiyor.',x='I am honoured to be asked to speak, but my teaching commitments rule it out this spring. Should you be planning a similar event next year, I would welcome the chance.'),
    Q('r1f','What are staff being asked to do?',['report suspicious messages instead of deleting them','change their passwords at the end of every week','stop opening any attachments from outside the firm'],'Şüpheli iletiler silinmeden bildirilmeli.',x='If you receive an unexpected request for payment, do not simply bin it. Forward it to the IT desk so that colleagues can be alerted.'),
    Q('r1g','What does the label advise?',['Test the product on a hidden area before use.','Leave the product on overnight for best results.','Dilute the product when using it on wooden floors.'],'Önce görünmeyen bir yerde denenmeli.',x='Colour fastness varies between fabrics. Before treating a visible stain, apply a drop to an inside seam and allow it to dry completely.')]
CL2=' Parents, too, might do well to (9) ______ back and let their children be bored once in a while.'
CL2N=(['stand','keep','hold','draw'],'stand back = geri çekilip karışmamak.')
R3N=Q('r3g','Which of these best describes the writer’s overall attitude to machine translation?',['He finds it useful but doubts it can handle literature.','He rejects it and refuses to use it in his own work.','He believes it will soon be as good as any translator.','He has no opinion until further research is carried out.'],'Araç olarak kullanıyor ama edebiyatta yetersiz buluyor.')
def people(n,rng,opts,qs):
    return dict(k='R4',ti='Reading Part 4',ty='match',pl='Metinler (A–D)',nm=nm('Okuma',4,rng,' (%d. bölüm)'%n),ins='Her soru için en uygun metni bul. Bir seçenek fazladır.',opts=opts,q=qs)
def apply(X):
    R={}
    for k in 'LR':
        for p in X['sec'][k]['parts']:R.setdefault(p['k'],[]).append(copy.deepcopy(p))
    old={k:v[0] for k,v in R.items()}
    l1=dict(old['L1'],q=L1,nm=nm('Dinleme',1,'1–8'),ins='Kısa kayıtları dinle ve doğru resmi işaretle. Her kaydı iki kez dinleyebilirsin.')
    for q in l1['q']:pictures(q,[PIC[q['id']][o] for o in q['o']],ROOT,'c11')
    l2=old['L1'];l2['q']=l2['q']+L2X;l2.update(k='L2',ti='Listening Part 2',nm=nm('Dinleme',2,'9–16'),ins='Sekiz kısa durum dinleyeceksin. Her biri için doğru seçeneği işaretle.')
    l3=old['L3']
    for q in l3['q']:
        q.setdefault('id','')
        if len(q['o'])>3:
            q['o']=list(q['o']);right=q['o'][q['a']];drop=max(i for i in range(len(q['o'])) if i!=q['a']);del q['o'][drop];q['a']=q['o'].index(right)
    l3['q']=l3['q']+[L3X];l3.update(nm=nm('Dinleme',3,'17–23'),ins='Röportajı dinle ve her soru için doğru seçeneği işaretle.')
    l4=old['L2'];keep=[1,2,3,4,5,6,7];lines=l4['p'].split('\n') if isinstance(l4['p'],str) else list(l4['p'])
    l4['p']='\n'.join(lines[g-1] for g in keep)
    for f in('a','tg','e'):
        if f in l4:l4[f]=[l4[f][g-1] for g in keep]
    l4.update(k='L4',ti='Listening Part 4',nm=nm('Dinleme',4,'24–30'),ins='Konuşmayı dinle. Her boşluğa bir ya da iki kelime (ya da sayı) yaz.')
    l5=old['L4'];L={o[0]:o[1] for o in l5['opts']};used=['A','B','C','D','F'];mp={x:'ABCDE'[i] for i,x in enumerate(used)}
    l5['opts']=[[mp[x],L[x]] for x in used]
    for q in l5['q']:q['a']=mp[q['a']]
    l5.update(k='L5',ti='Listening Part 5',uniq=True,pl='Seçenekler (A–E)',nm=nm('Dinleme',5,'31–35'),ins='Beş konuşmacıyı dinle. Her biri için işini seçme nedenini bul. Her harf bir kez kullanılır.')
    r1=dict(k='R1',ti='Reading Part 1',ty='mc',nm=nm('Okuma',1,'36–42'),ins='Her kısa metni oku ve doğru seçeneği işaretle.',q=R1)
    r2=old['R1'];r2['p']=list([r2['p']] if isinstance(r2['p'],str) else r2['p'])+[CL2.strip()]
    r2['o']=list(r2['o'])+[CL(CL2N[0],None,seed='c11')];r2['e']=list(r2['e'])+[CL2N[1]]
    r2.update(k='R2',ti='Reading Part 2',nm=nm('Okuma',2,'43–51'),ins='Metni oku ve her boşluk için doğru seçeneği işaretle.')
    r3=old['R5'];r3['q']=r3['q']+[R3N];r3.update(k='R3',ti='Reading Part 3',nm=nm('Okuma',3,'52–58'),ins='Metni oku ve her soru için doğru seçeneği işaretle.')
    a=old['R6'];b=old['R8']
    S1=people(1,'59–61',a['opts'],a['q'][:3])
    bq=[b['q'][i] for i in (2,3,4)]
    S2=people(2,'62–64',[o for o in b['opts'] if o[0] in 'ABCD'],bq)
    g=old['R7'];ps=list([g['p']] if isinstance(g['p'],str) else g['p']);assert len(ps)==1
    par=ps[0].split('\n');cut=next(i for i,t in enumerate(par) if '(4)' in t)
    second=[re.sub(r'\(([456])\)',lambda m:'(%d)'%(int(m.group(1))-3),t) for t in par[cut:]]
    T={o[0]:o[1] for o in g['opts']};T['X']='The house itself was built at the beginning of the nineteenth century.'
    def gap(n,rng,text,keys,ans,es):
        return dict(k='R5',ti='Reading Part 5',ty='gap',title=g['title'],nm=nm('Okuma',5,rng,' (%d. bölüm)'%n),ins='Metindeki boşluklara uyan cümleleri seç. Bir cümle fazladır.',
          p=['\n'.join(text)],opts=[['ABCD'[i],T[k]] for i,k in enumerate(keys)],a=['ABCD'[keys.index(x)] for x in ans],tg=[['coherence']]*3,e=es)
    G1=gap(1,'65–67',par[:cut],['G','B','F','A'],['B','A','G'],g['e'][:3])
    G2=gap(2,'68–70',second,['D','E','X','C'],['E','C','D'],g['e'][3:6])
    X['sec']={'L':{'min':40,'parts':[l1,l2,l3,l4,l5]},'R':{'min':60,'parts':[r1,r2,r3,S1,S2,G1,G2]},'S':X['sec']['S']}
    X['v']=2
    pics=[x for x in next(p for p in X['sec']['S']['parts'] if p['id']=='c1x-s2')['img'] if x[2] in('c1-fire.jpg','c1-doctor.jpg')]
    pics=[[x[0],re.sub(r'Fotoğraf \d','Fotoğraf %d'%(i+1),x[1])]+list(x[2:]) for i,x in enumerate(pics)]
    speaking(X,'c1x',
     "Good morning. My name is Elif and I'm originally from Bursa, although I've been living in Ankara for the past three years while studying for a degree in international relations. What drew me to the subject was a fascination with how decisions taken in one country can ripple out and affect ordinary lives thousands of miles away. Alongside my studies I volunteer twice a week, helping newly arrived families with their paperwork, which has taught me far more about patience than any lecture could. When I do have some free time, I tend to spend it either swimming or working my way through detective novels, partly because they allow me to switch off completely. As for the future, I haven't mapped everything out, and I'm rather wary of people who claim to have done so. Ideally, though, I'd like to work for an organisation involved in education policy, and to spend a few years abroad before settling down. Whatever I end up doing, I hope it will involve working closely with people rather than sitting behind a screen all day.",
     pics,"Compare the two pictures, then say which of these jobs you would find harder to do, and justify your choice.",
     "Both pictures show people working under considerable pressure, although the nature of that pressure differs. In the first, a group of firefighters are tackling a blaze, which calls for physical strength, quick reactions and, above all, absolute trust in one another. In the second, a doctor is talking to an older patient in a consulting room. Here the demands are far less visibly dramatic, but she has to listen carefully, weigh up what she hears and perhaps break unwelcome news. I imagine both feel a mixture of adrenaline and responsibility, though the firefighters may experience fear more directly. If I had to say which I would find harder, I would choose the doctor's job. A fire is terrifying, but it has a beginning and an end, whereas the stream of patients never really stops. On top of that, a single misjudgement could cost someone their life, and the doctor would have to live with that largely on her own. That said, I may well be underestimating the physical courage required to walk into a burning building.",
     "To what extent should people with influence take responsibility for what they say?",
     "In my view, the greater someone's reach, the greater their responsibility, although I wouldn't go so far as to say that they should be held accountable for everything their followers do. Consider someone with millions of followers who casually recommends a diet or an investment. Many of those listening will not check the claim; they trust the person precisely because they feel they know them. In such cases, I believe there is a clear duty to verify information, to say when something is paid advertising, and to correct mistakes openly rather than quietly deleting them. On the other hand, there is a danger in making people so cautious that they avoid saying anything controversial. Public debate would be poorer if everyone confined themselves to safe opinions. Moreover, audiences are not entirely passive; they too have a responsibility to think critically, which is why media literacy ought to be taught in schools. On balance, then, I would argue that influential people should be expected to be honest and careful about facts, while remaining free to express views that others may dislike.")
