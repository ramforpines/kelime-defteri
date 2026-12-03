#!/usr/bin/env python3
"""Bir konunun pekiştirme sorularına sırasıyla 6/6/5/3 zorluk numarası verir (Q(x, … ilk argüman). python3 tools/grammar/relv.py src/dosya.py"""
import re,sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
i=s.index("'quiz':[");L=[1]*6+[2]*6+[3]*5+[4]*3;k=[0]
def f(m):
    v=L[k[0]] if k[0]<len(L) else 4;k[0]+=1;return m.group(1)+str(v)+','
s=s[:i]+re.sub(r"(\n\s*Q\()\d,",f,s[i:])
open(p,'w',encoding='utf8').write(s);print(p,k[0],'soru')
