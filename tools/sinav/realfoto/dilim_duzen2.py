import glob,sys
from PIL import Image
D='/tmp/claude-tool-results/3f4f3509-0876-51ac-a699-67242f45ff19/'
O='/home/claude/kelime-defteri/img/pet/'
S={'df2a03b3':['a22-n1b-windy','a22-n1b-snowy','a22-n1b-foggy','a22-n1c-dog','a22-n1c-waves','a22-n1c-umbrella'],
'312fc965':['a22-n1d-inside','a22-n1d-park','a22-n1d-film','a22-n1e-leaves','a22-n1e-grass','a22-n1e-water'],
'7be54fc0':['a22-n1g-falling','a22-n1g-blossom','a22-n1g-bare','a22-n1h-train','a22-n1h-car','a22-n1h-coach'],
'ef6b1b0c':['a23-n1b-coins','a23-n1b-letters','a23-n1b-doll','a23-n1d-tub','a23-n1d-machine','a23-n1d-river'],
'0c6400bc':['a23-n1e-chickens','a23-n1e-football','a23-n1e-fishing','a23-n1f-seat','a23-n1f-wheel','a23-n1f-basket'],
'49242150':['a23-n1g-baker','a23-n1g-teacher','a23-n1g-nurse','a23-n1h-hat','a23-n1h-dress','a23-n1h-boots']}
if __name__=='__main__':
  for h,ns in S.items():
    im=Image.open(glob.glob(D+'*'+h+'.png')[0]).convert('L');W,H=im.size;print(h,W,H)
    r=[(int(H*.03),int(H*.51)),(int(H*.51),int(H*.985))]
    for i,n in enumerate(ns):
      c=i%3;a,b=r[i//3];w=W/3
      t=im.crop((int(c*w)+5,a,int((c+1)*w)-5,b))
      t=t.crop(t.point(lambda p:255 if p<200 else 0).getbbox())
      s=max(t.size)+14;q=Image.new('L',(s,s),255);q.paste(t,((s-t.size[0])//2,(s-t.size[1])//2))
      q=q.resize((360,360),Image.LANCZOS).point(lambda p:255 if p>232 else (p if W>900 else max(0,int((p-70)*1.35))))
      q.quantize(16).save(O+'x'+n+'.png')
