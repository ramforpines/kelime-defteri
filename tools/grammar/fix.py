#!/usr/bin/env python3
"""Toplu metin değişimi: her satır  dosya.py :: ESKİ ==> YENİ  (src/ içinde, birebir). # ile başlayan satırlar atlanır."""
import sys,os
H=os.path.dirname(os.path.abspath(__file__))
for ln in open(sys.argv[1],encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln.strip() or ln.startswith('#'):continue
    f,rest=ln.split(' :: ',1);a,b=rest.split(' ==> ',1)
    p=os.path.join(H,'src',f.strip());s=open(p,encoding='utf8').read()
    if a not in s:print('YOK',f,a[:70]);continue
    open(p,'w',encoding='utf8').write(s.replace(a,b))
