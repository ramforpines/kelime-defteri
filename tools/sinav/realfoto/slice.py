#!/usr/bin/env python3
"""Kullanım: python3 slice.py <sheet_no> <indirilen_dosya>
plan3.json sayfasındaki çizim ızgarasını (3 sütun) hücrelere böler, her çizimi sıkı kırpıp (kenarda %5 pay) img/pet/<id>.png (360x360, gri) olarak kaydeder,
kaynaklarda adı <id>.png yapar. Sonra: build araçları."""
import sys,json,os,glob,math
from PIL import Image,ImageOps
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..','..','..')
def kes(items,src):
    """ızgarayı hücrelere bölüp img/pet/<id>.png yazar; (rapor, boş kalanlar) döner"""
    im=Image.open(src).convert('L');W,Hh=im.size;n=len(items);cols=3;rows=math.ceil(n/cols)
    cw,ch=W/cols,Hh/rows;rep=[];bos=[]
    for i,it in enumerate(items):
        r,c=divmod(i,cols);cell=im.crop((int(c*cw),int(r*ch),int((c+1)*cw),int((r+1)*ch)))
        bb=ImageOps.invert(cell).point(lambda p:255 if p>60 else 0).getbbox()
        if not bb:bos.append(it['id']);continue
        w,h=bb[2]-bb[0],bb[3]-bb[1];s=max(w,h);S=s+2*int(s*0.05)
        out=Image.new('L',(S,S),255);out.paste(cell.crop(bb),((S-w)//2,(S-h)//2))
        Z=480 if n==3 else 360;out=out.resize((Z,Z),Image.LANCZOS).point(lambda p:255 if p>243 else p)
        out.save(os.path.join(R,'img','pet',it['id']+'.png'),optimize=True)
        rep.append('%s %dx%d'%(it['id'],w,h))
    return rep,bos
if __name__=='__main__':
    k,src=int(sys.argv[1]),sys.argv[2]
    pl=json.load(open(os.path.join(H,'plan3.json')));sh=next(x for x in pl if x['sheet']==k)
    rep,bos=kes(sh['items'],src)
    if bos:sys.exit('BOŞ hücre: '+', '.join(bos))
    for it in sh['items']:
        for p in glob.glob(os.path.join(R,'tools/sinav/src/*.py'))+glob.glob(os.path.join(R,'tools/pet/src/*.py')):
            t=open(p,encoding='utf8').read();t2=t.replace("'"+it['id']+"'","'"+it['id']+".png'").replace("'pet/"+it['id']+"'","'pet/"+it['id']+".png'")
            if t2!=t:open(p,'w',encoding='utf8').write(t2)
    sh['done']=True;json.dump(pl,open(os.path.join(H,'plan3.json'),'w'),ensure_ascii=False,indent=1)
    print('\n'.join(rep))
