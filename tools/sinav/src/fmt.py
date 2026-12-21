"""Hocanın final formatı (Dinleme 35 + Okuma 35 + Konuşma 30): mevcut bir sınavın parçalarını yeniden dizer,
eksik soruları ekler. Kullanım: apply(X, spec). Yeni sorularda doğru şık ilk yazılır, burada karıştırılır."""
import copy,random
NM={'Dinleme':'🎧','Okuma':'📖'}
def nm(sec,part,rng,extra=''):return '%s Part %d%s · Soru %s'%(sec,part,extra,rng)
def _mix(q,seed):
    r=q['o'][q['a']];random.Random(seed).shuffle(q['o']);q['a']=q['o'].index(r)
def Q(id,q,o,e,tg='detail',**kw):
    d=dict(id=id,q=q,o=list(o),a=0,e=e,tg=[tg] if isinstance(tg,str) else tg,**kw);_mix(d,id);return d
def CL(o,e,tg='vocab',seed=''):
    r=o[0];o=list(o);random.Random(seed+r).shuffle(o);return (o,o.index(r),[tg])
def emo(name,s,root):
    import os
    size=76 if len(s.replace('\u200d',''))<=3 else 62
    open(os.path.join(root,'img','pet',name+'.svg'),'w',encoding='utf8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 170"><rect x="2" y="2" width="236" height="166" rx="14" fill="#f4f6fb" stroke="#c9d1e3"/><text x="120" y="108" font-size="%d" text-anchor="middle">%s</text></svg>'%(size,s))
def pictures(q,pics,root,exam):
    """pics: q['o'] sırasıyla emoji sahneleri"""
    q['im']={}
    for i,(o,s) in enumerate(zip(q['o'],pics)):
        f='fmt-%s-%s-%d'%(exam,q['id'],i);emo(f,s,root);q['im'][o]=f
