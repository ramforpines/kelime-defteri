#!/usr/bin/env python3
"""Okuma Part 1 tabelaları ve kuşbakışı planlar: siyah beyaz, elle çizilmiş görünümlü SVG (yazılar yola çevrilir, birebir doğrudur).
Kullanım: python3 gen_tabela.py b2_2   (src/x_<ad>.py içindeki R1 xi/xk/x alanlarından img/pet/<xi>.svg üretir)
xk: door (asılı levha) stand (ayaklı pano) board post (direkte levha) paper (panoda kağıt) pool lift fridge train library
xc: isteğe bağlı küçük simge, metin olarak yazılmış L(...) ifadesi (80x44 kutu)
Yazı tipi: Patrick Hand (OFL). KD_FONT ile yolu verilir; npm i @fontsource/patrick-hand"""
import os,sys,importlib,random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(H,'..','..','img','pet')
FP=os.environ.get('KD_FONT','/tmp/w/node_modules/@fontsource/patrick-hand/files/patrick-hand-latin-400-normal.woff2')
_f=None
def font():
    global _f
    if _f is None:_f=TTFont(FP);_f.gs=_f.getGlyphSet();_f.cm=_f.getBestCmap();_f.u=_f['head'].unitsPerEm
    return _f
def width(t,sz):f=font();return sum(f.gs[f.cm[ord(c)]].width for c in t)*sz/f.u
def text(t,x,y,sz,anchor='m',fill='#111',b=0):
    f=font();w=width(t,sz);x0=x-(w/2 if anchor=='m' else 0);k=sz/f.u;d=[]
    for c in t:
        g=f.gs[f.cm[ord(c)]];p=SVGPathPen(f.gs,ntos=lambda v:('%.1f'%v).rstrip('0').rstrip('.'));g.draw(TransformPen(p,(k,0,0,-k,x0,y)));d.append(p.getCommands());x0+=g.width*k
    return f'<path d="{"".join(d)}" fill="{fill}"'+(f' stroke="{fill}" stroke-width="{b}"' if b else '')+'/>'
def wrap(t,sz,W):
    out=[];cur=''
    for w in t.split(' '):
        n=(cur+' '+w).strip()
        if width(n,sz)>W and cur:out.append(cur);cur=w
        else:cur=n
    return out+[cur]
def L(d,w=2.4,f='none',e=''):return f'<path d="{d}" fill="{f}" stroke="#111" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def box(x,y,w,h,sw=2.6,f='#fff',r=6,seed=1):
    q=random.Random(seed*977+int(x+y+w+h));j=lambda:q.uniform(-1.6,1.6)
    a=[(x+j(),y+j()),(x+w+j(),y+j()),(x+w+j(),y+h+j()),(x+j(),y+h+j())]
    m=lambda p,n:((p[0]+n[0])/2+j(),(p[1]+n[1])/2+j())
    d='M%.1f %.1f'%a[0]
    for i in range(4):
        n=a[(i+1)%4];c=m(a[i],n);d+=' Q%.1f %.1f %.1f %.1f'%(c+n)
    return L(d+'z',sw,f)
def body(txt,cx,y,W,sz=21,head=28):
    ls=txt.split('\n');s='';h=head
    while width(ls[0],h)>W:h-=1
    s+=text(ls[0],cx,y+h*.8,h,b=.7);y+=h+8
    s+=L(f'M{cx-W/2:.0f} {y:.0f} q{W/4:.0f} -3 {W/2:.0f} 0 t{W/2:.0f} 0',1.6);y+=6
    for l in ls[1:]:
        for i,r in enumerate(wrap(l.replace('  ','   '),sz,W)):y+=sz+(5 if i==0 else 1);s+=text(r,cx,y-3,sz)
    return s,y+10
CUP=lambda x,y:L(f'M{x} {y} h34 v16 q0 14 -17 14 q-17 0 -17 -14z M{x+34} {y+4} q12 0 11 9 q-1 8 -12 7 M{x-5} {y+34} h44 M{x+9} {y-6} q-5 -7 0 -12 M{x+20} {y-6} q-5 -7 0 -12')
def sign(xk,txt,ic=None):
    """ic: 0..80 x 0..44 kutusuna çizilmiş küçük simge (L('...') çıktısı); door/board/stand/post/paper çerçevelerinin altına ortalanır"""
    W=430;cx=W/2;b,yb=body(txt,cx,74,320)
    G=lambda y:f'<g transform="translate({cx-40:.0f} {y:.0f})">{ic}</g>' if ic else ''
    if xk=='door':
        s=L(f'M{cx} 16 L70 58 M{cx} 16 L{W-70} 58')+L(f'M{cx-5} 14 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0',2.4,'#111')+box(34,58,W-68,yb+58-58)+b+(G(yb+12) or CUP(cx-20,yb+18));Hh=yb+76
    elif xk=='pool':
        s=box(34,58,W-68,yb-52)+b;y=yb+26
        for k in(0,16,32):s+=L(f'M20 {y+k} '+' '.join('q12 -10 24 0 t24 0' for _ in range(8)),2)
        s+=L(f'M{cx-46} {y+4} q24 -22 52 -8 l24 10',5)+L(f'M{cx+44} {y-10} a10 10 0 1 0 20 0 a10 10 0 1 0 -20 0',2.4,'#fff');Hh=y+52
    elif xk=='stand':
        s=box(34,58,W-68,yb-52)+b+L(f'M80 {yb+8} L56 {yb+74} M{W-80} {yb+8} L{W-56} {yb+74} M110 {yb+8} L120 {yb+56} M{W-110} {yb+8} L{W-120} {yb+56}',4);Hh=yb+84
    elif xk=='lift':
        s=L(f'M12 30 V{yb+44} M{W-12} 30 V{yb+44} M12 30 H{W-12} M{cx} 30 V58 M{cx} {yb+8} V{yb+44} M6 {yb+44} H{W-6}',3)+box(40,58,W-80,yb-50)+b+''.join(L(f'M{x} {y} l8 8 m0 -8 l-8 8',2) for x,y in((46,64),(W-54,64)))
        s+=L(f'M{W-34} {yb-66} h16 v34 h-16z M{W-26} {yb-58} l4 6 h-8z M{W-26} {yb-40} l4 -6 h-8z',1.6,'#fff');Hh=yb+56
    elif xk=='fridge':
        s=box(18,14,W-36,yb+70,3,'#fff')+L(f'M18 {yb+18} H{W-18} M{W-38} {yb-40} v40 M{W-38} {yb+32} v30',3)+box(40,58,W-90,yb-52,2)+b.replace('fill="#111"','fill="#111"')+''.join(L(f'M{x} 62 a7 7 0 1 0 14 0 a7 7 0 1 0 -14 0',2,'#111') for x in(cx-20,))
        s+=L(f'M60 {yb+66} q-4 -26 14 -24 q18 -4 14 22 q-4 12 -14 8 q-10 4 -14 -6z M74 {yb+42} q0 -8 8 -10 M120 {yb+70} v-24 q0 -6 6 -8 v-8 h10 v8 q6 2 6 8 v24z M170 {yb+70} q-2 -20 28 -20 q28 0 26 20z',2.2);Hh=yb+94
    elif xk=='train':
        s=L(f'M10 {yb+66} V44 Q10 14 40 14 H{W-40} Q{W-10} 14 {W-10} 44 V{yb+66}z',3,'#fff')+box(36,54,W-72,yb-46,2.4)+b
        s+=L(f'M10 {yb+26} H{W-10}',2)+''.join(L(f'M{x} {yb+66} a16 16 0 1 0 32 0 a16 16 0 1 0 -32 0',2.6,'#fff') for x in(50,96,W-128,W-82))+L(f'M4 {yb+84} H{W-4}',3);Hh=yb+94
    elif xk=='library':
        s=box(34,58,W-68,yb-52)+b;y=yb+70;x=60;q=random.Random(4)
        while x<W-80:w=q.randint(12,22);h=q.randint(34,52);s+=L(f'M{x} {y} v-{h} h{w} v{h}z M{x} {y-h+8} h{w}',2,'#fff');x+=w+1
        s+=L(f'M36 {y} H{W-36}',3);Hh=y+14
    elif xk=='post':   # direkte yön/uyarı levhası
        h=yb-52+(54 if ic else 0);s=L(f'M{cx-7} {58+h} V{58+h+64} M{cx+7} {58+h} V{58+h+64} M{cx-60} {58+h+64} q30 -8 60 0 t60 0',3)+box(34,58,W-68,h)+b+G(yb+6);Hh=58+h+72
    elif xk=='paper':   # panoya iğnelenmiş kağıt
        h=yb-46+(54 if ic else 0);s=box(14,48,W-28,h+22,4)+box(34,60,W-68,h-4,2)+b+G(yb+6)+''.join(L(f'M{x-5} 66 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0',2,'#111') for x in(48,W-48));Hh=58+h+20
    else:h=yb-52+(54 if ic else 0);s=box(34,58,W-68,h)+b+G(yb+6);Hh=58+h+14
    y0=0 if xk in('door','fridge','train','lift') else 44
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {W} {Hh-y0:.0f}"><rect y="{y0}" width="{W}" height="{Hh-y0:.0f}" fill="#fff"/>{s}</svg>\n'
# --- kuşbakışı planlar
TREE=lambda x,y,r=9:L(f'M{x-r} {y} q-3 -{r} {r*.7:.1f} -{r} q{r*.6:.1f} -5 {r} 1 q{r*.7:.1f} 3 {r*.4:.1f} {r} q-1 {r} -{r} {r*.7:.1f} q-{r} 3 -{r*1.1:.1f} -{r*.7:.1f}z',1.6,'#fff')
def bld(x,y,w,h,t,hot=False,seed=3):
    ls=t.split('\n');s=box(x,y,w,h,2.6 if not hot else 3,'#fff' if not hot else '#111',seed=seed)
    if not hot:s+=''.join(L(f'M{x+i} {y+3} l-0 6',1) for i in range(12,int(w)-4,12))
    n=len(ls);sz=15
    while max(width(l,sz) for l in ls)>w-8:sz-=.5
    return s+''.join(text(l,x+w/2,y+h/2+sz*.35+(i-(n-1)/2)*(sz+1),sz,fill='#fff' if hot else '#111',b=.3) for i,l in enumerate(ls))
def townmap(spot,name):
    """sade kasaba (üçü yan yana küçük gösterilir: az bina, büyük yazı); yalnızca hedefin yeri değişir. spot: next | opp | back"""
    def b(x,y,w,h,ls,hot=False,sz=27):
        while max(width(l,sz) for l in ls)>w-8:sz-=.5
        return box(x,y,w,h,3,'#111' if hot else '#fff',seed=3)+''.join(text(l,x+w/2,y+h/2+sz*.33+(i-(len(ls)-1)/2)*(sz-1),sz,fill='#fff' if hot else '#111',b=.7) for i,l in enumerate(ls))
    s='<rect width="300" height="300" fill="#fff"/>'+L('M0 92 H128 M160 92 H300 M0 124 H128 M160 124 H300 M128 0 V92 M160 0 V92 M128 124 V300 M160 124 V300',2.6)+L('M6 108 H296',1.8,'none','stroke-dasharray="14 12"')
    s+=b(172,22,120,58,['STATION'])+b(6,22,60 if spot=='next' else 88,58,['LIBRARY'])+b(172 if spot!='opp' else 230,136,120 if spot!='opp' else 66,58,['SUPER-','MARKET'])
    s+=text('PARK',232,284,25,b=.6)+TREE(184,280,11)+TREE(284,276,11)
    s+=b(*{'next':(70,22,54,58),'opp':(168,136,58,58),'back':(196,202,76,46)}[spot],[name],True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
CH=lambda x,y,a=0:f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.0f})">'+L('M-9 -8 h18 v16 h-18z',2,'#fff')+L('M-10 11 h20',4)+'</g>'
def room(kind):
    import math
    c=lambda x,y,a=0:f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.0f}) scale(1.5)">'+L('M-9 -8 h18 v16 h-18z',2,'#fff')+L('M-10 11 h20',4)+'</g>'
    s='<rect width="300" height="300" fill="#fff"/>'+box(8,8,284,284,4)+L('M95 20 H205',8)
    if kind=='rows':s+=''.join(c(x,y) for y in(100,165,230) for x in(60,120,180,240))
    elif kind=='tables':
        for cx,cy in((86,100),(214,212)):s+=L(f'M{cx-24} {cy-24} h48 v48 h-48z',3,'#fff')+c(cx,cy+46)+c(cx,cy-46,180)+c(cx-46,cy,90)+c(cx+46,cy,-90)
    else:s+=''.join(c(150+88*math.cos(a),162+88*math.sin(a),math.degrees(a)-90) for a in [i*math.pi/5 for i in range(10)])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
def w(n,t):open(os.path.join(OUT,n+'.svg'),'w').write(t);print(n,len(t)//1024,'KB')
if __name__=='__main__':
    n=sys.argv[1];sys.path.insert(0,os.path.join(H,'src'));X=importlib.import_module('x_'+n).X
    for q in X['R1']:
        if q.get('xi'):w(q['xi'],sign(q.get('xk','board'),q['x'],q.get('xc') and eval(q['xc'],globals())))
    ek=os.path.join(H,'gen_plan_%s.py'%n)   # sınavın kendi kuşbakışı planları
    if os.path.exists(ek):exec(compile(open(ek).read(),ek,'exec'),globals())
    if n=='b2_2':
        for k in('next','opp','back'):w('xb22-n1a-'+k,townmap(k,'CAFÉ'))
        for k in('rows','tables','circle'):w('xb22-n1b-'+k,room(k))
