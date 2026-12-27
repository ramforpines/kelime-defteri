"""Daha doğal konuşma: tam (fp32) kokoro modeli, cümle cümle üretim, cümle sonu/virgül duraklarına göre değişken sessizlik,
hafif hız değişimi, konuşmacı değişiminde daha uzun mola, ses normalizasyonu. Kullanım: from natural import Voice"""
import os,re,random,subprocess,tempfile,numpy as np,soundfile as sf
TTS=os.environ.get('KD_TTS','/tmp/claude-0/tts')
_K=None
def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        m=os.path.join(TTS,'kokoro-v1.0.onnx')
        if not os.path.exists(m):m=os.path.join(TTS,'kokoro-v1.0.int8.onnx')
        _K=Kokoro(m,os.path.join(TTS,'voices-v1.0.bin'))
    return _K
def split(line):
    p=re.split(r'(?<=[.!?…])\s+',line.strip());return [x for x in p if x]
def pause_after(s,last,rnd,d=None):
    if last:return 0
    if d:return rnd.uniform(*d)
    if s.endswith('?'):return rnd.uniform(.38,.5)
    if s.endswith('!'):return rnd.uniform(.3,.42)
    return rnd.uniform(.28,.4)
def say(line,voice,lang,speed,rnd,sr_out=None,durak=None):
    k=kokoro();out=[];sr=24000;ss=split(line)
    for i,s in enumerate(ss):
        sp=speed*rnd.uniform(.97,1.03)
        a,sr=k.create(s,voice=voice,speed=sp,lang=lang)
        a=trim(a,sr);out.append(a)
        g=pause_after(s,i==len(ss)-1,rnd,durak)
        if g:out.append(np.zeros(int(sr*g),dtype=np.float32))
    return np.concatenate(out),sr
def trim(a,sr,th=.004,keep=.05):
    idx=np.where(np.abs(a)>th)[0]
    if not len(idx):return a
    return a[max(0,idx[0]-int(sr*keep)):idx[-1]+int(sr*keep)]
def render(parts,mp3,seed='x',gap=(.55,.8)):
    """parts: [(audio,sr)|float(sessizlik sn)] -> mp3"""
    rnd=random.Random(seed);sr=24000;seq=[]
    for p in parts:
        seq.append(np.zeros(int(sr*p),dtype=np.float32) if isinstance(p,float) else p[0])
    wav=tempfile.mktemp(suffix='.wav');sf.write(wav,np.concatenate(seq),sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',wav,'-af','highpass=f=70,loudnorm=I=-18:TP=-2:LRA=9,aresample=24000','-ac','1','-b:a','56k',mp3],check=True);os.remove(wav)
def dialog(sc,voices,speed,seed,mp3,turn_gap=(.6,.85),durak=None):
    """sc: [(konuşmacı, satır)]; voices: {konuşmacı:(ses,dil)}; '#2' satırı = 2 sn sessizlik"""
    rnd=random.Random(seed);parts=[];prev=None
    for sp,line in sc:
        if line.startswith('#'):parts.append(float(line[1:]));prev=None;continue
        v,l=voices[sp];a,sr=say(line,v,l,speed[sp] if isinstance(speed,dict) else speed,rnd,durak=durak)
        if prev is not None:parts.append(rnd.uniform(*turn_gap) if sp!=prev else rnd.uniform(.35,.5))
        parts.append((a,sr));prev=sp
    render(parts,mp3,seed)
