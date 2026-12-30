#!/usr/bin/env python3
"""python3 set_check.py b1_5 (yalnız okuma dosyası: oku_b1_9) : Çalışma setini denetler, anahtarsız metni /tmp/set_<ad>.txt, anahtarı .key olarak yazar"""
import sys,os,re,importlib.util
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/src')
import setler,fx
n=sys.argv[1];D='oku' if n[:4]=='oku_' else 'set';n=n[4:] if D=='oku' else n;s=importlib.util.spec_from_file_location('s',H+'/src/%s_%s.py'%(D,n));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);X=m.S;O=setler.build(X)
bad=[];uy=[];T=[];K=[];c=0;W=lambda t:len(re.findall(r"[A-Za-z0-9£][A-Za-z0-9'’.:,£-]*",t));N=lambda t:re.sub(' +',' ',re.sub('[^a-z0-9 ]','',t.lower().replace('-',' ')))
if '%s_%d'%(X['lv'].lower(),X['n'])!=n:bad.append('lv/n dosya adıyla uyuşmuyor')
R={'A2':dict(L1=(30,45),L3=(200,260),L4=(130,160),L5=(35,45),R1=(15,30),R2=(120,150),R3=(200,250),P=(25,35),T=(40,55),R5=(170,210)),'B1':dict(L1=(40,55),L3=(320,400),L4=(180,220),L5=(45,60),R1=(20,35),R2=(150,180),R3=(300,360),P=(35,45),T=(60,80),R5=(280,330)),
'B2':dict(L1=(50,70),L3=(420,500),L4=(230,280),L5=(60,75)),'C1':dict(L1=(60,75),L3=(480,560),L4=(260,320),L5=(70,85))}[X['lv']]
def L(k,ad,v):
    lo,hi=R[k]
    if not lo*.93<=v<=hi*1.07:uy.append('%s: %d kelime (%d-%d)'%(ad,v,lo,hi))
S0=lambda sc:sum(W(t) for v,t in sc)
def kanit(ad,e,*txt):
    t=N(' '.join(txt))
    q=re.findall(r'"([^"]+)"',e)
    if not q:uy.append(ad+': açıklamada kanıt alıntısı yok')
    for a in q:
        for p in re.split(r'\.\.\.|…',a):
            if len(N(p).strip())>3 and N(p).strip() not in t:bad.append('%s: alıntı metinde yok: %s'%(ad,p))
def sik(ad,q):
    w=[len(x) for x in q['wrong']];r=len(q['right'])
    if r>max(w)+3:uy.append('%s: doğru şık en uzun (%d>%d) %s'%(ad,r,max(w),q['right']))
    for t in q['tg']:
        if t not in 'gist detail inference attitude purpose vocab reference coherence collocation word-formation'.split():bad.append(ad+': etiket '+t)
if 'L1' in X:
    for k in('L1','L2'):
        for i,q in enumerate(X[k]['q']):ad='%s-%d'%(k,i+1);L('L1',ad,S0(q['sc']));sik(ad,q);kanit(ad,q['e'],*[t for v,t in q['sc']])
    L('L3','L3',S0(X['L3']['sc']));L('L4','L4',S0(X['L4']['sc']));x4=' '.join(t for v,t in X['L4']['sc'])
    for i,q in enumerate(X['L3']['q']):sik('L3-%d'%(i+1),q);kanit('L3-%d'%(i+1),q['e'],*[t for v,t in X['L3']['sc']])
    for l,a,e,w in X['L4']['notes']:
        kanit('L4 '+a,e,x4)
        for y in w:
            if re.search(r'\b'+re.escape(y.lower())+r'\b',x4.lower()):bad.append('L4 yanlış şık kayıtta geçiyor: '+y)
    for i,(v,t,o,e) in enumerate(X['L5']['speakers']):L('L5','L5-%d'%(i+1),W(t));kanit('L5-%d'%(i+1),e,t)
    for sc in [q['sc'] for k in('L1','L2') for q in X[k]['q']]+[X['L3']['sc'],X['L4']['sc'],X['L5']['speakers']]:
        for v in sc:
            if v[0] not in('M','F','M2','F2','M3','F3'):bad.append('ses etiketi '+v[0])
if 'R1' in X:
    for i,q in enumerate(X['R1']['q']):ad='R1-%d'%(i+1);L('R1',ad,W(q['x']));sik(ad,q);kanit(ad,q['e'],q['x'])
    L('R2','R2',W(' '.join(X['R2']['p'])));L('R3','R3',W(' '.join(X['R3']['p'])));L('R5','R5',W(' '.join(X['R5']['p']))+sum(W(g[0]) for g in X['R5']['gaps']))
    for i,q in enumerate(X['R3']['q']):sik('R3-%d'%(i+1),q);kanit('R3-%d'%(i+1),q['e'],*X['R3']['p'])
    for p in X['R4']['people']:L('P','R4 '+p[0][:15],W(p[0]))
    for t in X['R4']['texts']:L('T','R4 '+t[0],W(t[1]))
def y(sc):
    for v,t in sc:
        if not t.startswith('#'):T.append('   %s: %s'%(v,t))
for p in O['L']+O['R']:
    T.append('\n#### %s · %s'%(p['nm'],p['t']))
    if p.get('sc'):y(p['sc'])
    if p.get('p'):T+=[p['p']] if isinstance(p['p'],str) else p['p']
    if p['ty'] in('match','gap'):T+=['  [%s] %s'%(o[0],' | '.join(o[1:])) for o in p['opts']]
    for i,q in enumerate(p.get('q') or p.get('o') or p.get('a')):
        c+=1
        if p['ty']=='match':T.append(' %d. %s'%(c,q['q']));K.append(q['a'])
        elif p['ty']=='gap':T.append(' %d. boşluk (%d)'%(c,i+1));K.append(q)
        elif p['ty']=='cloze':T.append(' %d. %s'%(c,' / '.join('%s) %s'%('ABCD'[j],o) for j,o in enumerate(q[0]))));K.append('ABCD'[q[1]])
        else:
            if q.get('sc'):y(q['sc'])
            if q.get('x'):T.append('   '+q['x'].replace('\n','\n   '))
            T.append(' %d. %s'%(c,q['q']));T+=['     %s) %s'%('ABCD'[j],o) for j,o in enumerate(q['o'])];K.append('ABCD'[q['a']])
if re.search('[—–]',' '.join(re.findall(r"[^\n]*[ığşçöü][^\n]*",open(H+'/src/%s_%s.py'%(D,n),encoding='utf8').read()))):uy.append('Türkçe satırda uzun tire olabilir')
open('/tmp/%s_%s.txt'%(D,n),'w').write('\n'.join(T));open('/tmp/%s_%s.key'%(D,n),'w').write('\n'.join('%d %s'%(i+1,k) for i,k in enumerate(K)))
print('HATA',len(bad),*bad,sep='\n  ');print('UYARI',len(uy),*uy,sep='\n  ');print('soru',c)
