"""Sınav dinleme sesleri (Başkan, 27.12.2026): hocanın kayıtlarının temposu (dakikada ~150 kelime), İngiliz ve Amerikan sesleri
karışık; her seviyede her 5 sınavdan 1'i (Sınav 3, 8, 13 ...) farklı aksanlar içerir. build.py ve ses üretimi buradan okur."""
import os,sys,re,json,hashlib
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tts'))
SURUM='n3'
BRIT={'f':['bf_emma','bf_isabella','bf_emma','bf_lily','bf_alice'],'m':['bm_george','bm_fable','bm_george','bm_lewis','bm_daniel']}
AMER={'f':['af_heart','af_bella','af_heart','af_sarah','af_kore','af_aoede'],'m':['am_michael','am_fenrir','am_michael','am_puck','am_eric']}
AKS={'f':['hf_alpha','if_sara','ef_dora','ff_siwis','hf_beta'],'m':['hm_omega','im_nicola','em_alex','hm_psi']}   # Hint, İtalyan, İspanyol, Fransız
HIZ=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ses_hiz.json')))   # aynı metinde ses başına kelime/dk (hız .91)
SEV={'a2':.95,'b1':1,'b2':1,'c1':1.02}
def aksanli(eid):return int(eid.split('-')[1])%5==3
def cins(sp):return 'f' if 'F' in sp and sp not in('IM','SM') else 'm'
def plan(eid,pid,k,sc):
    """-> (konuşmacı:(ses,dil), konuşmacı:hız, satır arası, cümle arası)"""
    labs=[]
    for sp,t in sc:
        if not t.startswith('#') and sp not in labs:labs.append(sp)
    h=int(hashlib.sha1((eid+'-'+pid).encode()).hexdigest(),16);acc=set()
    if aksanli(eid):
        son=[sp for sp,t in sc if not t.startswith('#')][-1]
        if k=='L5':
            i=h%len(labs);acc={labs[i],labs[(i+2)%len(labs)]}
        elif k=='L3':acc={labs[-1]}
        elif k=='L4':acc=set(labs[:1])
        elif len(labs)>1 and h%5<3:acc={[x for x in labs if x!=son][0]}
        elif len(labs)==1 and h%5<2:acc={labs[0]}
    V={};H={};kul=set()
    for i,l in enumerate(labs):
        g=cins(l);P=(AKS if l in acc else (BRIT if (h+i)%2 else AMER))[g];j=(h>>(8+4*i))%len(P)
        for t in range(len(P)):
            c=P[(j+t)%len(P)]
            if c not in kul:break
        kul.add(c);V[l]=(c,'en-us' if c[0]=='a' else 'en-gb')
        H[l]=round(max(.78,min(1.02,.91*200/HIZ[c]*SEV[eid[:2]]*(.93 if k=='L5' else 1))),3)
    return V,H,((1.25,1.6) if k=='L5' else (.75,1.0)),(.45,.62)
def imza(sc,P):return hashlib.sha1(json.dumps([sc,P,SURUM],ensure_ascii=False).encode()).hexdigest()[:16]
def uret(eid,pid,k,sc,mp3):
    import natural as N
    V,H,g,d=plan(eid,pid,k,sc);N.dialog(sc,V,H,eid+'-'+pid,mp3,g,d)
