"""python3 sesler_uret.py <kalan> <bölen>: sınav seslerinden payına düşenleri üretir (sinav.js'ten okur); sayım için: python3 sesler_uret.py"""
import sys,os,json
import sesler as S
R=os.path.join(S._H,'..','..');AD=os.path.join(R,'audio','sx')
s=open(os.path.join(R,'sinav.js'),encoding='utf8').read();i=s.index('window.SINAV=')+13;d,_=json.JSONDecoder().raw_decode(s[i:])
L=[(e['id'],x['id'],p['k'],x['sc']) for e in d['exams'] for p in e['sec']['L']['parts'] for x in ([p] if p.get('sc') else p['q']) if x.get('sc')]
for lv,pr in d['prac'].items():
    for x in pr['L']:
        for y in ([x] if x.get('sc') else x['q']):
            if y.get('sc'):
                (e,i,k),sc=S.calisma('p'+lv.lower()+'-'+y['id'],y['sc']);L.append((e,i,k,sc))
def eksik(z):
    e,i,k,sc=z;f=f'{AD}/{e}-{i}.mp3';return not(os.path.exists(f) and os.path.exists(f+'.sig') and open(f+'.sig').read()==S.imza(sc,S.plan(e,i,k,sc)))
if len(sys.argv)<3:
    from collections import Counter
    c=Counter(v[0] for e,i,k,sc in L for v in S.plan(e,i,k,sc)[0].values());a=sum(n for v,n in c.items() if v[0]=='a')
    print(len(L),'kayıt, eksik',sum(map(eksik,L)),'| Amerikan %%%d'%(100*a/sum(c.values())),dict(c));sys.exit()
a,b=map(int,sys.argv[1:3])
for j,z in enumerate(L):
    if j%b!=a or not eksik(z):continue
    e,i,k,sc=z;f=f'{AD}/{e}-{i}.mp3';S.uret(e,i,k,sc,f);open(f+'.sig','w').write(S.imza(sc,S.plan(e,i,k,sc)));print(e,i,flush=True)
print('BITTI',flush=True)
