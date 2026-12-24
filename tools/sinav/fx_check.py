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
im=[f for q in E['sec']['L']['parts'][0]['q'] for f in q['im'].values()]+[x[2][4:] for x in E['sec']['S']['parts'][1]['img']]
for f in im:
    if not os.path.exists(os.path.join(H,'..','..','img','pet',f+('' if f.endswith(('.jpg','.png')) else '.svg'))):bad.append('resim yok: '+f)
sys.path.insert(0,os.path.join(H,'realfoto'))
from gorsel_x import G
for q in m.X['R1']:
    if q.get('xi') and not os.path.exists(os.path.join(H,'..','..','img','pet',q['xi']+'.svg')):bad.append('tabela yok (gen_tabela.py): '+q['xi'])
for f in im:
    if f.rsplit('.',1)[0] not in G:bad.append('görsel tarifi yok (realfoto/gorsel_x.py): '+f)

print('HATA %d'%len(bad),*bad,sep='\n  ');print('soru',len(key));print('UYARI',*fx.stats(E),sep='\n  ')
t=' '.join(re.findall(r"[a-z']+",txt.lower()));print('kelime: okuma+dinleme',len(t.split()))
if '--metin' in sys.argv:open('/tmp/fx_%s.txt'%n,'w').write(txt);open('/tmp/fx_%s.key'%n,'w').write('\n'.join('%s %s'%k for k in key));print('yazıldı /tmp/fx_%s.txt'%n)
