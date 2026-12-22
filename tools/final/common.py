# İngilizce Final: kısa yazım yardımcıları. Ünite dosyaları src/u*.py, PET denemeleri src/pet.py
def rows(s): return [[x.strip() for x in l.split('|')] for l in s.strip().split('\n') if l.strip()]
def paras(s): return [p.strip() for p in s.strip().split('\n') if p.strip()]
def P(id,t,ty,k='R',ins='',**kw): return dict(id=id,t=t,nm=t,k=k,ty=ty,ins=ins,**kw)
def GAPBOX(id,box,s):
    r=rows(s)
    return P(id,'Boşluk doldurma','open',ins='Kutudaki kelimelerden birini yaz: '+box,
        p='\n'.join(x[0].replace('___','(%d) ______'%(i+1)) for i,x in enumerate(r)),
        a=[x[1].split('/') for x in r],tg=[['vocab']]*len(r),e=[x[2] for x in r])
def MC(id,t,qs,p=None,sc=None,k='R',ins='Doğru seçeneği işaretle.',tg='detail'):
    """qs: (soru, [şıklar], doğru harf, açıklama[, etiket])"""
    q=[]
    for i,x in enumerate(qs):
        q.append(dict(id=id+'-%d'%(i+1),q=x[0],o=x[1],a='ABCD'.index(x[2]),e=x[3],tg=[x[4] if len(x)>4 else tg]))
    d=P(id,t,'mc',k,ins,q=q)
    if p:d['p']=paras(p)
    if sc:d['sc']=sc
    return d
def TF(id,qs,p=None):
    """qs: (cümle, 'T'|'F'|'NG', açıklama)"""
    return MC(id,'Doğru / Yanlış / Verilmemiş',[(a,['True (Doğru)','False (Yanlış)','Not Given (Verilmemiş)'],{'T':'A','F':'B','NG':'C'}[b],c) for a,b,c in qs],p,ins='Metne göre cümle doğru mu, yanlış mı, yoksa metinde yok mu?')
def MATCH(id,t,opts,qs,p=None,sc=None,k='R',ins='Her cümleyi doğru kişi ya da anlamla eşleştir.',tg='detail'):
    """opts: [ad,...]; qs: (cümle, ad, açıklama)"""
    lab='ABCDEFGHIJKL'
    d=P(id,t,'match',k,ins,opts=[[lab[i],o] for i,o in enumerate(opts)],
        q=[dict(q=q,a=lab[opts.index(a)],tg=[tg],e=e) for q,a,e in qs])
    if p:d['p']=paras(p);d['pl']='Metin'
    if sc:d['sc']=sc
    return d
def WM(id,words,qs):
    """kelime-anlam eşleştirme. words: seçenekler; qs: (anlam, kelime)"""
    return MATCH(id,'Kelime – anlam eşleştirme',words,[(m,w,w+' = '+m) for m,w in qs],ins='Anlama uyan kelimeyi seç.',tg='vocab')
def CLOZE(id,p,qs):
    """qs: ([şıklar], doğru harf, açıklama)"""
    return P(id,'Cloze (boşluklu metin)','cloze',ins='Her boşluk için doğru seçeneği işaretle.',p=paras(p),
        o=[[o,'ABCD'.index(a),['vocab']] for o,a,e in qs],e=[e for o,a,e in qs])
def SENT(id,p,opts,ans,es):
    return P(id,'Cümle yerleştirme','gap',ins='Her boşluğa uyan cümleyi seç. İki cümle fazladır.',p=paras(p),
        opts=[['ABCDEFGH'[i],o] for i,o in enumerate(opts)],a=list(ans),tg=[['coherence']]*len(ans),e=es)
def WF(id,s):
    r=rows(s)
    return P(id,'Kelime türetme','open',ins='Parantezdeki kelimenin doğru biçimini yaz.',
        p='\n'.join(x[0].replace('___','(%d) ______'%(i+1)) for i,x in enumerate(r)),
        st=[x[1] for x in r],a=[x[2].split('/') for x in r],tg=[['word-formation']]*len(r),e=[x[3] for x in r])
def COMPL(id,p,qs,sc,k='L'):
    return P(id,'Cümle tamamlama','open',k,'En fazla İKİ kelime yaz.',p=paras(p),a=[a.split('/') for a,e in qs],tg=[['detail']]*len(qs),e=[e for a,e in qs],sc=sc)
def SC(s):
    """'M: ...' satırları"""
    return [(l.split(':',1)[0].strip(),l.split(':',1)[1].strip()) for l in s.strip().split('\n') if l.strip()]
