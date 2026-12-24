#!/usr/bin/env python3
"""Kullanım: python3 apply.py <id> <indirilen_dosya>
jpg'yi img/<dir>/<id>.jpg olarak kaydeder (plan.json'daki genişlikte), kaynaklarda adı <id>.jpg yapar, plan.json'da done=true işaretler.
Çizim sayfası (id: sayfa-NN) verilirse 9 hücreye bölüp img/pet/<id>.png yazar. "oto" kayıtlarda kaynak dosya değişmez, fx.py uzantıyı kendisi bulur.
Sonra: python3 tools/sinav/build.py --no-audio"""
import sys,json,os,re,glob
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..','..','..')
i,src=sys.argv[1],sys.argv[2]
pl=json.load(open(os.path.join(H,'plan.json')));e=next(x for x in pl if x['id']==i)
if e.get('oto'):
    if e.get('kind')=='sheet':
        from slice import kes
        rep,bos=kes(e['items'],src)
        if bos:sys.exit('BOŞ hücre, sayfayı yeniden üret: '+', '.join(bos))
        print('\n'.join(rep))
    else:
        im=Image.open(src).convert('RGB');im.thumbnail((e['w'],e['w']*2//3+1));im.save(os.path.join(R,'img',e['dir'],i+'.jpg'),quality=78,optimize=True,progressive=True)
    for x in [y['id'] for y in e.get('items',[e])]:
        sv=os.path.join(R,'img','pet',x+'.svg')
        if os.path.exists(sv):os.remove(sv)   # eski vektör artık kullanılmıyor
    e['done']=True;json.dump(pl,open(os.path.join(H,'plan.json'),'w'),ensure_ascii=False,indent=1);print(i,'tamam');sys.exit()
im=Image.open(src).convert('RGB');im.thumbnail((e['w'],e['w']*2//3+1));out=os.path.join(R,'img',e['dir'],i+'.jpg')
im.save(out,quality=78,optimize=True,progressive=True)
n=0
for p in glob.glob(os.path.join(R,'tools/sinav/src/*.py'))+glob.glob(os.path.join(R,'tools/pet/src/*.py')):
    t=open(p).read();t2=t.replace("'"+i+"'","'"+i+".jpg'").replace("'pet/"+i+"'","'pet/"+i+".jpg'")
    if t2!=t:open(p,'w').write(t2);n+=1
e['done']=True;json.dump(pl,open(os.path.join(H,'plan.json'),'w'),ensure_ascii=False,indent=1)
print(i,'tamam',os.path.getsize(out)//1024,'KB, kaynak dosya:',n)
