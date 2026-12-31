"""Sınav dinleme sesleri (Başkan, 27.12.2026): hocanın kayıtlarının temposu (dakikada ~150 kelime); yalnız Amerikan ve İngiliz sesleri,
çoğunluk Amerikan (~%75), kadın erkek karışık. Başka aksan YOK (Hint, İtalyan vb. denendi, beğenilmedi). build.py buradan okur."""
import os,sys,re,json,hashlib
_H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_H,'..','tts'))
SURUM='n4'
AMER={'f':['af_heart','af_bella','af_heart','af_sarah'],'m':['am_michael','am_fenrir','am_michael','am_puck']}
BRIT={'f':['bf_emma','bf_emma','bf_isabella'],'m':['bm_george','bm_george','bm_fable']}
HIZ=json.load(open(os.path.join(_H,'ses_hiz.json')))   # aynı metinde ses başına kelime/dk (hız .91)
SEV={'a2':.95,'b1':1,'b2':1,'c1':1.02}
# çalışma kayıtlarında aynı etiketle yazılmış ama farklı kişi olan satırlar: {kayıt:{satır no:yeni etiket}}
KISI={'a2l14a':{9:'F4'},'b1l7a':{7:'F4',9:'M4'},'b1l7b':{7:'M4',9:'F4'},'b1l10a':{7:'F4'},'b2l3':{8:'F4'},'b2l10':{8:'F4'},'c1l4':{8:'F4'},
 'b2l9a':{7:'F4'},'b2l9b':{7:'M4'},'c1l7a':{5:'M4'},'c1l12a':{7:'M4'},'c1l12b':{5:'F4',7:'M4'}}
BESLI=('b2l3','b2l10','c1l4')
def calisma(name,sc):
    """'pb1-b1l7a' -> (eid,pid,k), kişileri ayrılmış metin"""
    eid,pid=name.split('-',1);K=KISI.get(pid,{})
    return (eid,pid,'L5' if pid in BESLI or re.search(r'c\d+l5$',pid) else 'L'),[[K.get(i,sp),t] for i,(sp,t) in enumerate(sc)]
def cins(sp):return 'f' if 'F' in sp else 'm'
# 'N' = soruyu okuyan ayrı ses (30.12.2026): konuşmacılardan biri kendi hakkında soru sormasın; kayıtta kullanılmayan bir Amerikan sesi
def soru_sesi(h,V):
    kul={v[0] for v in V.values()};P=[c for c in ('af_heart','am_michael','af_bella','am_fenrir') if c not in kul];return P[(h>>40)%len(P)]
def plan(eid,pid,k,sc):
    """-> (konuşmacı:(ses,dil), konuşmacı:hız, satır arası, cümle arası)"""
    labs=[]
    for sp,t in sc:
        if not t.startswith('#') and sp!='N' and sp not in labs:labs.append(sp)
    n=len(labs);h=int(hashlib.sha1((eid+'-'+pid).encode()).hexdigest(),16)
    nb=(h%4==0) if n==1 else (h%2) if n==2 else 1+(h%3==0 and n>3)   # İngiliz konuşmacı sayısı
    b={labs[(h//16+2*i)%n] for i in range(int(nb))}
    V={};H={};kul=set()
    for i,l in enumerate(labs):
        P=(BRIT if l in b else AMER)[cins(l)];j=(h>>(8+4*i))%len(P)
        for t in range(len(P)):
            c=P[(j+t)%len(P)]
            if c not in kul:break
        if c in kul:sys.exit('ses yetmedi: %s-%s'%(eid,pid))
        kul.add(c);V[l]=(c,'en-us' if c[0]=='a' else 'en-gb')
        H[l]=round(max(.78,min(1.02,.91*200/HIZ[c]*SEV[eid[-2:] if eid[0]=='p' else eid[:2]]*(.93 if k=='L5' else 1))),3)
    if any(sp=='N' for sp,_ in sc):
        c=soru_sesi(h,V);V['N']=(c,'en-us');H['N']=round(max(.78,min(1.02,.91*200/HIZ[c]*SEV[eid[-2:] if eid[0]=='p' else eid[:2]])),3)
    return V,H,((1.25,1.6) if k=='L5' else (.75,1.0)),(.45,.62)
def imza(sc,P):return hashlib.sha1(json.dumps([sc,P,SURUM],ensure_ascii=False).encode()).hexdigest()[:16]
def uret(eid,pid,k,sc,mp3):
    import natural as N
    V,H,g,d=plan(eid,pid,k,sc);N.dialog(sc,V,H,eid+'-'+pid,mp3,g,d)
