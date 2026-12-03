"""Odak listesi değişimi (Aralık 2026): B1'den 300, B2'den 200 kelime çıkar; yerine en sık 400 ifade ve 100 C2 kelimesi girer.
Çıkarılacaklar 'çıkarılabilirlik' puanıyla seçilir (yüksek = önce çıkar):
  1) anlamı parçalarından çıkarılabilen: un-/re-/dis-… önekli, -less/-ful/-ness/-ly… sonekli (kökü sözlükte, seviyesi ≤), birleşik kelime
  2) Türkçe karşılığı İngilizcesiyle aynı ya da çok benzer (radar, protein, demokrasi…)
  3) seviyesi içinde seyrek (wordfreq) — eşitliği bozar
  Korunur: yöneticinin eklediği kelimeler (admin.json = 1) ve Sınav metinlerinde geçenler.
İfadeler: PHaVE List (Garnier & Schmitt 2015, en sık phrasal verb'ler) önce; kalanı sözlükteki B1–B2 phrasal verb/kolokasyon/kalıp, sıklık tahminiyle (deyim yok).
Çıktı: tools/core/swap_candidates.json (inceleme için). Onaylanan liste tools/core/swap.json'a yazılır, build.py onu uygular."""
import json,os,re,subprocess,difflib,collections
from wordfreq import zipf_frequency as Z
H=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(os.path.dirname(H))
W=json.loads(subprocess.check_output(['node','-e',"global.window={};require('%s/words.js');process.stdout.write(JSON.stringify(window.WORDS))"%ROOT]))
CORE=json.loads(re.search(r'window\.CORE=(\[.*\]);',open(os.path.join(ROOT,'core.js'),encoding='utf8').read()).group(1))
ADM=json.load(open(os.path.join(H,'admin.json'),encoding='utf8'))
low={};[low.setdefault(w[0].strip().lower(),w) for w in W]
LV=['A1','A2','B1','B2','C1','C2'];li=lambda l:LV.index(l) if l in LV else 9
_ix=open(os.path.join(ROOT,'index.html'),encoding='utf8').read()
RMX=set(json.loads(re.search(r'const RMX=new Set\((\[.*?\])\)',_ix).group(1)))
st=open(os.path.join(ROOT,'sinav.js'),encoding='utf8').read().lower()
SN=collections.Counter(re.findall(r"[a-z]{3,}",st))
def insinav(w):
    forms=[w,w+'s',w+'es',w+'ed',w+'d',w+'ing',w[:-1]+'ing',w[:-1]+'ies' if w.endswith('y') else w]
    return sum(SN.get(f,0) for f in forms)>=2
def z(s):return Z(re.sub(r'\(.*?\)','',s).strip(),'en')
# --- 1) saydam türev / birleşik
PRE=['un','in','im','il','ir','dis','re','mis','over','under','out','non','pre','self']
SUF=[('less',''),('ful',''),('ness',''),('ness','y'),('ly',''),('ly','le'),('ily','y'),('ally',''),('able',''),('able','e'),('ment',''),('er',''),('er','e'),('ist',''),('ism',''),('ize',''),('ise',''),('ish',''),('hood',''),('ship','')]
def base_ok(b,lv):return b in low and ' ' not in b and len(b)>=3 and li(low[b][7])<=li(lv)
def defhas(k,b):   # tanımda kök (ya da çekimi) geçiyor mu: anlam gerçekten parçalardan geliyor
    d=re.findall(r"[a-z]+",low[k][1].lower()) if k in low else []
    f={b,b+'s',b+'es',b+'ed',b+'d',b+'ing',b[:-1]+'ing',b+'en',b+'ly',b+'y'}
    return any(x in f for x in d)
def transparent(k,lv):
    r=_transparent(k,lv)
    if not r:return None
    parts=r.split(':',1)[1].split('+')
    return r if any(defhas(k,x) for x in parts if len(x)>=3) else None
def _transparent(k,lv):
    for p in PRE:
        if k.startswith(p) and base_ok(k[len(p):],lv) and len(k)-len(p)>=4:return 'önek:'+p+'+'+k[len(p):]
    for s,a in SUF:
        if k.endswith(s) and len(k)>len(s)+2:
            b=k[:-len(s)]+a
            if base_ok(b,lv):return 'sonek:'+b+'+'+s
    for i in range(3,len(k)-2):   # birleşik: iki temel kelime (A1–B1)
        a,b=k[:i],k[i:]
        if a in low and b in low and ' ' not in a+b and li(low[a][7])<=2 and li(low[b][7])<=2 and Z(a,'en')>4 and Z(b,'en')>4:return 'birleşik:'+a+'+'+b
    return None
# --- 2) Türkçeyle benzer
def tr_norm(s):
    s=s.lower()
    for a,b in(('ph','f'),('th','t'),('qu','kv'),('x','ks'),('w','v'),('ck','k'),('c','k'),('y','i'),('ou','u'),('ee','i'),('oo','u'),('ea','i')):s=s.replace(a,b)
    for a,b in(('tion','syon'),('sion','syon'),('ism','izm'),('ical','ik'),('ic','ik'),('ity','ite'),('ogy','oji'),('ive','if'),('ary','er')):pass
    return s
TRMAP=str.maketrans('çğıöşüâî','cgiosuai')
def cognate(w):
    e=tr_norm(w[0].strip());best=0;hit=''
    for t in re.findall(r"[a-zçğıöşüâî]{4,}",w[2].lower()):
        t2=t.translate(TRMAP)
        for suf in('','i','ı'):
            r=difflib.SequenceMatcher(None,e,t2[:len(t2)-len(suf)] if suf and t2.endswith(suf) else t2).ratio()
            if r>best:best,hit=r,t
    return (best,hit) if best>=0.78 else (0,'')
# --- çıkarılabilirlik puanı
def score(w):
    k=w[0].strip().lower();why=[];s=0.0
    t=transparent(k,w[7])
    if t:s+=3;why.append(t)
    c,h=cognate(w)
    if c:s+=3;why.append('Türkçe: '+h)
    f=z(k);s+=max(0,5.2-f)*1.2;why.append('sıklık %.1f'%f)
    return s,why
protect=lambda k:ADM.get(k)==1 or insinav(k.lower())
rem={}
for lv,n in(('B1',300),('B2',200)):
    L=[low[x.lower()] for x in CORE if x.lower() in low and low[x.lower()][7]==lv and ' ' not in x and not protect(x)]
    L=sorted(L,key=lambda w:-score(w)[0])
    rem[lv]=[{'w':w[0],'tr':w[2],'s':round(score(w)[0],2),'why':'; '.join(score(w)[1])} for w in L[:n+220]]   # +220 yedek (inceleme sonrası boşluklar dolar)
# --- ifadeler
PHAVE=[x.strip().lower() for x in open(os.path.join(H,'phave.txt'),encoding='utf8') if x.strip() and not x.startswith('#')]
STOPP=set('a an the to of in on at by for with up down out off over about into onto away back around through be do have get go make take come put set one someone something yourself oneself sb sth it its your so as that what not like after see know time'.split())
def zm(s):
    t=[x for x in re.findall(r"[a-z']+",re.sub(r'\(.*?\)','',s.lower())) if x not in STOPP]
    return min(Z(x,'en') for x in t) if t else 2.0
OKT={'phrasal verb':0.6,'collocation':0.2,'phrase':0.3,'preposition phrase':0.2,'adverb phrase':0.2,'adjective phrase':0.1,'conjunction':0.3}
PH=open(os.path.join(ROOT,'phrases.js'),encoding='utf8').read().lower()
def norm(s):return re.sub(r'\s+',' ',re.sub(r'\(.*?\)|\bsb\b|\bsth\b|\bsomething\b|\bsomeone\b|\bone\'s\b','',s.lower())).strip()
seen=set();cand=[]
for w in W:
    k=w[0].strip()
    if ' ' not in k or w[3] not in OKT or k in CORE:continue
    n=norm(k)
    if n in seen:continue
    pv=n in PHAVE
    if not pv and w[7] not in('B1','B2'):continue
    if pv and w[7] not in('A2','B1','B2','C1'):continue
    if not pv and (k.endswith('?') or (len(n.split())>=3 and re.match(r"(i|you|we|what|how|why|who|where|when|would|could|can|do|does|is|are|it's|that's|let's)\b",n))):continue   # cümle gibi konuşma kalıpları (what time is it) Odak'a girmez
    if not pv and re.match(r"(i|you|what|how|why|would|can|could|do)\b",n) and len(n.split())<=2:continue
    seen.add(n)
    sc=(6 if pv else 0)+zm(k)+OKT[w[3]]+(0.4 if (' '+n+' ') in (' '+st+' ') else 0)+(0.3 if n in PH else 0)+(0.3 if w[7]=='B1' else 0)
    cand.append({'w':k,'tr':w[2],'lv':w[7],'t':w[3],'s':round(sc,2),'why':('PHaVE; ' if pv else '')+w[3]})
cand.sort(key=lambda x:-x['s'])
# --- C2
c2=[]
for w in W:
    k=w[0].strip()
    if ' ' in k or '-' in k or w[7]!='C2' or k in CORE or k in RMX:continue
    kl=k.lower()
    if any(kl.endswith(a) and (kl[:-len(a)]+b) in low for a,b in(('ing',''),('ing','e'),('ed',''),('ed','e'),('d',''))):continue   # telling, learned: temel fiilin biçimi
    if transparent(k.lower(),'C2') or cognate(w)[0]:continue
    c2.append({'w':k,'tr':w[2],'s':round(z(k)+(0.6 if insinav(k.lower()) else 0),2),'why':'sıklık %.1f'%z(k)})
c2.sort(key=lambda x:-x['s'])
out={'remove':rem,'phrases':cand[:620],'c2':c2[:260]}
json.dump(out,open(os.path.join(H,'swap_candidates.json'),'w',encoding='utf8'),ensure_ascii=False,indent=0)
print('B1',len(rem['B1']),'B2',len(rem['B2']),'ifade aday',len(cand),'PHaVE eşleşen',sum(1 for c in cand if c['why'].startswith('PHaVE')),'/',len(PHAVE),'C2 aday',len(c2))
