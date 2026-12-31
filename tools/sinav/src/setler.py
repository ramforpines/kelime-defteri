"""Çalışma setleri (30.12.2026): src/set_<sv>_<n>.py → S sözlüğü; bir set = Çalışma n'nin dinleme (L1-L5) ve/ya da okuma (R1-R5) bölümleri.
Kılavuz: SET_KILAVUZ.md. Doğru cevap metniyle yazılır, şıkları burası karıştırır. build.py her seviyenin PRAC listesine ekler."""
import glob,os,importlib.util,re
import fx
from fx import need,put,spread,mcq,_h
H=os.path.dirname(os.path.abspath(__file__))
INS={'L1':'Beş kısa kayıt dinleyeceksin. Her soru için doğru cevabı seç.','L2':'Beş kısa durum dinleyeceksin. Her biri için doğru seçeneği işaretle.','L3':'Röportajı dinle ve her soru için doğru seçeneği işaretle.',
'L4':'Konuşmayı dinle. Her boşluk için duyduğun kelimeyi seç. Şıkların okunuşu birbirine yakındır.','R1':'Her kısa metni oku ve doğru seçeneği işaretle.','R2':'Metni oku ve her boşluk için doğru seçeneği işaretle.',
'R3':'Metni oku ve her soru için doğru seçeneği işaretle.','R4':'Her kişi için en uygun seçeneği bul. Bir seçenek fazladır.','R5':'Metindeki boşluklara uyan cümleleri seç. İki cümle fazladır.'}
def build(X):
    lv,n=X['lv'],X['n'];b='%sc%d'%(lv.lower(),n);out={'L':[],'R':[]}
    def P(k,t,ty,**kw):
        d=dict(k='C'+k,nm=('Dinleme' if k[0]=='L' else 'Okuma')+' Part '+k[1],ti=('Listening' if k[0]=='L' else 'Reading')+' Part '+k[1],ins=kw.pop('ins',None) or INS[k],id=b+k.lower(),t=t,ty=ty,tp=int(k[1]),**kw);out[k[0]].append(d)
    if 'L1' in X:
        for k in('L1','L2'):
            v=X[k];need(len(v['q'])==5 and all(q.get('sc') and q['q'].endswith('?') for q in v['q']),b+k+': 5 soru, sc, ?');P(k,v['t'],'mc',q=mcq(b,k,v['q'],3,b+k.lower()))
        v=X['L3'];need(len(v['q'])==5,b+' L3: 5 soru');P('L3',v['t'],'mc',sc=[tuple(x) for x in v['sc']],q=mcq(b,'L3',v['q'],3,b+'l3'))
        v=X['L4'];need(len(v['notes'])==5,b+' L4: 5 not');say=' '.join(t for _,t in v['sc']).lower();o=[];ls=[];last=-1
        for i,(x,at) in enumerate(zip(v['notes'],spread(b,'L4',5,3))):
            line,ans,e,wr=x;need(line.count('___')==1 and len(wr)==2 and ans not in wr,'%s L4 %d: biçim'%(b,i+1))
            f=[m.start() for m in re.finditer(r'\b'+re.escape(ans.lower())+r'\b',say) if m.start()>last];need(f,'%s L4 %d: cevap kayıtta sırayla geçmiyor: %s'%(b,i+1,ans));last=f[0]
            ls.append(line.replace('___','(%d) ______'%(i+1)));oo,a=put(dict(right=ans,wrong=wr),at,b+'L4%d'%i);o.append([oo,a,['detail']])
        P('L4',v['t'],'cloze',title=v['t'],sc=[tuple(x) for x in v['sc']],p='\n'.join(ls),o=o,e=[x[2] for x in v['notes']])
        v=X['L5'];need(len(v['speakers'])==5,b+' L5: 5 konuşmacı');od=sorted(range(5),key=lambda i:_h(b,'L5',i))
        if od==sorted(od):od=od[1:]+od[:1]
        opts=[None]*5;q=[];sc=[]
        for i,(vo,tx,opt,e) in enumerate(v['speakers']):
            opts[od[i]]=['ABCDE'[od[i]],opt];q.append(dict(q='Speaker %d'%(i+1),a='ABCDE'[od[i]],tg=['gist'],e=e));sc.append((vo,'Speaker %s. '%('one','two','three','four','five')[i]+tx))
            if i<4:sc.append((vo,'#1.2'))
        P('L5',v['t'],'match',ins=v['ins']+' Her harf bir kez kullanılır.',sc=sc,opts=opts,q=q,uniq=True,pl='Seçenekler (A–E)')
    if 'R1' in X:
        v=X['R1'];need(len(v['q'])==5 and all(q.get('x') for q in v['q']),b+' R1: 5 metin');P('R1',v['t'],'mc',q=mcq(b,'R1',v['q'],3))
        v=X['R2'];need(len(v['gaps'])==6,b+' R2: 6 boşluk');tx=' '.join(v['p']);o=[]
        for i,(g,at) in enumerate(zip(v['gaps'],spread(b,'R2',6,4))):
            need('(%d) ______'%(i+1) in tx and len(set(g['wrong']))==3 and g['right'] not in g['wrong'],'%s R2 %d: biçim'%(b,i+1));oo,a=put(g,at,b+'R2%d'%i);o.append([oo,a,g['tg']])
        P('R2',v['t'],'cloze',title=v['t'],p=v['p'],o=o,e=[g['e'] for g in v['gaps']])
        v=X['R3'];need(len(v['q'])==5,b+' R3: 5 soru');P('R3',v['t'],'mc',title=v['t'],p=v['p'],q=mcq(b,'R3',v['q'],4))
        v=X['R4'];T=sorted(v['texts'],key=lambda t:_h(b,'R4',t[0]));nm=[t[0] for t in T];us=[p[1] for p in v['people']]
        need(len(us)==4 and len(T)==5 and len(set(us))==4 and all(u in nm for u in us),b+' R4: 4 kişi 5 metin');A=['ABCDE'[nm.index(u)] for u in us]
        P('R4',v['t'],'match',opts=[['ABCDE'[i],t[0],t[1]] for i,t in enumerate(T)],pl='Metinler (A–E)',uniq=True,q=[dict(q=p[0],a=a,tg=['detail'],e=p[2].replace('{X}',a)) for p,a in zip(v['people'],A)])
        v=X['R5'];need(len(v['gaps'])==4 and len(v['extra'])==2,b+' R5: 4 boşluk 2 fazla');tx=' '.join(v['p']);need(all('(%d) ______'%(i+1) in tx for i in range(4)),b+' R5: boşluk')
        S=sorted([g[0] for g in v['gaps']]+v['extra'],key=lambda t:_h(b,'R5',t));need(len(set(S))==6,b+' R5: tekrar')
        P('R5',v['t'],'gap',title=v['t'],p=v['p'],opts=[['ABCDEF'[i],t] for i,t in enumerate(S)],a=['ABCDEF'[S.index(g[0])] for g in v['gaps']],tg=[['coherence']]*4,e=[g[1] for g in v['gaps']])
    return out
def yukle(lv):
    D=[]
    for f in glob.glob(os.path.join(H,'set_%s_*.py'%lv.lower()))+glob.glob(os.path.join(H,'oku_%s_*.py'%lv.lower())):   # oku_ = yalnız okuma dosyası
        s=importlib.util.spec_from_file_location('set',f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);need(m.S['lv']==lv,f);D.append(m.S)
    D.sort(key=lambda x:x['n']);o={'L':[],'R':[]}
    for x in D:
        r=build(x);o['L']+=r['L'];o['R']+=r['R']
    return o
