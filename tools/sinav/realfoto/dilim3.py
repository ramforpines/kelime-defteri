"""python3 dilim3.py <dosya eki> <satır,satır,satır ya da -> ; her satır 'a|b|c' id üçlüsü"""
import glob,sys
from PIL import Image
D='/tmp/claude-tool-results/3f4f3509-0876-51ac-a699-67242f45ff19/';O='/home/claude/kelime-defteri/img/pet/'
def oluk(ink,c,r):
    # c çevresinde en az mürekkepli en geniş aralığın ortası
    L=range(max(0,c-r),min(len(ink),c+r));m=min(ink[i] for i in L);best=(0,c);s=None
    for i in list(L)+[None]:
        if i is not None and ink[i]<=m:
            s=i if s is None else s;e=i
        elif s is not None:
            best=max(best,(e-s+1,(s+e)//2));s=None
    return best[1],m
def kes(ek,rows,n=3):
    im=Image.open(glob.glob(D+'*'+ek+'.png')[0]).convert('L');W,H=im.size;b=im.point(lambda p:1 if p<170 else 0);px=b.load()
    ri=[sum(px[x,y] for x in range(W)) for y in range(H)]
    if n==1:ys=[0,H]
    else:ys=[0]+[oluk(ri,H*k//n,28)[0] for k in range(1,n)]+[H]
    for r,row in enumerate(rows):
        if row=='-':continue
        y0,y1=ys[r],ys[r+1];ci=[sum(px[x,y] for y in range(y0,y1)) for x in range(W)]
        g=[oluk(ci,W*k//3,32) for k in(1,2)];xs=[0,g[0][0],g[1][0],W]
        if max(g[0][1],g[1][1])>0:print('UYARI sütun boşluğu yok',row)
        for c,i in enumerate(row.split('|')):
            t=im.crop((xs[c],y0,xs[c+1],y1));t=t.crop(t.point(lambda p:255 if p<200 else 0).getbbox())
            s=max(t.size)+10;q=Image.new('L',(s,s),255);q.paste(t,((s-t.size[0])//2,(s-t.size[1])//2))
            q.resize((360,360),Image.LANCZOS).point(lambda p:255 if p>228 else max(0,int((p-55)*1.3))).quantize(16).save(O+i+'.png')
if __name__=='__main__':
    kes(sys.argv[1],sys.argv[2:],len(sys.argv)-2)
