"""Hocanın final formatı (Dinleme 35 + Okuma 35 + Konuşma 30): mevcut bir sınavın parçalarını yeniden dizer,
eksik soruları ekler. Kullanım: apply(X, spec). Yeni sorularda doğru şık ilk yazılır, burada karıştırılır."""
import copy,random
NM={'Dinleme':'🎧','Okuma':'📖'}
def nm(sec,part,rng,extra=''):return '%s Part %d%s · Soru %s'%(sec,part,extra,rng)
def _mix(q,seed):
    r=q['o'][q['a']];random.Random(seed).shuffle(q['o']);q['a']=q['o'].index(r)
def Q(id,q,o,e,tg='detail',**kw):
    d=dict(id=id,q=q,o=list(o),a=0,e=e,tg=[tg] if isinstance(tg,str) else tg,**kw);_mix(d,id);return d
def CL(o,e,tg='vocab',seed=''):
    r=o[0];o=list(o);random.Random(seed+r).shuffle(o);return (o,o.index(r),[tg])
def emo(name,s,root):
    import os
    size=76 if len(s.replace('\u200d',''))<=3 else 62
    open(os.path.join(root,'img','pet',name+'.svg'),'w',encoding='utf8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 170"><rect x="2" y="2" width="236" height="166" rx="14" fill="#f4f6fb" stroke="#c9d1e3"/><text x="120" y="108" font-size="%d" text-anchor="middle">%s</text></svg>'%(size,s))
def pictures(q,pics,root,exam):
    """pics: q['o'] sırasıyla emoji sahneleri"""
    q['im']={}
    for i,(o,s) in enumerate(zip(q['o'],pics)):
        f='fmt-%s-%s-%d'%(exam,q['id'],i)
        import os
        _x=[e for e in ('.png','.jpg') if os.path.exists(os.path.join(root,'img','pet',f+e))]
        if _x:q['im'][o]=f+_x[0]   # çizim/fotoğraf varsa onu kullan
        else:emo(f,s,root);q['im'][o]=f

def b1(X,s,root,exam):
    """PET yapısındaki bir sınavı hocanın formatına çevirir. s: eklenecek içerik (fmt_b1_*.py)."""
    old={p['k']:copy.deepcopy(p) for k in 'LR' for p in X['sec'][k]['parts']}
    l1=old['L1'];l1['q'].append(s['l1'])
    for q in l1['q']:
        if q.get('im') and q['id'] not in s.get('pic',{}):continue   # SVG resimli şıkları olan soru (Sınav 3-5) olduğu gibi kalır
        pictures(q,[s['pic'][q['id']][o] for o in q['o']],root,exam)
    l1.update(nm=nm('Dinleme',1,'1–8'),ins='Kısa kayıtları dinle ve doğru resmi işaretle. Her kaydı iki kez dinleyebilirsin.')
    l2=old['L2'];l2['q']+=s['l2'];l2.update(nm=nm('Dinleme',2,'9–16'),ins='Sekiz kısa durum dinleyeceksin. Her biri için doğru seçeneği işaretle.')
    l3=old['L4'];l3['q'].append(s['l3'])
    for q in l3['q']:q.setdefault('id','')
    l3.update(k='L3',nm=nm('Dinleme',3,'17–23'),ins='Röportajı dinle ve her soru için doğru seçeneği işaretle.')
    l4=old['L3'];line,ans,e=s['l4'];l4['p']=l4['p']+'\n'+line;l4['a'].append(ans);l4['tg'].append(['detail']);l4['e'].append(e)
    l4.update(k='L4',nm=nm('Dinleme',4,'24–30'),ins='Duyuruyu dinle. Her boşluğa bir ya da iki kelime (ya da sayı) yaz.')
    l5=dict(s['l5'],k='L5',id='l5f',ty='match',nm=nm('Dinleme',5,'31–35'),ti='Listening Part 5',pl='Seçenekler (A–E)',uniq=True)
    r1=old['R1'];r1['q']+=s['r1'];r1.update(nm=nm('Okuma',1,'36–42'),ins='Her kısa metni oku ve doğru seçeneği işaretle.')
    r2=old['R5'];r2['p']=list([r2['p']] if isinstance(r2['p'],str) else r2['p'])+[s['r2p']]
    for o,e in s['r2']:r2['o'].append(CL(o,e,seed=exam));r2['e'].append(e)
    r2.update(k='R2',nm=nm('Okuma',2,'43–51'),ins='Metni oku ve her boşluk için doğru seçeneği işaretle.')
    r3=old['R3'];r3['q']+=s['r3'];r3.update(nm=nm('Okuma',3,'52–58'),ins='Metni oku ve her soru için doğru seçeneği işaretle.')
    r=old['R2'];O={o[0]:o for o in r['opts']};qs=r['q']
    def sec(n,rng,letters,q):
        mp={l:'ABCD'[i] for i,l in enumerate(letters)}
        return dict(k='R4',ti='Reading Part 4',ty='match',pl='Metinler (A–D)',nm=nm('Okuma',4,rng,' (%d. bölüm)'%n),
          ins='Üç kişinin her biri için en uygun seçeneği bul. Bir seçenek fazladır.',opts=[[mp[l]]+O[l][1:] for l in letters],q=[dict(x,a=mp[x['a']]) for x in q])
    s1=sec(1,'59–61',s['m1'],qs[:3]);s2=sec(2,'62–64',s['m2'],[qs[3],qs[4],s['person']])
    g=old['R4'];S=dict((o[0],o[1]) for o in g['opts']);S['X']=s['sx']
    def gap(n,rng,ps,order,ans,es):
        return dict(k='R5',ti='Reading Part 5',ty='gap',title=g['title'],nm=nm('Okuma',5,rng,' (%d. bölüm)'%n),
          ins='Metindeki boşluklara uyan cümleleri seç. Bir cümle fazladır.',p=ps,opts=[['ABCD'[i],S[x]] for i,x in enumerate(order)],
          a=['ABCD'[order.index(x)] for x in ans],tg=[['coherence']]*3,e=es)
    g1=gap(1,'65–67',*s['g1']);g2=gap(2,'68–70',*s['g2'])
    X['sec']={'L':{'min':40,'parts':[l1,l2,l3,l4,l5]},'R':{'min':45,'parts':[r1,r2,r3,s1,s2,g1,g2]},'S':X['sec']['S']}
    X['v']=2

# Part 3 sorusunun altında yazan, takılınca yol gösteren üç soru (gerçek sınavdaki gibi)
GQ={
'a2-1':["What do you like doing with your friends?","What do you like doing alone?","When do you need some quiet time?"],
'b1-1':["What makes the first week at a new school difficult?","Where can new students meet people?","Who can help new students: teachers, other students or clubs?"],
'b1-2':["Where is it easier to find a job or a course?","Which place is safer and quieter?","Is it expensive to live in a big city?"],
'b1-3':["Which habits are the most difficult to change?","How long does it take to start a new habit?","Can friends or family help you?"],
'b1-4':["How do people use parks in a town?","Where would people leave their cars?","Is public transport good enough where you live?"],
'b1-5':["What can we learn from space?","Are there more important problems on Earth?","Who should pay for it: governments or private companies?"],
'b1-6':["What mistakes do young people make with money?","At what age should children start learning about money?","Who should teach them: parents, schools or banks?"],
'b1-7':["What can people do at home every day?","What can only governments change?","Should companies pay more if they damage nature?"],
'b1-8':["Which jobs can robots do better than people?","Could some people lose their jobs?","What skills will workers need in the future?"],
'b2-1':["How much time do young people spend in front of a screen?","Can technology also encourage people to exercise?","Who is responsible: parents, schools or young people themselves?"],
'c1-1':["Do followers really act on what influential people say?","Should there be consequences for spreading false information?","Who should judge what is acceptable: the public, the law or the platforms?"],
}
def speaking(X,exam,intro,pics,pic_q,pic_model,op_q,op_model):
    pic_q=pic_q.replace('Describe the two pictures.','Describe and compare the two pictures.')
    X['sec']['S']={'min':X['sec']['S'].get('min',8),'parts':[
     {'id':exam+'-f1','p':1,'t':'Part 1 · Kendini tanıtma (6 puan)','ins':'Hazırlık süresi yok. Yaklaşık 2 dakika kendini tanıt.','prep':0,'q':[
       ["Introduce yourself. Say where you are from, what you do, what you like doing in your free time and what your plans are for the future.",120,['my name is','I come from','in my free time','in the future','because'],intro]]},
     {'id':exam+'-f2','p':2,'t':'Part 2 · İki resim: karşılaştır, seç, gerekçelendir (12 puan)','ins':'1 dakika hazırlan, sonra yaklaşık 2 dakika konuş.','prep':60,'img':pics,'q':[
       [pic_q,120,['in the first picture','whereas','both','I would choose','because'],pic_model]]},
     {'id':exam+'-f3','p':3,'t':'Part 3 · Görüş bildirme (12 puan)','ins':'1 dakika hazırlan, sonra yaklaşık 2 dakika konuş. Görüşünü neden ve örneklerle destekle. Takılırsan alttaki üç soru yol gösterir; hepsini cevaplaman gerekmez.','prep':60,'gq':GQ[X['id']],'q':[
       [op_q,120,['in my opinion','for example','on the other hand','that is why','to sum up'],op_model]]}]}
