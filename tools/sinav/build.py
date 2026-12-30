#!/usr/bin/env python3
"""Seviye sınavlarını (A2 Key, B1 Preliminary, B2 First, C1 Advanced) ve çalışma bölümünü doğrular,
dinleme seslerini üretir (kokoro-onnx) ve ../../sinav.js dosyasını yazar.
Kullanım: python3 build.py [--no-audio]
Kaynak: src/<seviye>.py dosyaları EXAMS (liste) ve PRAC (sözlük: R, L, W, S listeleri) tanımlar.

Bölüm türleri (ty):
  mc     çoktan seçmeli. q:[{x? kısa metin, sc? ses, q, o, a, tg, e}], p? ortak metin (paragraf listesi), sc? ortak ses
  match  eşleştirme. opts:[[harf, başlık, metin?]], q:[{q, a:harf, tg, e}], p? ortak metin, sc? ortak ses
  gap    cümle/paragraf yerleştirme. p: '(1) ______' boşluklu metin, opts:[[harf, cümle]], a:[harf], tg, e
  cloze  çoktan seçmeli boşluk. p, o:[[seçenekler, doğru, tg]], e
  open   açık boşluk / not tamamlama / kelime türetme. p, a:[[kabul edilenler]], tg, e, st? (kök kelimeler), sc? ses
  kwt    anahtar kelimeyle dönüştürme. q:[{s1, key, s2 ('______' içerir), a:[...], tg, e}]
Yazma görevi: id, part, kind, t, in, mail, pts, min, max, model. Sınavda W.tasks: [görev, {'choice':[görev, görev, ...]}]
Konuşma bölümü: id, p, t, ins, img? [[emoji sahnesi, Türkçe açıklama]], opts? [seçenekler], q:[[soru, saniye, kalıplar, örnek cevap]]"""
import os,sys,json,glob,hashlib,re,subprocess,tempfile,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(HERE,'..','..'))
sys.path.insert(0,HERE)
TTS=os.environ.get('KD_TTS','/tmp/claude-0/tts')
VOICE={'N':'af_heart','M':'bm_george','F':'bf_emma','M2':'bm_lewis','F2':'bf_isabella',
 # farklı aksanlar (Sınav 2 ve sonrası): (ses, telaffuz dili)
 'F3':'bf_lily','M3':'bm_daniel','AF':('af_heart','en-us'),'AM':('am_michael','en-us'),
 'IF':'hf_alpha','IM':'hm_omega','SM':'em_alex','SF':'ef_dora','FF':'ff_siwis','IT':'im_nicola'}
def vlang(sp):v=VOICE[sp];return (v,'en-gb') if isinstance(v,str) else v

# Ses çeşitlendirme: M/F/M2/F2 etiketleri her ses dosyasında (dosya adına göre sabit) farklı sesler/aksanlar alır.
_FN=[('bf_emma','en-gb'),('bf_isabella','en-gb'),('bf_lily','en-gb'),('bf_alice','en-gb'),('af_heart','en-us'),('af_sarah','en-us'),('af_nicole','en-us'),('af_bella','en-us'),('af_nova','en-us')]
_MN=[('bm_george','en-gb'),('bm_lewis','en-gb'),('bm_daniel','en-gb'),('bm_fable','en-gb'),('am_michael','en-us'),('am_adam','en-us'),('am_onyx','en-us'),('am_eric','en-us'),('am_liam','en-us')]
_FA=[('hf_alpha','en-gb'),('hf_beta','en-gb'),('ef_dora','en-gb'),('ff_siwis','en-gb'),('if_sara','en-gb')]
_MA=[('hm_omega','en-gb'),('hm_psi','en-gb'),('em_alex','en-gb'),('im_nicola','en-gb')]
def diversify(name,sc):
    labs=[]
    for sp,_ in sc:
        if sp in('M','F','M2','F2') and sp not in labs:labs.append(sp)
    if not labs:return sc
    h=int(hashlib.sha1(name.encode()).hexdigest(),16)
    accent_ok=not re.search(r'(^|-)a2|a2-',name)
    acc_i=(h>>8)%len(labs) if accent_ok and (h>>4)%10<5 else -1
    used=set();m={}
    for i,l in enumerate(labs):
        fem=l.startswith('F')
        pool=(_FA if fem else _MA) if i==acc_i else (_FN if fem else _MN)
        j=(h>>(12+3*i))%len(pool)
        for t in range(len(pool)):
            c=pool[(j+t)%len(pool)]
            if c[0] not in used:break
        used.add(c[0]);m[l]=c
    for l,c in m.items():
        key='D:'+c[0];VOICE[key]=c;m[l]=key
    return [(m.get(sp,sp),t) for sp,t in sc]
errs=[];warn=[]
def E(m):errs.append(m)
gr=open(os.path.join(ROOT,'grammar.js'),encoding='utf8').read()
GIDS=set(re.findall(r'"id":"([a-z0-9-]+)","lv"',gr))
SKILL={'gist','detail','inference','attitude','purpose','vocab','spelling','reference','coherence','collocation','word-formation','transformation'}
def tags(t,P):
    if not t:E(P+': etiket yok');return
    for x in t:
        if x not in SKILL and x not in GIDS:E(P+': bilinmeyen etiket '+x)
audio=[]
def aud(owner,pid,sc,P):
    if not pid:E(P+': ses kimliği yok');return
    if not sc or any(len(x)!=2 or x[0] not in VOICE or not x[1].strip() for x in sc):E(P+': ses metni hatalı')
    audio.append((owner+'-'+pid,sc))
def gaps(txt,n,P):
    for i in range(1,n+1):
        if '(%d) ______'%i not in txt:E(P+': boşluk %d yok'%i)
    if '(%d) ______'%(n+1) in txt:E(P+': fazla boşluk')
def part(p,owner,P):
    ty=p.get('ty');P=P+'.'+str(p.get('k') or p.get('id'))
    for f in('k','nm','ins'):
        if not p.get(f):E(P+': '+f+' yok')
    txt=p.get('p');txt='\n'.join(txt) if isinstance(txt,list) else (txt or '')
    if p.get('sc') and not p.get('noaud'):aud(owner,p.get('id'),p['sc'],P)
    if ty=='mc':
        for i,q in enumerate(p['q']):
            n=len(q['o'])
            if n not in(3,4) or len(set(q['o']))!=n:E(P+'[%d]: şık'%i)
            if not 0<=q['a']<n:E(P+'[%d]: cevap'%i)
            tags(q.get('tg'),P+'[%d]'%i)
            if not q.get('e'):E(P+'[%d]: açıklama yok'%i)
            if q.get('sc'):aud(owner,q.get('id'),q['sc'],P+'[%d]'%i)
            if q.get('xs') not in(None,'sign','msg'):E(P+'[%d]: xs sign/msg olmalı'%i)
            if q.get('im') is not None:
                if set(q['im'])!=set(q['o']):E(P+'[%d]: im anahtarları şıklarla aynı olmalı'%i)
                for f in q['im'].values():
                    if not os.path.exists(os.path.join(ROOT,'img','pet',f+('' if f.endswith(('.jpg','.png')) else '.svg'))):E(P+'[%d]: resim yok '%i+f)
    elif ty=='match':
        L=[o[0] for o in p['opts']]
        if len(set(L))!=len(L):E(P+': harf tekrarı')
        for i,q in enumerate(p['q']):
            if q['a'] not in L:E(P+'[%d]: cevap'%i)
            tags(q.get('tg'),P+'[%d]'%i)
            if not q.get('e'):E(P+'[%d]: açıklama yok'%i)
        if p.get('uniq') and len(set(q['a'] for q in p['q']))!=len(p['q']):E(P+': cevaplar tekrar etmemeli')
    elif ty=='gap':
        L=[o[0] for o in p['opts']];n=len(p['a'])
        gaps(txt,n,P)
        if len(set(p['a']))!=n or any(a not in L for a in p['a']):E(P+': cevaplar')
        if len(p['tg'])!=n or len(p['e'])!=n:E(P+': tg/e sayısı')
        for i,t in enumerate(p['tg']):tags(t,P+'[%d]'%i)
    elif ty=='cloze':
        n=len(p['o']);gaps(txt,n,P)
        if len(p['e'])!=n:E(P+': açıklama sayısı')
        for i,(o,a,t) in enumerate(p['o']):
            if len(o) not in(3,4) or len(set(o))!=len(o) or not 0<=a<len(o):E(P+'[%d]: şık'%i)
            tags(t,P+'[%d]'%i)
    elif ty=='open':
        n=len(p['a']);gaps(txt,n,P)
        if len(p['tg'])!=n or len(p['e'])!=n:E(P+': tg/e sayısı')
        if p.get('st') and len(p['st'])!=n:E(P+': kök sayısı')
        for i,a in enumerate(p['a']):
            if not a or any(not x.strip() for x in a):E(P+'[%d]: cevap boş'%i)
            tags(p['tg'][i],P+'[%d]'%i)
            if p.get('one') and any(' ' in x for x in a):E(P+'[%d]: tek kelime olmalı'%i)
    elif ty=='kwt':
        for i,q in enumerate(p['q']):
            if '______' not in q['s2'] or not q['a'] or not q['key']:E(P+'[%d]: kwt'%i)
            for a in q['a']:
                if q['key'].lower() not in a.lower():E(P+'[%d]: cevap anahtar kelimeyi içermeli: '%i+a)
                wn=len(a.split())
                if not(2<=wn<=q.get('mx',5)):E(P+'[%d]: kelime sayısı %d'%(i,wn))
            tags(q.get('tg'),P+'[%d]'%i)
    else:E(P+': bilinmeyen tür '+str(ty))
def wtask(w,P):
    P=P+'.'+w.get('id','?')
    for lb,tx in w.get('more',[]):
        n=len(tx.split())
        if not(w['min']<=n<=w['max']+25):warn.append(P+': ek örnek %d kelime'%n)
    for f in('id','part','t','in','mail','pts','min','max','model'):
        if f not in w:E(P+': '+f+' yok')
    if w.get('min',0)>=w.get('max',0):E(P+': min/max')
    n=len(w.get('model','').split())
    if not(w['min']<=n<=w['max']+25):warn.append(P+': örnek cevap %d kelime'%n)
def spart(s,P):
    P=P+'.'+s.get('id','?')
    for f in('id','t','ins','q'):
        if not s.get(f):E(P+': '+f+' yok')
    for q in s['q']:
        if len(q)!=4 or q[1]<10 or not q[3]:E(P+': soru biçimi')
        for a in (q[3] if isinstance(q[3],list) else [q[3]]):
            n=len(a.split()); r={'a2':1.5,'b1':1.8,'b2':2.0,'c1':2.1}.get(s['id'][:2],1.8)
            if isinstance(q[3],list) and not(q[1]*r*0.6<=n<=q[1]*r*1.45):warn.append(P+': konuşma örneği %d kelime (%d sn)'%(n,q[1]))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'src'))
LV=['A2','B1','B2','C1'];NAME={x:x for x in LV}
exams=[];prac={}
ONLY=[x for x in os.environ.get('KD_LV','').split(',') if x]   # örn. KD_LV=A2,B1: yalnızca bu seviyeler (sesi hazır olmayanları yayına almamak için)
for lv in LV:
    if ONLY and lv not in ONLY:continue
    f=os.path.join(HERE,'src',lv.lower()+'.py')
    if not os.path.exists(f):continue
    spec=importlib.util.spec_from_file_location(lv.lower(),f);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    import glob as _gl,fx as _fx   # yeni düzende yeniden yazılan eski sınavlar: src/x_<sv>_<n>.py çizimleri tamamsa eskisinin yerine geçer (konuşma bölümü eskiden kalır)
    for _i,_X in enumerate(m.EXAMS):
        _f=os.path.join(HERE,'src','x_'+_X['id'].replace('-','_')+'.py')
        if not os.path.exists(_f) or _X['sec']['S']['parts'][0]['id'].startswith('x'):continue
        _s=importlib.util.spec_from_file_location('xy',_f);_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m);_N=_fx.build(_m.X)
        _yok=[v for q in _N['sec']['L']['parts'][0]['q'] for v in q['im'].values() if not os.path.exists(os.path.join(ROOT,'img','pet',v+('' if v.endswith(('.jpg','.png')) else '.svg')))]
        if _yok:print('BEKLİYOR %s: %d çizim eksik, eski sürüm kullanıldı'%(_X['id'],len(_yok)));continue
        _N['sec']['S']=_X['sec']['S'];m.EXAMS[_i]=_N
    import konusma2 as _k2
    for _X in m.EXAMS:
        if _X['id'] not in _k2.K:continue
        _q,_a,_b,_mo=_k2.K[_X['id']];_p=next(p for p in _X['sec']['S']['parts'] if p['p']==2);_n='pet/x'+_X['id'].replace('-','')+'-s-%d.jpg'
        _p['img']=[['🖼️','Resim %d: %s'%(k,c[0]),_n%k,c[1]] for k,c in((1,_a),(2,_b))];_o=_p['q'][0];_p['q']=[[_q or _o[0],_o[1],_o[2],_mo]]
    for X in m.EXAMS:
        X.setdefault('lv',lv);X.setdefault('name',NAME[lv]);P=X['id']
        for sk in(('R','L','S') if X.get('v')==2 else ('R','L','W','S')):
            if sk not in X['sec']:E(P+': bölüm yok '+sk)
        if X.get('v')==2:
            for sk in 'LR':
                n=sum(len(p.get('q') or p.get('a') or p.get('o')) for p in X['sec'][sk]['parts'])
                if n!=35:E(P+': %s %d soru (35 olmalı)'%(sk,n))
        for p in X['sec']['R']['parts']+X['sec']['L']['parts']:part(p,X['id'],P)
        for t in X['sec'].get('W',{}).get('tasks',[]):
            for w in (t['choice'] if 'choice' in t else [t]):wtask(w,P)
        for s in X['sec']['S']['parts']:spart(s,P)
        exams.append(X)
    pr=m.PRAC;P='prac-'+lv
    mf=os.path.join(HERE,'src','more_'+lv.lower()+'.py')   # ek çalışma parçaları (özgün Use of English alıştırmaları)
    if os.path.exists(mf):
        sp0=importlib.util.spec_from_file_location('more'+lv,mf);mm=importlib.util.module_from_spec(sp0);sp0.loader.exec_module(mm)
        for sk,L in mm.MORE.items():pr.setdefault(sk,[]).extend(L)
    for fn_ in ('parts_fill.py','parts_fill2.py','parts_fill3.py','parts_fill4.py'):   # hocanın Part 1-5 düzeni için eksik kalan / takviye çalışma parçaları
        ff=os.path.join(HERE,'src',fn_)
        if os.path.exists(ff):
            spf=importlib.util.spec_from_file_location('fill'+fn_[:-3],ff);mf_=importlib.util.module_from_spec(spf);spf.loader.exec_module(mf_)
            for sk,L in mf_.FILL.get(lv,{}).items():pr.setdefault(sk,[]).extend(L)
    import setler   # Çalışma setleri (src/set_<sv>_<n>.py)
    for sk,L in setler.yukle(lv).items():pr.setdefault(sk,[]).extend(L)
    for x in pr.get('L',[]):
        if x['id']=='b1l3d':x['tp']=0   # beşinci tek Part 4 parçası: setlerin sırası kaymasın, ek alıştırmada kalır
    try:
        import importlib;_of=importlib.import_module('opt_fix') if True else None
    except Exception:_of=None
    if _of:_of.apply(pr,warn);_of.apply_gap(pr)
    xf=os.path.join(HERE,'src','extra_'+lv.lower()+'.py')   # ek örnek cevaplar
    if os.path.exists(xf):
        sp=importlib.util.spec_from_file_location('x'+lv,xf);xm=importlib.util.module_from_spec(sp);sp.loader.exec_module(xm)
        for w in pr.get('W',[]):
            if w['id'] in xm.W:w['more']=[list(x) for x in xm.W[w['id']]]
            else:warn.append(P+': ek yazma örneği yok '+w['id'])
        for t in pr.get('S',[]):
            if t['id'] not in xm.S:warn.append(P+': ek konuşma örneği yok '+t['id']);continue
            ms=xm.S[t['id']]
            if len(ms)!=len(t['q']):E(P+'.'+t['id']+': ek örnek sayısı soru sayısıyla uyuşmuyor');continue
            t['q']=[[q[0],q[1],q[2],list(m2)] for q,m2 in zip(t['q'],ms)]
    for sk in('R','L','W','S'):
        if len(pr.get(sk,[]))<5:warn.append(P+': %s çalışma sayısı %d'%(sk,len(pr.get(sk,[]))))
    ids=[x['id'] for sk in 'RLWS' for x in pr.get(sk,[])]
    if len(ids)!=len(set(ids)):E(P+': kimlik tekrarı')
    for p in pr.get('R',[])+pr.get('L',[]):
        if not p.get('t'):E(P+'.'+p['id']+': başlık (t) yok')
        part(p,'p'+lv.lower(),P)
    for w in pr.get('W',[]):wtask(w,P)
    for s in pr.get('S',[]):spart(s,P)
    prac[lv]=pr
if not ONLY:   # fazla uzun okuma metinlerini seviyelere ve bölümlere dağıt
    import okuma_dagit as _od
    for lv_,p_ in _od.apply(prac):part(p_,'p'+lv_.lower(),'dagit-'+lv_)
    _i=[x['id'] for l_ in prac for x in prac[l_]['R']]
    if len(_i)!=len(set(_i)):E('okuma_dagit: kimlik tekrarı')
XF=os.path.join(HERE,'src','extra_exam.py')   # sınav sonuç ekranı için ek örnek cevaplar
if os.path.exists(XF):
    sp=importlib.util.spec_from_file_location('xexam',XF);xm=importlib.util.module_from_spec(sp);sp.loader.exec_module(xm)
    for X in exams:
        for t in X['sec'].get('W',{}).get('tasks',[]):
            for w in (t['choice'] if 'choice' in t else [t]):
                if w['id'] in xm.W:w['more']=[list(x) for x in xm.W[w['id']]];wtask(w,X['id'])
                else:warn.append(X['id']+': ek yazma örneği yok '+w['id'])
        for sp_ in X['sec']['S']['parts']:
            if X.get('v')==2:continue
            if sp_['id'] not in xm.S:warn.append(X['id']+': ek konuşma örneği yok '+sp_['id']);continue
            ms=xm.S[sp_['id']]
            if len(ms)!=len(sp_['q']):E(X['id']+'.'+sp_['id']+': ek örnek sayısı');continue
            sp_['q']=[[q[0],q[1],q[2],list(m2)] for q,m2 in zip(sp_['q'],ms)];spart(sp_,X['id'])
_tt=importlib.util.spec_from_file_location('titles',os.path.join(HERE,'src','titles.py'));_tm=importlib.util.module_from_spec(_tt);_tt.loader.exec_module(_tm)
for lv,pr in prac.items():
    for k in 'RLWS':
        for x in pr.get(k,[]):
            if x['id'] in _tm.T:x['t']=_tm.T[x['id']]
            else:warn.append('İngilizce başlık yok: '+x['id'])
def _imgcap(parts):
    for t in parts:
        for im in t.get('img',[]):
            if len(im)==4 and im[2].startswith('pet/'):
                if not os.path.exists(os.path.join(ROOT,'img',im[2]+('' if im[2].endswith(('.jpg','.png')) else '.svg'))):E('resim yok: '+im[2])
            elif len(im)>=3:
                if im[2] not in _tm.IMG:E('İngilizce resim açıklaması yok: '+im[2])
                else:im[:]=im[:3]+[_tm.IMG[im[2]]]
for X in exams:_imgcap(X['sec']['S']['parts'])
for lv,pr in prac.items():_imgcap(pr.get('S',[]))
names=[a[0] for a in audio]
if len(names)!=len(set(names)):E('ses adı tekrarı: '+str([n for n in names if names.count(n)>1]))
for w in warn:print('UYARI:',w)
if errs:
    print('\n'.join('HATA: '+e for e in errs));sys.exit(1)
AD=os.path.join(ROOT,'audio','sx');os.makedirs(AD,exist_ok=True)
if '--no-audio' not in sys.argv:
    k=None;todo=[];import sesler as S2
    SINAV={X['id']+'-'+i:(X['id'],i,p['k']) for X in exams for p in X['sec']['L']['parts'] for i in ([p['id']] if p.get('sc') else [q['id'] for q in p['q'] if q.get('sc')])}
    for name,sc in audio:
        # bütün kayıtlar: sesler.py (hocanın temposu, çoğunluk Amerikan)
        if name not in SINAV:SINAV[name],sc=S2.calisma(name,sc)
        P=S2.plan(*SINAV[name],sc);sig=S2.imza(sc,P);mp3=os.path.join(AD,name+'.mp3');sg=mp3+'.sig'
        if not(os.path.exists(mp3) and os.path.exists(sg) and open(sg).read()==sig):todo.append((name,sc,mp3,sg,sig))
    for name,sc,mp3,sg,sig in todo:
        S2.uret(*SINAV[name],sc,mp3);open(sg,'w').write(sig);print('ses:',name,flush=True)
    keep=set(n+'.mp3' for n in names)|set(n+'.mp3.sig' for n in names)
    for f in ([] if ONLY else os.listdir(AD)):
        if f not in keep:os.remove(os.path.join(AD,f));print('silindi:',f)
out='/* Seviye sınavları ve çalışma bölümü (beta). tools/sinav/build.py ile üretilir; elle düzenleme. */\nwindow.SINAV='+json.dumps({'exams':exams,'prac':prac},ensure_ascii=False,separators=(',',':'))+';\n'
open(os.path.join(ROOT,'sinav.js'),'w',encoding='utf8').write(out)
print('tamam: %d sınav, %d ses, %d KB'%(len(exams),len(audio),len(out)//1024))
