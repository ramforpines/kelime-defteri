#!/usr/bin/env python3
"""Pekiştirme sorusu konu anlatımındaki örneği tekrar ediyor mu? python3 tools/grammar/overlap.py [konu-id ...]
Soru cümlesi (boşluk doğru şıkla doldurulmuş) anlatımdaki bir örnekle aynıysa ya da içerik kelimelerinin %60'ı ortaksa listeler."""
import json,re,sys,os,subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
G=json.loads(subprocess.run(['node','-e',"global.window={};require(process.argv[1]+'/grammar.js');process.stdout.write(JSON.stringify(window.GRAMMAR))",ROOT],capture_output=True,check=True).stdout)
STOP=set('a an the to of in on at by for with and or but is are was were be been am do does did i you he she it we they my your his her our their this that there not have has had will would can could'.split())
def toks(s):return [w for w in re.findall(r"[a-z']+",s.lower().replace('*','')) if w not in STOP]
def exs(t):
    out=[]
    def walk(x):
        if isinstance(x,dict):
            for k,v in x.items():
                if k in('quiz','dq'):continue
                walk(v)
        elif isinstance(x,list):
            if len(x)>=2 and all(isinstance(y,str) for y in x[:2]) and re.search(r'[A-Za-z]',x[0]) and not re.search('[çğıöşüÇĞİÖŞÜ]',x[0]):out.append(x[0])
            for y in x:walk(y)
    walk(t);return out
ids=sys.argv[1:]
tot=0
for t in G:
    if ids and t['id'] not in ids:continue
    E=[(e,set(toks(e))) for e in exs(t)]
    for q in t['quiz']:
        s=q['q'].replace('___',q['o'][q['a']]) if '___' in q['q'] else q['o'][q['a']]
        T=set(toks(s))
        if not T:continue
        for e,ET in E:
            if ET and len(T&ET)/len(T)>=0.6:tot+=1;print('%s | %s  ≈  %s'%(t['id'],s[:70],e[:70]));break
print('benzer:',tot)
