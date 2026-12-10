#!/usr/bin/env python3
"""Elle yazılmış kalıp soruları denetimi. Kullanım: python3 check_q.py <grup> [<grup> ...]  (src/<grup>_q.py)"""
import sys,os,importlib.util,re
HERE=os.path.dirname(os.path.abspath(__file__))
def load(f,n):
    sp=importlib.util.spec_from_file_location(os.path.basename(f)[:-3],f);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return getattr(m,n)
bad=0
for g in sys.argv[1:]:
    G=load(os.path.join(HERE,'src',g+'.py'),'GROUP');QX=load(os.path.join(HERE,'src',g+'_q.py'),'QX')
    ens=[p['en'] for s in G['sub'] for p in s['items']]
    for e in ens:
        if e not in QX:print('EKSİK',g,e);bad+=1
    for e in QX:
        if e not in ens:print('FAZLA',g,e);bad+=1
    for e,X in QX.items():
        if len(X)!=3:print('3 soru olmalı',g,e);bad+=1;continue
        kinds=[('f1','q'),('f2','q'),('f4','q')]
        for i,x in enumerate(X):
            o=[x.get('c','')]+list(x.get('w',[]))
            if not(3<=len(o)<=4):print('şık sayısı 3-4 olmalı',g,e,i);bad+=1
            if len(set(s.lower().strip() for s in o))!=len(o):print('yinelenen şık',g,e,i);bad+=1
            if not x.get('q') or not x.get('e'):print('q/e boş',g,e,i);bad+=1
            L=[len(s) for s in o]
            if L[0]==max(L) and L[0]>1.4*sorted(L)[-2]:print('uyarı: doğru şık belirgin biçimde en uzun',g,e,i)
            if re.search(r'\b(all of the above|none of the above)\b',' '.join(o),re.I):print('yasak şık',g,e,i);bad+=1
        if i==2 and e.lower().strip(' .?!') not in ' '.join(X[2]['q']+X[2]['c']).lower().replace('...',''):
            pass
print('SORUN:',bad);sys.exit(1 if bad else 0)
