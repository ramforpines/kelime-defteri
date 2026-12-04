"""Ortak yardımcılar: eski PET deneme bölümlerini genel sınav bölüm biçimine çevirir."""
import os,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__))
def load(path,name='TEST'):
    spec=importlib.util.spec_from_file_location(os.path.basename(path)[:-3],path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return getattr(m,name)
PETDIR=os.path.join(HERE,'..','pet')
PN={'R1':'Kısa metinler','R2':'Eşleştirme','R3':'Uzun metin','R4':'Cümle yerleştirme','R5':'Çoktan seçmeli boşluk','R6':'Açık boşluk','L1':'Kısa kayıtlar','L2':'Kısa konuşmalar','L3':'Not tamamlama','L4':'Röportaj'}
def pet(p,pid=None):
    """PET bölümünü genel biçime çevir. pid: ses dosyası için bölüm kimliği."""
    k=p['k'];n=('Okuma ' if k[0]=='R' else 'Dinleme ')+k[1]+' · '+PN[k]
    b={'k':k,'nm':n,'ti':p['ti'],'ins':p['ins']}
    if k=='R1':b.update(ty='mc',q=p['q'])
    elif k=='R2':b.update(ty='match',pl='Metinler (A–H)',opts=[list(t) for t in p['texts']],q=[{'q':nm+': '+d,'a':p['a'][i],'tg':p['tg'][i] if isinstance(p['tg'][i],list) else [p['tg'][i]],'e':p['e'][i]} for i,(nm,d) in enumerate(p['people'])])
    elif k=='R3':b.update(ty='mc',title=p['title'],p=p['p'],q=p['q'])
    elif k=='R4':b.update(ty='gap',title=p['title'],p=p['p'],opts=[list(s) for s in p['s']],a=p['a'],tg=[[t] if isinstance(t,str) else t for t in p['tg']],e=p['e'])
    elif k=='R5':b.update(ty='cloze',title=p['title'],p=p['p'],o=[list(x) for x in p['o']],e=p['e'])
    elif k=='R6':b.update(ty='open',title=p['title'],p=p['p'],a=p['a'],tg=p['tg'],e=p['e'])
    elif k in('L1','L2'):b.update(ty='mc',q=p['q'])
    elif k=='L3':b.update(ty='open',id=p['id'],sc=p['sc'],title='Notlar',p=p['notes'],a=p['a'],tg=p['tg'],e=p['e'])
    elif k=='L4':b.update(ty='mc',id=p['id'],sc=p['sc'],q=p['q'])
    if pid:b['id']=pid
    return b
def _bal(parts,seed):   # doğru şık konumları dengeli ama sınava özgü karışık sırada (içerik değişmez)
    import random,math
    Q=[q for p in parts for q in p.get('q',[]) if 'o' in q and isinstance(q.get('a'),int)]
    pos={}
    for n in sorted({len(q['o']) for q in Q}):
        m=sum(1 for q in Q if len(q['o'])==n);L=[i%n for i in range(m)];random.Random(seed+str(n)).shuffle(L);pos[n]=L
    seq=[];ix={}
    for q in Q:
        n=len(q['o']);t=pos[n][ix.get(n,0)];ix[n]=ix.get(n,0)+1
        r=q['o'][q['a']];w=[x for j,x in enumerate(q['o']) if j!=q['a']];w.insert(t,r);q['o']=w;q['a']=t;seq.append((n,t))
    for n in pos:
        c=[t for k,t in seq if k==n]
        for t in range(n):assert c.count(t)<=math.ceil(len(c)/n)+1,('dengesiz şık dağılımı',seed,n,t)
    _bal.seq[seed]=seq
    # Boşluk doldurma (cloze): p['o']=[(şıklar,doğru_indeks,etiketler),...]; MC dizilerinden bağımsız tohum/konum listesi
    G=[(p,i) for p in parts if isinstance(p.get('o'),list) and p['o'] and all(isinstance(g,(tuple,list)) and len(g)>=2 and isinstance(g[0],list) and isinstance(g[1],int) for g in p['o']) for i in range(len(p['o']))]
    cp={}
    for n in sorted({len(p['o'][i][0]) for p,i in G}):
        m=sum(1 for p,i in G if len(p['o'][i][0])==n);L=[i%n for i in range(m)];random.Random(seed+'c'+str(n)).shuffle(L);cp[n]=L
    cseq=[];cx={}
    for p,i in G:
        g=p['o'][i];n=len(g[0]);t=cp[n][cx.get(n,0)];cx[n]=cx.get(n,0)+1
        r=g[0][g[1]];w=[x for j,x in enumerate(g[0]) if j!=g[1]];w.insert(t,r)
        p['o'][i]=type(g)((w,t)+tuple(g[2:]));cseq.append((n,t))
    for n in cp:
        c=[t for k,t in cseq if k==n]
        for t in range(n):assert c.count(t)<=math.ceil(len(c)/n)+1,('dengesiz cloze şık dağılımı',seed,n,t)
    _bal.cseq[seed]=cseq
_bal.seq={};_bal.cseq={}
