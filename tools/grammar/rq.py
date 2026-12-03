#!/usr/bin/env python3
"""Pekiştirme yenileme yardımcısı.
  rq.py show <id>          konu özeti (başlık, form, kullanımlar, eski soru etiketleri)
  rq.py put <dosya.txt>    dosyadaki '@@ konu-id' başlıklı Q(...) bloklarını ilgili src dosyasına yazar, zorlukları 6/6/5/3 yapar
  rq.py prune              artık hiçbir soruyla eşleşmeyen notes/ ve notes/deep kayıtlarını siler"""
import sys,os,re,glob,json,subprocess,importlib.util
H=os.path.dirname(os.path.abspath(__file__));SRC=os.path.join(H,'src')
def find(tid):
    for p in sorted(glob.glob(os.path.join(SRC,'*.py'))):
        s=open(p,encoding='utf8').read();i=s.find("'id':'%s'"%tid)
        if i>=0:return p,s,i
    raise SystemExit('konu yok: '+tid)
def block(s,i):
    a=s.index("'quiz':[",i)+len("'quiz':[");e=re.search(r"\n\s*\]\s*\}",s[a:]);return a,a+e.start()
cmd=sys.argv[1]
if cmd=='show':
    sys.path.insert(0,H);import gl
    for tid in sys.argv[2:]:
        p,s,i=find(tid);ns={'Q':gl.Q};exec(compile(s,p,'exec'),ns)
        t=[x for x in ns['TOPICS'] if x['id']==tid][0]
        print('##',tid,t['lv'],t['title'],'|',os.path.basename(p))
        print('form:',' · '.join(f['k']+': '+re.sub(r'<[^>]+>','',f['p']) for f in t['form']))
        print('uses:',' · '.join(u['h'] for u in t['uses']))
        print('mistakes:',' · '.join(m['bad']+' → '+m['good'] for m in t['mistakes']))
        print('eski etiketler:',', '.join(sorted({q['t'] for q in t['quiz']})))
elif cmd=='ex':   # konu anlatımındaki İngilizce örnekler (soru yazarken tekrar etmemek için)
    G=json.loads(subprocess.run(['node','-e',"global.window={};require(process.argv[1]+'/grammar.js');process.stdout.write(JSON.stringify(window.GRAMMAR))",os.path.dirname(os.path.dirname(H))],capture_output=True,check=True).stdout)
    sys.path.insert(0,H);import overlap_ex
    for t in G:
        if t['id'] in sys.argv[2:]:print('##',t['id'],' | '.join(sorted({re.sub(r'\*','',e) for e in overlap_ex.exs(t)}))[:1800])
elif cmd=='put':
    txt=open(sys.argv[2],encoding='utf8').read()
    for m in re.finditer(r"@@\s*(\S+)\n(.*?)(?=\n@@|\Z)",txt,re.S):
        tid,body=m.group(1),m.group(2).strip('\n')
        n=len(re.findall(r"^\s*Q\(",body,re.M))
        if n!=20:raise SystemExit('%s: %d soru (20 olmalı)'%(tid,n))
        L=[1]*6+[2]*6+[3]*5+[4]*3;k=[0]
        def f(mm):
            v=L[k[0]];k[0]+=1;return mm.group(1)+str(v)+','
        body=re.sub(r"(^\s*Q\()\d,",f,body,flags=re.M)
        dqf=os.path.join(H,'dq',tid+'.py')
        if os.path.exists(dqf):
            dqs=open(dqf,encoding='utf8').read()
            for st in re.findall(r"^\s*Q\(\d,'[^']*',(\"[^\"]*\"|'(?:[^'\\]|\\.)*')",body,re.M):
                if '___' in st and st[1:-1] in dqs:print('UYARI dq ile aynı soru:',tid,st[:60])
        p,s,i=find(tid);a,b=block(s,i)
        s=s[:a]+'\n'+body.rstrip(',\n')+',\n'+s[b:]
        open(p,'w',encoding='utf8').write(s);print('yazıldı',tid,os.path.basename(p))
elif cmd=='prune':
    sys.path.insert(0,H);import gl;used=set()
    for t in json.load(open(os.path.join(H,'existing.json'),encoding='utf8')):
        for q in t['quiz']+t.get('dq',[]):used.add((q['q'],q['o'][q['a']]) if 'q' in q else (q['stem'],q['right']))
    for p in glob.glob(os.path.join(SRC,'*.py')):
        ns={'Q':gl.Q};exec(compile(open(p,encoding='utf8').read(),p,'exec'),ns)
        for t in ns['TOPICS']:
            for q in t['quiz']:used.add((q['stem'],q['right']) if 'stem' in q else (q['q'],q['o'][q['a']]))
    for p in glob.glob(os.path.join(H,'dq','*.py')):
        ns={'Q':gl.Q,'__file__':p};exec(compile(open(p,encoding='utf8').read(),p,'exec'),ns)
        for k,v in ns.items():
            if isinstance(v,list):
                for q in v:
                    if isinstance(q,dict) and 'stem' in q:used.add((q['stem'],q['right']))
                    elif isinstance(q,dict) and 'q' in q and 'o' in q:used.add((q['q'],q['o'][q['a']]))
    def N(stem,right,why,wrongs=None):return dict(stem=stem,right=right,why=why,wrongs=wrongs or {})
    def D(stem,right,wrongs,why=None):return dict(stem=stem,right=right,wrongs=wrongs,why=why)
    for p in sorted(glob.glob(os.path.join(H,'notes','*.py'))+glob.glob(os.path.join(H,'notes','deep','*.py'))):
        if os.path.basename(p).startswith('_'):continue
        deep='/deep/' in p;sp=importlib.util.spec_from_file_location('x',p);mo=importlib.util.module_from_spec(sp);mo.N=N;mo.D=D;sp.loader.exec_module(mo)
        L=mo.DEEP if deep else mo.NOTES;keep=[e for e in L if (e['stem'],e['right']) in used]
        if len(keep)==len(L):continue
        if not keep:os.remove(p);print('silindi',os.path.relpath(p,H));continue
        if deep:out='DEEP=[\n'+''.join('D(%r,%r,%r%s),\n'%(e['stem'],e['right'],e['wrongs'],(','+repr(e['why'])) if e['why'] else '') for e in keep)+']\n'
        else:out='NOTES=[\n'+''.join('N(%r,%r,%r,%r),\n'%(e['stem'],e['right'],e['why'],e['wrongs']) for e in keep)+']\n'
        open(p,'w',encoding='utf8').write(out);print('kısaltıldı',os.path.relpath(p,H),len(L),'→',len(keep))
