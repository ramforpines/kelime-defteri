#!/usr/bin/env python3
"""Yeni format sınavların (src/x_*.py) eksik görsellerini plan.json'a ekler. Yeni sınav yazılınca bir kez çalıştır: python3 plan_x.py
Tarifler gorsel_x.py'de. Konuşma resmi: tek fotoğraf; dinleme çizimleri: iki soruluk 6'lı sayfa (kind=sheet). Zaten planda ya da üretilmiş olan atlanır."""
import json,os,sys,glob,importlib.util
H=os.path.dirname(os.path.abspath(__file__));SRC=os.path.join(H,'..','src');IMG=os.path.join(H,'..','..','..','img','pet')
GUNLUK=10
sys.path[:0]=[H,SRC]
from gorsel_x import G
PJ=os.path.join(H,'plan.json');pl=json.load(open(PJ))
var={x['id'] for x in pl}|{i['id'] for x in pl for i in x.get('items',[])}
foto=[];ciz=[];eksik=[]
for f in sorted(glob.glob(os.path.join(SRC,'x_*.py'))):
    s=importlib.util.spec_from_file_location('x',f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);X=m.X
    for L,ids in ((foto,[p[0] for p in (X.get('S') or {'pics':[]})['pics']]),(ciz if X.get('duzen')==2 else [],[q['im'][o] for q in X['L1'] for o in [q['right']]+q['wrong']])):   # eski düzendeki sınavların çizimi, sınav yeni düzene (duzen:2) çevrilince üretilir
        for i in ids:
            if i not in G:eksik.append(i);continue
            if G[i] is None or i in var or any(os.path.exists(os.path.join(IMG,i+e)) for e in('.jpg','.png')):continue
            L.append(i)
if eksik:sys.exit('HATA gorsel_x.py içinde tarif yok: '+', '.join(eksik))
yeni=[dict(id=i,dir='pet',w=640,oto=True,prompt='Create an image: '+G[i]+', realistic photograph, natural light, landscape 3:2, no text, no logos, no watermark') for i in foto]
n=sum(x.get('kind')=='sheet' for x in pl)
for k in range(0,len(ciz),6):   # iki soru tek sayfada, her satır bir soru
    b=ciz[k:k+6];n+=1
    yeni.append(dict(id='sayfa-%02d'%n,kind='sheet',oto=True,items=[dict(id=i,opt=G[i]) for i in b],prompt='Create an image: a landscape 3:2 white sheet with exactly %d separate small simple drawings in a grid, 3 columns, wide empty white space between them. Style: very simple black outline drawings like small icons in an English exam paper, few thick clean lines, no shading, no grey, no pencil texture, no background scenery, only 3 to 7 simple objects in each drawing, big simple shapes that stay clear at thumbnail size. No text, no letters, no numbers, no logos, no borders. Left to right, top to bottom: '%len(b)+'; '.join('%d) %s'%(j+1,G[i]) for j,i in enumerate(b))))
d=max([x['day'] for x in pl if x.get('done')] or [0])+1
bek=sum(not x.get('done') for x in pl)
for j,x in enumerate(yeni):x['day']=d+(bek+j)//GUNLUK;x['done']=False
if yeni:json.dump(pl+yeni,open(PJ,'w'),ensure_ascii=False,indent=1)
print('eklenen: %d fotoğraf, %d sayfa (%d çizim); bekleyen toplam %d'%(len(foto),len(yeni)-len(foto),len(ciz),bek+len(yeni)))
