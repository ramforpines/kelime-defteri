#!/usr/bin/env python3
"""Tek sınavı denetler: python3 fx_check.py a2_2 [--metin]  → sayı/biçim hataları, uzun şık uyarıları; --metin: cevapsız düz metin + anahtar dosyası (/tmp/fx_<ad>.txt, .key)"""
import sys,os,importlib.util,re
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'src'))
import fx
n=sys.argv[1];s=importlib.util.spec_from_file_location('x',os.path.join(H,'src','x_%s.py'%n));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
E=fx.build(m.X);txt,key=fx.plain(E)
g=set(re.findall(r'"id":"([\w-]+)"',open(os.path.join(H,'..','..','grammar.js'),encoding='utf8').read()))|set(re.findall(r"id:'([\w-]+)'",open(os.path.join(H,'..','..','grammar.js'),encoding='utf8').read()))
src=open(os.path.join(H,'build.py'),encoding='utf8').read();sk=set(re.findall(r"'([\w-]+)'",re.search(r'^SKILL\s*=.*?$',src,re.M).group(0)))
V=set(re.findall(r"'(\w+)':",re.search(r'^VOICE=.*?\n\s*\'IF.*?$',src,re.M|re.S).group(0)));bad=[]
def tg(t,P):
    for x in t:
        if x not in g and x not in sk:bad.append(P+': bilinmeyen etiket '+x)
for sec in 'LR':
    for p in E['sec'][sec]['parts']:
        for q in p.get('q') or []:tg(q['tg'],p['k'])
        for o in p.get('o') or []:tg(o[2],p['k'])
        for v,_ in (p.get('sc') or [])+[x for q in p.get('q') or [] for x in q.get('sc') or []]:
            if v not in V:bad.append(p['k']+': bilinmeyen ses '+v)
im=[f for q in E['sec']['L']['parts'][0]['q'] for f in q['im'].values()]+[x[2][4:] for x in (E['sec']['S']['parts'][1]['img'] if 'S' in E['sec'] else [])]
sys.path.insert(0,os.path.join(H,'realfoto'))
from gorsel_x import G
D2=m.X.get('duzen')==2;uret=[]
for f in im:
    if not os.path.exists(os.path.join(H,'..','..','img','pet',f+('' if f.endswith(('.jpg','.png')) else '.svg'))):
        if D2 and G.get(f):uret.append(f)
        else:bad.append('resim yok: '+f+(' (gen_plan dosyası çizmeli)' if f in G else ''))
for q in m.X['R1']:
    if q.get('xi') and not os.path.exists(os.path.join(H,'..','..','img','pet',q['xi']+'.svg')):bad.append('tabela yok (gen_tabela.py): '+q['xi'])
for f in im:
    if f.rsplit('.',1)[0] not in G:bad.append('görsel tarifi yok (realfoto/gorsel_x.py): '+f)

def _duz():
    W=lambda s:len(re.findall(r"[A-Za-z0-9'’£.:-]*[A-Za-z0-9][A-Za-z0-9'’-]*",s));X=m.X;lv=X['lv'];o=[]
    R={'A2':dict(L1=(35,50),L3=(240,320),q3=(7,16),o3=(4,11),L5=(40,55),o5=(5,11),P=(28,42),T=(52,75),R5=(130,175),g=(6,14)),
       'B1':dict(L1=(48,65),L3=(400,480),q3=(9,20),o3=(6,13),L5=(55,72),o5=(7,14),P=(42,56),T=(75,98),R5=(215,265),g=(8,18)),
       'B2':dict(L1=(58,80),L3=(500,600),q3=(9,24),o3=(8,16),L5=(70,92),o5=(8,16),P=(54,72),T=(92,125),R5=(280,330),g=(9,23)),
       'C1':dict(L1=(65,88),L3=(560,700),q3=(9,26),o3=(9,18),L5=(82,105),o5=(9,18),P=(62,82),T=(110,145),R5=(320,385),g=(10,26))}[lv]
    def c(k,n,v):
        lo,hi=R[k]
        if not lo<=v<=hi:o.append('%s: %d kelime (olması gereken %d-%d)'%(n,v,lo,hi))
    sc=lambda s:sum(W(t) for v,t in s if not t.startswith('#'))
    for i,q in enumerate(X['L1']):c('L1','L1 %s'%'abcdefgh'[i],sc(q['sc']))
    c('L3','L3 kayıt',sc(X['L3']['sc']))
    for i,q in enumerate(X['L3']['q']):
        c('q3','L3 soru %d'%(i+1),W(q['q']));[c('o3','L3 soru %d şık "%s"'%(i+1,x[:30]),W(x)) for x in [q['right']]+q['wrong']]
    for i,s in enumerate(X['L5']['speakers']):c('L5','L5 konuşmacı %d'%(i+1),W(s[1]));c('o5','L5 şık %d'%(i+1),W(s[2]))
    for i,d in enumerate(X['R4']):
        for p in d['people']:c('P','R4-%d kişi "%s"'%(i+1,p[0][:20]),W(p[0]))
        for x in d['texts']:c('T','R4-%d metin "%s"'%(i+1,x[0]),W(x[1]))
    for i,p in enumerate(X['R5']['parts']):
        c('R5','R5-%d toplam'%(i+1),sum(map(W,p['p']))+sum(W(g[0]) for g in p['gaps']));[c('g','R5-%d cümle "%s"'%(i+1,x[:25]),W(x)) for x in [g[0] for g in p['gaps']]+[p['extra']]]
    if any(len(x)!=4 for x in X['L4']['notes']):o.append('L4 şıklı değil (4. alan: 2 yakın okunuşlu yanlış)')
    if any(not q.get('xi') for q in X['R1']):o.append('R1: tabelası (xi) olmayan soru var')
    al=X['L3']['q']+X['R1'];uz=sum(len(q['right'])>max(map(len,q['wrong']))+2 for q in al)
    if uz>len(al)//3:o.append('L3+R1: %d/%d soruda doğru şık en uzun (en çok %d)'%(uz,len(al),len(al)//3))
    ks=sum(len(q['right'])<min(map(len,q['wrong'])) for q in al)
    if ks>len(al)//2:o.append('L3+R1: %d/%d soruda doğru şık en kısa'%(ks,len(al)))
    for q in al:
        n=[len(x) for x in [q['right']]+q['wrong']]
        if max(n)>min(n)*1.5:o.append('şık uzunlukları dengesiz: '+q['q'][:50]+' '+str(n))
    return o
if D2:
    dz=_duz();print('ÖLÇÜ UYARISI %d'%len(dz),*dz,sep='\n  ');print('Gemini ile üretilecek çizim:',len(uret))
print('HATA %d'%len(bad),*bad,sep='\n  ');print('soru',len(key));print('UYARI',*fx.stats(E),sep='\n  ')
t=' '.join(re.findall(r"[a-z']+",txt.lower()));print('kelime: okuma+dinleme',len(t.split()))
if '--metin' in sys.argv:open('/tmp/fx_%s.txt'%n,'w').write(txt);open('/tmp/fx_%s.key'%n,'w').write('\n'.join('%s %s'%k for k in key));print('yazıldı /tmp/fx_%s.txt'%n)
