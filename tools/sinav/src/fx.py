"""Hocaların final formatında sınav kurucusu (2026-12, yeni sınavlar). Kaynak dosya: src/x_<sv>_<n>.py → X (dict).
Doğru cevap her zaman METNİYLE ayrı yazılır; şıklar burada karıştırılır, harf/indeks elle yazılmaz.
Alan adları için kılavuz: src/FX_KILAVUZ.md. İçerik ayrıca denetlenir (sayılar, boşluklar, kanıt, uzunluk)."""
import hashlib,re,os
_IMG=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','img','pet')
def img(f):
    """üretilmiş fotoğraf (.jpg) ya da çizim (.png) varsa onu, yoksa vektörü (uzantısız ad) kullanır"""
    return next((f+e for e in('.jpg','.png') if os.path.exists(os.path.join(_IMG,f+e))),f)
def _h(*a):return int(hashlib.md5('|'.join(map(str,a)).encode()).hexdigest(),16)
class Err(Exception):pass
def need(c,m):
    if not c:raise Err(m)
NM={'L1':('Dinleme Part 1 · Soru 1–8','Listening Part 1','Kısa kayıtları dinle ve doğru resmi işaretle. Her kaydı iki kez dinleyebilirsin.'),
'L2':('Dinleme Part 2 · Soru 9–16','Listening Part 2','Sekiz kısa durum dinleyeceksin. Her biri için doğru seçeneği işaretle.'),
'L3':('Dinleme Part 3 · Soru 17–23','Listening Part 3','Röportajı dinle ve her soru için doğru seçeneği işaretle.'),
'L4':('Dinleme Part 4 · Soru 24–30','Listening Part 4','Konuşmayı dinle. Her boşluğa bir ya da iki kelime (ya da sayı) yaz.'),
'L5':('Dinleme Part 5 · Soru 31–35','Listening Part 5','Beş konuşmacıyı dinle. Her biri için bir seçenek seç. Her harf bir kez kullanılır.'),
'R1':('Okuma Part 1 · Soru 36–42','Reading Part 1','Her kısa metni oku ve doğru seçeneği işaretle.'),
'R2':('Okuma Part 2 · Soru 43–51','Reading Part 2','Metni oku ve her boşluk için doğru seçeneği işaretle.'),
'R3':('Okuma Part 3 · Soru 52–58','Reading Part 3','Metni oku ve her soru için doğru seçeneği işaretle.')}
def spread(eid,part,n,k):
    """n soru için k şıklı dengeli ve karışık konumlar (aynı harf art arda en çok 2)."""
    base=[i%k for i in range(n)]
    for t in range(500):
        L=sorted(range(n),key=lambda i:_h(eid,part,t,i));p=[base[i] for i in L]
        if all(not(p[i]==p[i+1]==p[i+2]) for i in range(n-2)) and p!=sorted(p):return p
    raise Err('konum')
def put(q,at,seed):
    w=sorted(q['wrong'],key=lambda x:_h(seed,x));o=w[:at]+[q['right']]+w[at:]
    return o,at
def mcq(eid,part,L,k,base=None):
    out=[]
    for i,(q,at) in enumerate(zip(L,spread(eid,part,len(L),k))):
        P='%s %s soru %d'%(eid,part,i+1)
        need(len(q['wrong'])==k-1,P+': %d yanlış şık olmalı'%(k-1));need(q['right'] not in q['wrong'] and len(set(q['wrong']))==k-1,P+': şık tekrarı')
        need(q.get('e') and q.get('tg'),P+': e/tg yok')
        # saat ve fiyat gibi sayısal şıklar küçükten büyüğe sıralanır
        o,a=put(q,at,P);r=dict(q=q['q'],o=o,a=a,tg=q['tg'],e=q['e'])
        if base:r['id']=base+'abcdefgh'[i]
        if q.get('sc'):r['sc']=[tuple(x) for x in q['sc']]+([(q['sc'][0][0],q['q'])] if q['q'].endswith('?') and part in('L1','L2') else [])
        if q.get('x'):r['x']=q['x'];r['xs']=q.get('xs','sign')
        if q.get('xi'):r['xi']=q['xi']
        if q.get('im'):need(set(q['im'])==set(o),P+': im anahtarları şıklarla aynı olmalı');r['im']={k:img(v) for k,v in q['im'].items()}
        out.append(r)
    return out
def sents(ps):return ' '.join(ps)
def build(X):
    eid=X['id'];lv=X['lv'];s='x'+eid.replace('-','')+'-'
    def P(k,ty,**kw):n=NM[k];return dict(k=k,nm=n[0],ti=n[1],ins=n[2],ty=ty,**kw)
    for k,n in(('L1',8),('L2',8),('R1',7)):need(len(X[k])==n,'%s %s: %d öğe olmalı'%(eid,k,n))
    need(all(q.get('im') for q in X['L1']),eid+' L1: her soruda im olmalı');need(all(q.get('sc') for q in X['L1']+X['L2']),eid+': sc yok')
    l1=P('L1','mc',q=mcq(eid,'L1',X['L1'],3,s+'l1'));l2=P('L2','mc',q=mcq(eid,'L2',X['L2'],3,s+'l2'))
    v=X['L3'];need(len(v['q'])==7,eid+' L3: 7 soru');l3=P('L3','mc',id=s+'l3',sc=[tuple(x) for x in v['sc']],q=mcq(eid,'L3',v['q'],3,s+'l3'))
    v=X['L4'];need(len(v['notes'])==7,eid+' L4: 7 not')
    say=' '.join(t for _,t in v['sc']).lower();ls=[];last=-1
    for i,(line,ans,e,*_) in enumerate(v['notes']):
        need(line.count('___')==1,'%s L4 %d: tek ___'%(eid,i+1));at=[say.find(a.lower()) for a in ans];ok=[x for x in at if x>=0]
        need(ok,'%s L4 %d: cevap kayıtta aynen geçmiyor: %s'%(eid,i+1,ans));need(all(len(a.split())<=2 for a in ans),'%s L4 %d: en çok 2 kelime'%(eid,i+1))
        ls.append(re.sub('_{3,}','(%d) ______'%(i+1),line))
    if all(len(x)==4 for x in v['notes']):   # şıklı not tamamlama: (satır, [cevap], e, [okunuşu yakın 2 yanlış])
        o4=[]
        for i,(x,at) in enumerate(zip(v['notes'],spread(eid,'L4',7,3))):
            need(len(x[3])==2 and x[1][0] not in x[3],'%s L4 %d: 2 yanlış'%(eid,i+1));oo,a=put(dict(right=x[1][0],wrong=x[3]),at,eid+'L4%d'%i);o4.append([oo,a,['detail']])
        l4=P('L4','cloze',id=s+'l4',title=v['title'],sc=[tuple(x) for x in v['sc']],p='\n'.join(ls),o=o4,e=[x[2] for x in v['notes']]);l4['ins']='Konuşmayı dinle. Her boşluk için duyduğun kelimeyi seç. Şıkların okunuşu birbirine yakındır.'
    else:
        l4=P('L4','open',id=s+'l4',title=v['title'],sc=[tuple(x) for x in v['sc']],p='\n'.join(ls),a=[list(x[1]) for x in v['notes']],tg=[['detail']]*7,e=[x[2] for x in v['notes']])
    v=X['L5'];need(len(v['speakers'])==5,eid+' L5: 5 konuşmacı')
    od=sorted(range(5),key=lambda i:_h(eid,'L5',i))
    while any(od[i]==i for i in range(5)) and od==sorted(od):od=od[1:]+od[:1]
    LT='ABCDE';opts=[['',''] for _ in od];q5=[];sc5=[]
    for i,(vo,tx,opt,e) in enumerate(v['speakers']):
        opts[od[i]]=[LT[od[i]],opt];q5.append(dict(q='Speaker %d'%(i+1),a=LT[od[i]],tg=['gist'],e=e))
        sc5.append((vo,'Speaker %s. '%('one','two','three','four','five')[i]+tx));
        if i<4:sc5.append((vo,'#1.2'))
    l5=P('L5','match',id=s+'l5',sc=sc5,opts=opts,q=q5,uniq=True,pl='Seçenekler (A–E)');l5['ins']=v['ins']+' Her harf bir kez kullanılır.'
    r1=P('R1','mc',q=mcq(eid,'R1',X['R1'],3))
    v=X['R2'];tx=' '.join(v['p']);need(len(v['gaps'])==9,eid+' R2: 9 boşluk')
    o=[];e2=[]
    for i,(g,at) in enumerate(zip(v['gaps'],spread(eid,'R2',9,4))):
        need('(%d) ______'%(i+1) in tx,'%s R2: (%d) ______ yok'%(eid,i+1));need(len(set(g['wrong']))==3 and g['right'] not in g['wrong'],'%s R2 %d: 3 yanlış'%(eid,i+1))
        oo,a=put(g,at,eid+'R2%d'%i);o.append([oo,a,g['tg']]);e2.append(g['e'])
    r2=P('R2','cloze',title=v['title'],p=v['p'],o=o,e=e2)
    v=X['R3'];need(len(v['q'])==7,eid+' R3: 7 soru');r3=P('R3','mc',title=v['title'],p=v['p'],q=mcq(eid,'R3',v['q'],4))
    out4=[];out5=[];c=59
    for n,v in enumerate(X['R4']):
        need(len(v['people'])==3,'%s R4-%d: 3 kişi'%(eid,n+1));T=v['texts'];need(len(T)==4,'%s R4-%d: 4 metin'%(eid,n+1))
        nmz=[t[0] for t in T];used=[p[1] for p in v['people']];need(len(set(used))==3 and all(u in nmz for u in used),'%s R4-%d: cevap metin adı olmalı'%(eid,n+1))
        k=0
        while True:   # cevaplar A,B,C diye sıralı gitmesin
            T2=sorted(T,key=lambda t:_h(eid,'R4',n,k,t[0]));L=['ABCD'[[t[0] for t in T2].index(u)] for u in used];k+=1
            if L!=sorted(L):break
        out4.append(dict(k='R4',ti='Reading Part 4',ty='match',pl='Metinler (A–D)',nm='Okuma Part 4 (%d. bölüm) · Soru %d–%d'%(n+1,c,c+2),ins=v.get('ins','Üç kişinin her biri için en uygun seçeneği bul. Bir seçenek fazladır.'),
          opts=[['ABCD'[i],t[0],t[1]] for i,t in enumerate(T2)],q=[dict(q=p[0],a=a,tg=['detail'],e=p[2].replace('{X}',a)) for p,a in zip(v['people'],L)]));c+=3
    for n,v in enumerate(X['R5']['parts']):
        need(len(v['gaps'])==3,'%s R5-%d: 3 boşluk'%(eid,n+1));tx=' '.join(v['p'])
        for i in range(3):need('(%d) ______'%(i+1) in tx,'%s R5-%d: (%d) ______ yok'%(eid,n+1,i+1))
        S=[g[0] for g in v['gaps']]+[v['extra']];need(len(set(S))==4,'%s R5-%d: cümle tekrarı'%(eid,n+1));k=0
        while True:
            S2=sorted(S,key=lambda t:_h(eid,'R5',n,k,t));L=['ABCD'[S2.index(g[0])] for g in v['gaps']];k+=1
            if L!=sorted(L):break
        out5.append(dict(k='R5',ti='Reading Part 5',ty='gap',title=X['R5']['title'],nm='Okuma Part 5 (%d. bölüm) · Soru %d–%d'%(n+1,c,c+2),ins='Metindeki boşluklara uyan cümleleri seç. Bir cümle fazladır.',
          p=v['p'],opts=[['ABCD'[i],t] for i,t in enumerate(S2)],a=L,tg=[['coherence']]*3,e=[g[1] for g in v['gaps']]));c+=3
    if not X.get('S'):   # yeniden yazılan eski sınav: konuşma bölümünü build.py eskisinden alır
        return {'id':eid,'t':X['t'],'v':2,'sec':{'L':{'min':{'A2':35,'B1':40}.get(lv,50),'parts':[l1,l2,l3,l4,l5]},'R':{'min':45 if lv in('A2','B1') else 60,'parts':[r1,r2,r3]+out4+out5}}}
    S=X['S'];need(len(S['pics'])==2 and len(S['gq'])==3,eid+' S: 2 resim, 3 yol gösteren soru')
    pre=s.rstrip('-')
    sp=[{'id':pre+'-f1','p':1,'t':'Part 1 · Kendini tanıtma (6 puan)','ins':'Hazırlık süresi yok. Yaklaşık 2 dakika kendini tanıt.','prep':0,'q':[["Introduce yourself. Say where you are from, what you do, what you like doing in your free time and what your plans are for the future.",120,['my name is','I come from','in my free time','in the future','because'],S['intro']]]},
     {'id':pre+'-f2','p':2,'t':'Part 2 · İki resim: anlat, seç, gerekçelendir (12 puan)','ins':'1 dakika hazırlan, sonra yaklaşık 2 dakika konuş.','prep':60,'img':[['🖼️','Resim %d: '%(i+1)+x[1],'pet/'+img(x[0]),x[2]] for i,x in enumerate(S['pics'])],'q':[[S['pic_q'],120,['in the first picture','whereas','both','I would choose','because'],S['pic_model']]]},
     {'id':pre+'-f3','p':3,'t':'Part 3 · Görüş bildirme (12 puan)','ins':'1 dakika hazırlan, sonra yaklaşık 2 dakika konuş. Görüşünü neden ve örneklerle destekle. Takılırsan alttaki üç soru yol gösterir; hepsini cevaplaman gerekmez.','prep':60,'gq':S['gq'],'q':[[S['op_q'],120,['in my opinion','for example','on the other hand','that is why','to sum up'],S['op_model']]]}]
    return {'id':eid,'t':X['t'],'v':2,'sec':{'L':{'min':{'A2':35,'B1':40}.get(lv,50),'parts':[l1,l2,l3,l4,l5]},'R':{'min':45 if lv in('A2','B1') else 60,'parts':[r1,r2,r3]+out4+out5},'S':{'min':8,'parts':sp}}}
def plain(E):
    """cevapsız düz metin (kör okuma) ve ayrı anahtar"""
    o=[];key=[]
    def sc(x):
        for v,t in x or []:
            if not t.startswith('#'):o.append('   %s: %s'%(v,t))
    n=0
    for sec in 'LR':
        for p in E['sec'][sec]['parts']:
            o.append('\n#### %s %s'%(p['nm'],p.get('title','')))
            if p.get('sc'):sc(p['sc'])
            t=p.get('p')
            if t:o.append(t if isinstance(t,str) else '\n'.join(t))
            for x in p.get('opts') or []:o.append('  [%s] %s'%(x[0],' | '.join(x[1:])))
            for x in p.get('o') or []:n+=1;o.append(' %d. %s'%(n,' / '.join(x[0])));key.append((n,'ABCD'[x[1]]))
            if isinstance(p.get('a'),list):
                for a in p['a']:n+=1;key.append((n,a))
            for q in p.get('q') or []:
                n+=1
                if q.get('x'):o.append('  >> '+q['x'].replace('\n',' / '))
                sc(q.get('sc'));o.append(' %d. %s'%(n,q['q']))
                for j,x in enumerate(q.get('o') or []):o.append('     %s) %s'%('ABCD'[j],x))
                key.append((n,'ABCD'[q['a']] if isinstance(q['a'],int) else q['a']))
    return '\n'.join(o),key
def stats(E):
    """uyarılar: doğru şık en uzun olanlar"""
    w=[]
    for sec in 'LR':
        for p in E['sec'][sec]['parts']:
            for q in p.get('q') or []:
                if q.get('o') and not q.get('im'):
                    r=q['o'][q['a']];m=max(len(x) for i,x in enumerate(q['o']) if i!=q['a'])
                    if len(r)>m+3:w.append('%s "%s": doğru şık en uzun (%d>%d)'%(p['k'],q['q'][:50],len(r),m))
    return w

def ekle(EXAMS,X,n):
    """Sınavı listeye ekler; 4 ve sonrası sınavlar görselleri tamamlanana kadar uygulamaya girmez."""
    import os
    E=build(X);R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','img','pet')
    ids=[v for q in E['sec']['L']['parts'][0]['q'] for v in q['im'].values()]+[p[0]+'.jpg' for p in X['S']['pics']]
    yok=[v for v in ids if not os.path.exists(os.path.join(R,v if v.endswith(('.jpg','.png')) else v+'.svg'))]
    if n>3 and yok:print('BEKLİYOR %s: %d görsel eksik, uygulamaya eklenmedi'%(X['id'],len(yok)));return
    EXAMS.append(E)
