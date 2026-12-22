#!/usr/bin/env python3
"""İngilizce Final: src/u1..u9.py ve src/pet*.py -> ../../final.js + audio/fin/*.mp3 (kokoro). Kullanım: python3 build.py [--no-audio]"""
import os,sys,json,hashlib,re,random,subprocess,tempfile,importlib,wave
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(HERE,'..','..'))
sys.path[:0]=[HERE,os.path.join(HERE,'src')]
TTS=os.environ.get('KD_TTS','/tmp/claude-0/tts')
errs=[];audio={}
def E(m):errs.append(m)
def rng(key):return random.Random(int(hashlib.sha1(key.encode()).hexdigest(),16))
def shuffle(o,key):
    i=list(range(len(o)));rng(key).shuffle(i);return i
def mix(p):   # PET: şık sırasını karıştır (kaynakta doğru şık ilk yazılır)
    if p['ty']=='mc':
        for q in p['q']:
            i=shuffle(q['o'],q['id']);q['o'],q['a']=[q['o'][j] for j in i],i.index(q['a'])
    elif p['ty']=='cloze':
        for n,x in enumerate(p['o']):
            i=shuffle(x[0],p['id']+str(n));x[0],x[1]=[x[0][j] for j in i],i.index(x[1])
    elif p['ty'] in('match','gap'):
        i=shuffle(p['opts'],p['id']);lab='ABCDEFGHIJKL';new={}
        old=p['opts'];p['opts']=[[lab[n]]+old[j][1:] for n,j in enumerate(i)]
        for n,j in enumerate(i):new[old[j][0]]=lab[n]
        if p['ty']=='gap':p['a']=[new[a] for a in p['a']]
        else:
            for q in p['q']:q['a']=new[q['a']]
def add_audio(name,sc):
    if not sc:E(name+': ses metni yok')
    audio[name]=sc
def check(p):
    P=p['id'];txt=p.get('p');txt='\n'.join(txt) if isinstance(txt,list) else (txt or '')
    def gaps(n):
        for i in range(1,n+1):
            if '(%d) ______'%i not in txt:E(P+': boşluk %d yok'%i)
        if '(%d) ______'%(n+1) in txt:E(P+': fazla boşluk')
    if p.get('sc') and not p.get('au'):add_audio('fin-'+P,p['sc'])
    if p['ty']=='mc':
        for q in p['q']:
            if not 0<=q['a']<len(q['o']) or len(set(q['o']))!=len(q['o']) or not q.get('e'):E(q['id']+': soru hatalı')
            if q.get('sc'):add_audio('fin-'+q['id'],q['sc'])
    elif p['ty']=='match':
        L=[o[0] for o in p['opts']]
        for q in p['q']:
            if q['a'] not in L or not q['e']:E(P+': eşleştirme')
    elif p['ty']=='gap':
        gaps(len(p['a']))
        if len(p['e'])!=len(p['a']) or len(set(p['a']))!=len(p['a']):E(P+': cümle yerleştirme')
    elif p['ty']=='cloze':gaps(len(p['o']))
    elif p['ty']=='open':
        gaps(len(p['a']))
        if len(p['e'])!=len(p['a']) or (p.get('st') and len(p['st'])!=len(p['a'])):E(P+': boşluk sayısı')
EN=json.load(open(os.path.join(ROOT,'tools','final','en.json'),encoding='utf8'))   # menü tamamen İngilizce: tr→en ve tanımlar
DEF={r[0].lower():r[1] for r in json.loads(subprocess.check_output(['node','-e','global.window={};require("./words.js");console.log(JSON.stringify(window.WORDS.map(w=>[w[0],w[1]])))'],cwd=ROOT))}
def meaning(w):
    d=EN['defs'].get(w) or DEF.get(w.lower())
    if not d:E(w+': İngilizce tanım yok')
    return d
def english(o):   # tüm metinlerde Türkçe karşılıkları İngilizceye çevirir (ses metinleri zaten İngilizce)
    if isinstance(o,str):return re.sub(r'^Okuma:','Reading:',re.sub(r'^Dinleme:','Listening:',EN['map'].get(o,o)))
    if isinstance(o,(list,tuple)):return [english(x) for x in o]
    if isinstance(o,dict):return {k:(v if k in('sc','vocab','id','im') else english(v)) for k,v in o.items()}
    return o
def vocab_quiz(u):
    q=[];V=u['vocab']
    for n,(w,tr,ex) in enumerate(V):
        r=rng(u['id']+w);o=r.sample([x[0] for x in V if x[0]!=w],3)+[w];r.shuffle(o)
        q.append(dict(id='%s-vq-%d'%(u['id'],n+1),q='Which word means "%s"?'%meaning(w),o=o,a=o.index(w),tg=['vocab'],e='%s = %s. Example: %s'%(w,meaning(w),ex)))
    rng(u['id']).shuffle(q)
    return dict(id=u['id']+'-vq',t='Vocabulary quiz',nm='Vocabulary quiz',k='R',ty='mc',ins='Choose the word that matches the definition.',q=q)
REAL=os.path.join(HERE,'real')   # hocanın ses kayıtları (audio/fin'de hazır) + yazıya dökülmüş metni; TTS üretilmez
def real(name):return os.path.exists(os.path.join(REAL,name+'.txt'))
def use_real(p):
    name='fin-'+(p.get('au') or p['id'])
    if p.get('sc') and real(name):p['sc']=[('M',l) for l in open(os.path.join(REAL,name+'.txt'),encoding='utf8').read().split('\n') if l.strip()]
units=[]
for i in range(1,len([f for f in os.listdir(os.path.join(HERE,'src')) if re.fullmatch(r'u\d+\.py',f)])+1):
    u=importlib.import_module('u%d'%i).UNIT;u['parts']=[vocab_quiz(u)]+u['parts'];units.append(u)
    for p in u['parts']:use_real(p);check(p)
import petx
def pic(name,s):   # resimli şık: emoji/rakam sahnesi
    size=76 if len(s.replace('\u200d',''))<=3 else 62
    open(os.path.join(ROOT,'img','pet',name+'.svg'),'w',encoding='utf8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 170"><rect x="2" y="2" width="236" height="166" rx="14" fill="#f7f5ef" stroke="#c9c4b5" stroke-width="3"/><text x="120" y="88" text-anchor="middle" dominant-baseline="middle" font-family="sans-serif" font-weight="700" fill="#222" font-size="%d">%s</text></svg>'%(size,s))
exams=[]
for X in petx.build():
    for p in X['parts']:
        for q in p.get('q',[]):
            pc=q.pop('_pics',None)
            if pc:
                q['im']={}
                for i,(o,s) in enumerate(zip(q['o'],pc)):
                    f='fin-%s-%d'%(q['id'],i);pic(f,s);q['im'][o]=f
        mix(p);check(p)
    exams.append(X)
    n={k:0 for k in 'RL'}
    for p in X['parts']:n[p['k']]+=len(p.get('q') or p.get('a') or p.get('o'))
    if (n['R'],n['L'])!=(35,35):E('%s soru sayısı %s'%(X['id'],n))
ids=[p['id'] for x in units+exams for p in x['parts']]
if len(ids)!=len(set(ids)):E('kimlik tekrarı')
for x in units+exams:
    for p in x['parts']:
        if p.get('au') and 'fin-'+p['au'] not in audio:E(p['id']+': ortak ses yok')
if errs:print('\n'.join(errs));sys.exit(1)
M=['bm_george','bm_lewis','bm_daniel','bm_fable','am_michael','am_adam','am_eric','am_liam']
F=['bf_emma','bf_isabella','bf_lily','bf_alice','af_heart','af_sarah','af_bella','af_nova']
AD=os.path.join(ROOT,'audio','fin');os.makedirs(AD,exist_ok=True)
if '--no-audio' not in sys.argv:
    k=None
    for name,sc in audio.items():
        if real(name):continue
        r=rng(name);vm=r.sample(M,len(M));vf=r.sample(F,len(F));V={}
        for sp,_ in sc:
            if sp not in V:V[sp]=(vm if sp.startswith('M') else vf).pop()
        sig=hashlib.sha1(json.dumps([sc,V],ensure_ascii=False).encode()).hexdigest()[:16]
        mp3=os.path.join(AD,name+'.mp3');sg=mp3+'.sig'
        if os.path.exists(mp3) and os.path.exists(sg) and open(sg).read()==sig:continue
        if k is None:
            from kokoro_onnx import Kokoro
            import numpy as np
            k=Kokoro(os.path.join(TTS,'kokoro-v1.0.int8.onnx'),os.path.join(TTS,'voices-v1.0.bin'))
        out=[];sr=24000
        for sp,line in sc:
            v=V[sp];s,sr=k.create(line,voice=v,speed=0.88,lang='en-gb' if v[0]=='b' else 'en-us');out+=[s,np.zeros(int(sr*0.45),dtype=s.dtype)]
        wav=tempfile.mktemp(suffix='.wav')
        with wave.open(wav,'wb') as w:
            w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(np.concatenate(out),-1,1)*32767).astype('<i2').tobytes())
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',wav,'-ac','1','-ar','22050','-b:a','40k',mp3],check=True);os.remove(wav)
        open(sg,'w').write(sig);print('ses:',name,flush=True)
    keep={n+'.mp3' for n in audio}|{n+'.mp3.sig' for n in audio}
    for f in os.listdir(AD):
        if f not in keep:os.remove(os.path.join(AD,f))
    miss=[n for n in audio if not os.path.exists(os.path.join(AD,n+'.mp3'))]
    if miss:sys.exit('eksik ses: %s'%miss)
for u in units:u['vocab']=[[w,meaning(w),ex] for w,tr,ex in u['vocab']]
from speaking import SPEAKING
units,exams=english(units),english(exams)
left=sorted(set(x for x in re.findall(r'"((?:[^"\\]|\\.)*)"',json.dumps([units,exams,SPEAKING],ensure_ascii=False)) if re.search('[çğışöüÇĞİŞÖÜ]',x)))
if left:sys.exit('Türkçe kalan metin: %r'%left)
out='/* İngilizce Final. tools/final/build.py ile üretilir; elle düzenleme. */\nwindow.FINAL='+json.dumps({'units':units,'exams':exams,'speaking':SPEAKING},ensure_ascii=False,separators=(',',':'))+';\n'
open(os.path.join(ROOT,'final.js'),'w',encoding='utf8').write(out)
print('tamam: %d ünite, %d parça, %d deneme, %d ses, %d KB'%(len(units),sum(len(u['parts']) for u in units),len(exams),len(audio),len(out)//1024))
