#!/usr/bin/env python3
"""A2 Sınav 2 (Mevsimler ve hava) çizimleri. Çıktı: ../../img/pet/xa22-*.svg"""
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','img','pet')
SK={'a':'#f0c9a0','b':'#e0ac7e','c':'#c98b5e','d':'#8d5a3b'}
def head(hair,hc,skin,smile=True):
    h={'short':f'<path d="M-17 18 q17 -26 34 0 q-4 -14 -17 -14 q-13 0 -17 14z" fill="{hc}"/>',
       'long':f'<path d="M-19 26 q-2 -30 19 -30 q21 0 19 30 q-6 -18 -19 -18 q-13 0 -19 18z" fill="{hc}"/><path d="M-19 24 q-4 22 2 32 M19 24 q4 22 -2 32" stroke="{hc}" stroke-width="7" fill="none"/>',
       'bun':f'<circle cx="0" cy="-2" r="8" fill="{hc}"/><path d="M-17 20 q17 -28 34 0 q-4 -14 -17 -14 q-13 0 -17 14z" fill="{hc}"/>',
       'bald':f'<path d="M-17 22 q-2 -6 0 -10 M17 22 q2 -6 0 -10" stroke="{hc}" stroke-width="5" fill="none"/>',
       'curly':''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{hc}"/>' for x,y in [(-13,10),(-5,4),(5,4),(13,10),(-16,18),(16,18)]),
       'helmet':f'<path d="M-20 18 q0 -24 20 -24 q20 0 20 24z" fill="{hc}"/><rect x="-23" y="15" width="46" height="5" rx="2" fill="{hc}"/>',
       'hood':f'<path d="M-21 34 q-4 -38 21 -38 q25 0 21 38 q-4 -26 -21 -26 q-17 0 -21 26z" fill="{hc}"/>',
       'cap':f'<path d="M-17 16 q17 -24 34 0z" fill="{hc}"/><rect x="0" y="12" width="24" height="5" rx="2" fill="{hc}"/>'}[hair]
    face=f'<circle cx="0" cy="22" r="17" fill="{skin}"/>'
    eyes='<circle cx="-6" cy="21" r="2" fill="#222"/><circle cx="6" cy="21" r="2" fill="#222"/>'
    mouth='<path d="M-6 29 q6 5 12 0" stroke="#7a3e2b" stroke-width="2" fill="none"/>' if smile else '<path d="M-5 30 h10" stroke="#7a3e2b" stroke-width="2"/>'
    return face+h+eyes+mouth
def person(x,y,s=1,skin='b',hair='short',hc='#3a2a1d',top='#4a7bd1',legs=None,arms='down',apron=False,smile=True,extra=''):
    sk=SK.get(skin,skin)
    body=f'<path d="M-24 92 q0 -46 24 -46 q24 0 24 46z" fill="{top}"/>'
    if apron:body+='<path d="M-12 52 h24 v42 h-24z" fill="#fff"/>'
    A={'down':'M-21 60 l-8 30|M21 60 l8 30','forward':'M-21 60 l-6 30|M21 60 l6 30','up':'M-21 58 l-14 -26|M21 58 l14 -26',
       'right':'M-21 60 l-6 30|M21 58 l26 14','left':'M-21 58 l-26 14|M21 60 l6 30','hold':'M-21 60 l10 24|M21 60 l-10 24'}[arms].split('|')
    arm=''.join(f'<path d="{a}" stroke="{sk}" stroke-width="8" stroke-linecap="round"/>' for a in A)
    lg=f'<rect x="-18" y="90" width="14" height="44" rx="5" fill="{legs}"/><rect x="4" y="90" width="14" height="44" rx="5" fill="{legs}"/><rect x="-21" y="128" width="18" height="8" rx="3" fill="#333"/><rect x="3" y="128" width="18" height="8" rx="3" fill="#333"/>' if legs else ''
    return f'<g transform="translate({x},{y}) scale({s})">{lg}{body}{arm}{head(hair,hc,sk,smile)}{extra}</g>'
def svg(n,s,bg='#cfe9f6'):
    open(os.path.join(OUT,'xa22-'+n+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{s}</svg>\n')
def table(x,y,w,c='#8d6e4c'):return R(x,y,w,14,c,3)+R(x+10,y+14,10,250-y,'#6f5338')+R(x+w-20,y+14,10,250-y,'#6f5338')
R=lambda x,y,w,h,c,rx=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
E=lambda x,y,a,b,c,e='':f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>'
P=lambda d,s='none',w=0,f='none':f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round"/>'
G=lambda x,y,s,inner,rot=0:f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{inner}</g>'
ground=lambda c='#7dba62',y=200:R(0,y,400,260-y,c)
sun=lambda x,y,r=28:C(x,y,r,'#ffd34d')+''.join(f'<line x1="{x}" y1="{y-r-6}" x2="{x}" y2="{y-r-18}" stroke="#f2b134" stroke-width="5" stroke-linecap="round" transform="rotate({a} {x} {y})"/>' for a in range(0,360,45))
cloud=lambda x,y,s=1,c='#fff':G(x,y,s,C(0,0,18,c)+C(22,-10,24,c)+C(48,0,19,c)+R(0,0,48,19,c))
def drops(n=40,x0=10,y0=70,w=380,h=130):
    return ''.join(P(f'M{x0+(i*67)%w} {y0+(i*41)%h} l-5 14','#3f7fc4',3) for i in range(n))
leaf=lambda x,y,c='#e8743b',a=0:G(x,y,1,P('M-9 0 q9 -10 18 0 q-9 10 -18 0 Z',f=c)+P('M-13 0 h6','#8d5a3b',2),a)
def tree(x,y,crown=None,r=38,gy=205):
    t=P(f'M{x} {gy} V{y-10} M{x} {y+18} l-30 -30 M{x} {y+8} l30 -34 M{x} {y-10} l-12 -32 M{x} {y-10} l14 -30','#6f5338',10)
    if crown:t+=C(x,y-22,r,crown)+C(x-r*.8,y,r*.7,crown)+C(x+r*.8,y,r*.7,crown)
    return t
umbrella=lambda x,y,c='#d9452b',s=1:G(x,y,s,P('M-60 0 Q-55 -52 0 -54 Q55 -52 60 0 q-15 -12 -30 0 q-15 -12 -30 0 q-15 -12 -30 0 q-15 -12 -30 0 Z',f=c)+P('M0 -6 V62 q0 14 -14 10','#5a4030',7)+P('M0 -54 v-8','#5a4030',5))
glove=lambda x,y,c='#2f6fd1',a=0:G(x,y,1,''.join(R(-22+i*12,t,11,48,c,5) for i,t in enumerate((-30,-44,-46,-36)))+R(-22,-4,47,46,c,8)+P('M-18 24 L-38 -2',c,13)+R(-23,36,49,18,'#1f4a94',5),a)
shades=lambda x,y:G(x,y,1,R(-62,-18,50,36,'#222',16)+R(12,-18,50,36,'#222',16)+P('M-12 -8 q12 -10 24 0 M-62 -10 l-24 -12 M62 -10 l24 -12','#222',7)+P('M-52 -6 l12 -6 M22 -6 l12 -6','#8fb8d8',4))
scarf=lambda x,y,s=1:G(x,y,s,P('M-22 -30 q22 14 44 0 l4 16 q-26 18 -52 0 Z',f='#d9452b')+P('M2 -12 L20 56 L40 52 L22 -16 Z',f='#d9452b')+P('M-18 -12 L-26 40 L-6 42 L0 -10 Z',f='#c23a22')+P('M8 14 l20 -6 M14 36 l20 -6 M-22 18 l19 2','#ffd34d',5)+P('M22 58 v10 M30 56 v10 M38 54 v10 M-24 42 v10 M-16 43 v10 M-8 44 v10','#d9452b',3))
def car(x,y,c='#2f6fd1',s=1):
    return G(x,y,s,P('M20 0 L50 -40 H130 L165 0 Z',f=c)+P('M55 -32 H86 V-4 H34 Z M96 -32 H126 L150 -4 H96 Z',f='#dff0fa')+R(0,-4,190,40,c,14)+C(45,36,20,'#333')+C(45,36,8,'#aaa')+C(145,36,20,'#333')+C(145,36,8,'#aaa')+C(184,10,6,'#ffd34d'))
wall=lambda:R(0,0,400,205,'#f4e7d0')+R(0,205,400,55,'#c9a77c')
window=lambda x,y,w,h,inner,sky:R(x,y,w,h,sky,4)+inner+R(x,y,w,h,'none',4,'stroke="#fff" stroke-width="8"')+P(f'M{x+w/2} {y} V{y+h}','#fff',5)
# 1a maç günündeki hava: rüzgarlı / yağmurlu / sisli
goal=P('M280 205 V120 H380 V205','#fff',7)+P('M298 123 V202 M316 123 V202 M334 123 V202 M352 123 V202 M283 145 H378 M283 170 H378','#eef',2)
ball=lambda x,y:C(x,y,13,'#fff','stroke="#222" stroke-width="3"')+P(f'M{x} {y-7} l7 5 l-3 8 h-8 l-3 -8 Z',f='#222')
player=lambda x=140,arms='up':person(x,82,.95,skin='b',hair='short',top='#d9452b',legs='#27457d',arms=arms,smile=False)
svg('l1a-windy',ground()+goal+G(62,205,1,P('M0 0 Q6 -70 48 -112','#6f5338',12)+C(62,-118,30,'#4f9a4a')+C(88,-108,22,'#5cab55'))+player()+G(236,66,1,P('M-22 6 q4 -26 26 -24 q18 2 18 22 Z',f='#2f6fd1')+R(8,2,32,8,'#2f6fd1',3),22)
 +P('M150 40 h90 q22 0 16 -18 M20 60 h60 M230 110 h110 q20 0 14 18 M160 190 h70 M250 30 h70','#fff',6)+''.join(leaf(x,y,'#4f9a4a',a) for x,y,a in ((185,95,20),(265,150,-30),(330,80,50),(95,140,10)))+ball(225,215))
svg('l1a-rainy',cloud(40,45,1.3,'#8c9bab')+cloud(160,35,1.6,'#7b8a9a')+cloud(300,48,1.3,'#8c9bab')+ground('#6a9e58')+goal+player(140,'down')+drops(60)+E(90,232,40,8,'#8fc3e8')+E(250,240,55,8,'#8fc3e8')+ball(215,212),'#b7c3cf')
svg('l1a-foggy',ground('#8fae86')+goal+player(140,'down')+ball(215,215)+''.join(R(x,y,w,20,'#eceff1',10,'opacity="0.82"') for x,y,w in ((-20,30,260),(180,62,260),(-30,96,210),(230,118,200),(20,150,190),(200,182,220),(-10,212,150)))+R(0,0,400,260,'#eceff1',0,'opacity="0.35"'),'#d5dade')
# 1b
bag=R(0,205,400,55,'#c9a77c')
svg('l1b-umbrella',bag+umbrella(200,120,'#d9452b',1.5),'#f6efe4')
svg('l1b-gloves',bag+glove(150,130,'#2f6fd1',-10)+G(255,130,1,f'<g transform="scale(-1,1)">{glove(0,0,"#2f6fd1",-10)}</g>'),'#f6efe4')
svg('l1b-sunglasses',bag+G(200,130,1.7,shades(0,0)),'#f6efe4')
# 1c atkının yeri
chair=lambda x:R(x,50,14,160,'#8d5a3b',4)+R(x+96,50,14,160,'#8d5a3b',4)+R(x+8,58,96,22,'#a86f45',5)+R(x-4,140,118,20,'#a86f45',5)+R(x+4,160,12,78,'#8d5a3b')+R(x+94,160,12,78,'#8d5a3b')
svg('l1c-chair',wall()+chair(145)+scarf(200,92,1.25))
svg('l1c-hook',wall()+R(40,14,110,214,'#8d6e4c',4)+C(134,125,6,'#ffd34d')+R(200,45,160,16,'#6f5338',4)+''.join(P(f'M{x} 60 q0 18 14 14','#444',6) for x in (222,330))+P('M270 60 q0 22 16 18','#444',7)+scarf(280,108,1.3))
svg('l1c-car',R(0,190,400,70,'#9aa3ad')+P('M70 140 L120 40 H290 L350 140 Z',f='#2f6fd1')+P('M98 132 L134 54 H196 V132 Z M210 54 H278 L322 132 H210 Z',f='#dff0fa')+R(20,135,365,65,'#2f6fd1',22)+C(95,200,34,'#333')+C(95,200,14,'#aaa')+C(310,200,34,'#333')+C(310,200,14,'#aaa')+R(222,105,70,28,'#555',8)+scarf(262,88,.8))
# 1d pazar günü
family=lambda y:person(70,y,.85,skin='a',hair='long',hc='#7a4a24',top='#5fb38a',arms='forward')+person(200,y+12,.72,skin='a',hair='curly',hc='#3a2a1d',top='#f2b134',arms='forward')+person(330,y,.85,skin='b',hair='short',top='#4a7bd1',arms='forward')
board=R(130,148,140,26,'#fff',3,'stroke="#c0392b" stroke-width="4"')+''.join(R(136+i*16,153,14,16,'#2e5e4e' if i%2 else '#f2c94c') for i in range(8))+R(286,146,18,18,'#fff',4,'stroke="#333" stroke-width="2"')+C(295,155,3,'#222')+C(120,160,7,'#d9452b')+C(106,162,7,'#2f6fd1')
svg('l1d-game',wall()+window(150,15,100,70,drops(10,160,20,80,45),'#8c9bab')+family(72)+table(30,174,340)+G(0,8,1,board))
svg('l1d-picnic',sun(340,45)+ground('#7dba62',140)+tree(55,90,'#4f9a4a',34,160)+family(92)+P('M40 200 H360 L390 252 H10 Z',f='#d9452b')+P('M120 200 L105 252 M200 200 V252 M280 200 L295 252 M25 225 H375','#fff',5)+R(165,188,70,36,'#b98247',6)+P('M175 190 q25 -36 50 0','#8d5a3b',5)+C(120,218,10,'#e23b3b')+C(276,218,11,'#f2b134')+E(315,226,22,9,'#f3d9a4'))
svg('l1d-film',R(0,0,400,260,'#3b3654')+R(90,18,220,126,'#111',8)+R(100,28,200,106,'#7fc4e8')+P('M100 134 L160 70 L205 120 L245 85 L300 134 Z',f='#5fb38a')+C(270,52,14,'#ffd34d')+R(60,170,280,70,'#8e5ea2',22)+''.join(C(x,162,24,'#e0ac7e')+P(f'M{x-25} 162 q0 -34 25 -32 q25 -2 25 32 q-10 -18 -25 -16 q-15 -2 -25 16 Z',f=h) for x,h in ((125,'#7a4a24'),(200,'#3a2a1d'),(275,'#1f1610')))+R(50,192,300,62,'#7d4f90',18)+R(180,180,40,30,'#d9452b',4)+''.join(C(185+i*8,180,6,'#fff3c4') for i in range(5)))
# 1e takvim fotoğrafı
base=ground()+tree(200,120,None)
svg('l1e-autumn',ground('#b7a25c')+tree(200,118,'#e8743b',48)+C(175,85,24,'#d9452b')+C(232,105,22,'#c23a22')+C(208,72,18,'#f2b134')+''.join(leaf(x,y,c,a) for x,y,c,a in ((100,120,'#d9452b',30),(300,100,'#e8743b',-20),(120,180,'#f2b134',60),(285,170,'#d9452b',10),(80,218,'#e8743b',0),(150,230,'#d9452b',45),(250,222,'#f2b134',-30),(320,235,'#e8743b',20))))
svg('l1e-blossom',sun(345,45,24)+ground('#7dba62')+tree(200,118,'#f6a9c6',48)+''.join(C(x,y,7,'#fff')+C(x,y,2.5,'#f2c94c') for x,y in ((170,80),(205,65),(235,92),(160,112),(198,105),(248,125),(178,130),(222,130)))+''.join(C(x,y,6,c)+C(x,y,2,'#fff') for x,y,c in ((60,222,'#ffd34d'),(100,238,'#d9452b'),(300,225,'#7d4fa0'),(340,242,'#ffd34d'))))
svg('l1e-bare',ground('#f4f8fb')+tree(200,120,None)+P('M170 90 l-22 -6 M230 82 l24 -4 M188 78 l-4 -24 M214 80 l8 -28 M172 108 l-4 -20','#6f5338',5)+''.join(C(x,y,3,'#fff') for x,y in ((40,40),(90,90),(130,35),(300,55),(350,100),(270,30),(60,150),(330,170),(120,160),(375,30))),'#b9c9d8')
# 1f saat: 9.00 / 9.15 / 9.45
import math
def clock(h,m):
    def hand(a,l,w):
        a=math.radians(a);return f'<line x1="200" y1="130" x2="{200+l*math.sin(a):.1f}" y2="{130-l*math.cos(a):.1f}" stroke="#222" stroke-width="{w}" stroke-linecap="round"/>'
    ticks=''.join(f'<line x1="200" y1="34" x2="200" y2="{48 if i%3==0 else 42}" stroke="#222" stroke-width="{6 if i%3==0 else 3}" transform="rotate({i*30} 200 130)"/>' for i in range(12))
    return C(200,130,110,'#fff','stroke="#2f6fd1" stroke-width="10"')+ticks+hand((h%12)*30+m*.5,55,10)+hand(m*6,88,6)+C(200,130,8,'#d9452b')
for n,m in (('900',0),('915',15),('945',45)):svg('l1f-'+n,clock(9,m),'#e3eef5')
# 1g bahçe işi
kid=lambda x,arms:person(x,92,.95,skin='b',hair='short',hc='#3a2a1d',top='#f2b134',legs='#3b4a63',arms=arms)
svg('l1g-leaves',ground('#7dba62')+tree(60,110,'#e8743b',34)+kid(170,'right')+P('M205 138 L268 214','#8d5a3b',7)+P('M248 224 L290 204 M248 224 l-4 16 M258 219 l0 18 M269 214 l4 17 M280 209 l8 15','#555',5)
 +''.join(leaf(300+(i*23)%70,235-(i*13)%34,('#d9452b','#e8743b','#f2b134')[i%3],i*37) for i in range(22))+''.join(leaf(x,y,'#d9452b',30) for x,y in ((100,230),(130,150),(235,245))))
svg('l1g-grass',ground('#6fae5a')+''.join(P(f'M{x} 228 l3 -22 M{x+7} 228 v-26 M{x+14} 228 l-3 -22','#3f8a3b',3) for x in range(262,390,22))+kid(105,'right')+P('M135 148 H160 L210 205','#333',8)+R(188,192,76,30,'#d9452b',8)+R(208,176,36,20,'#555',5)+C(200,224,14,'#333')+C(252,224,14,'#333'))
svg('l1g-water',ground('#7dba62')+''.join(P(f'M{x} 232 v-34','#3f8a3b',5)+''.join(C(x+dx,198+dy,8,c) for dx,dy in ((-8,0),(8,0),(0,-8),(0,8)))+C(x,198,6,'#ffd34d') for x,c in ((250,'#d9452b'),(295,'#e5649a'),(340,'#7d4fa0'),(375,'#d9452b')))+kid(120,'right')+R(148,128,52,40,'#2f8f8a',8)+P('M160 128 q14 -22 30 0','#2f8f8a',6)+P('M198 152 L244 132','#2f8f8a',9)+E(247,131,6,12,'#1f6f6a')+''.join(P(f'M{250+i*9} {140+i*4} q6 14 4 30','#3f7fc4',3) for i in range(5)))
# 1h ulaşım (karlı)
snow=''.join(C((i*71)%390+5,(i*47)%110+8,3,'#fff') for i in range(34))
land=R(0,200,400,60,'#f4f8fb')
svg('l1h-train',snow+land+R(0,226,400,6,'#555')+''.join(R(x,232,12,12,'#8d5a3b') for x in range(5,400,34))+R(20,104,160,110,'#d9452b',8)+R(194,104,186,110,'#d9452b',24)+R(178,150,20,12,'#333')+''.join(R(x,122,34,34,'#dff0fa',4) for x in (34,80,126,208,254,300))+P('M344 122 h16 q14 8 16 36 h-32 Z',f='#dff0fa')+R(20,174,360,10,'#fff')+''.join(C(x,216,13,'#333') for x in (48,82,130,164,220,254,316,350))+R(20,92,160,14,'#9aa3ad',6)+R(194,92,170,14,'#9aa3ad',6),'#b9c9d8')
svg('l1h-car',snow+land+car(70,170,'#2f8f5b',1.35)+R(146,110,92,10,'#fff',5)+P('M20 236 h90 M200 246 h150','#c5d3df',5),'#b9c9d8')
svg('l1h-coach',snow+land+R(30,76,340,136,'#f2b134',22)+''.join(R(50+i*52,96,42,50,'#dff0fa',5) for i in range(5))+P('M316 96 h30 q16 4 16 50 h-46 Z',f='#dff0fa')+R(30,164,340,10,'#2f6fd1')+C(100,214,24,'#333')+C(100,214,9,'#aaa')+C(300,214,24,'#333')+C(300,214,9,'#aaa')+C(364,190,7,'#fff6c9'),'#b9c9d8')
# konuşma 1: yağmurlu gün, evde kutu oyunu
rain=cloud(70,48,.8,'#7b8a9a')+cloud(175,58,.9,'#8c9bab')+drops(34,45,66,220,62)
svg('s-1',wall()+window(30,20,250,125,rain,'#a9b6c4')+R(330,60,8,110,'#6f5338')+P('M306 70 L362 70 L350 36 L318 36 Z',f='#f2b134')+person(100,84,1,skin='c',hair='long',hc='#1f1610',top='#7d4fa0',arms='forward')+person(285,84,1,skin='a',hair='short',hc='#b5651d',top='#2f8f5b',arms='forward')
 +table(40,178,310)+R(140,160,110,20,'#fff',3,'stroke="#c0392b" stroke-width="4"')+''.join(R(146+i*14,164,12,12,'#2e5e4e' if i%2 else '#f2c94c') for i in range(7))+C(125,170,6,'#d9452b')+C(264,170,6,'#2f6fd1')+R(300,154,22,24,'#d9452b',5)+P('M322 160 q12 6 0 12','#d9452b',4)+P('M308 148 q-6 -8 0 -16','#999',3)+R(66,154,22,24,'#2f6fd1',5))
# konuşma 2: rüzgarlı günde uçurtma
kite=P('M300 22 L336 58 L300 108 L268 58 Z','#8d1f10',3,'#d9452b')+P('M300 22 V108 M268 58 H336','#ffd34d',3)+P('M300 108 q26 14 8 32 q-18 16 12 34','#555',2)+''.join(P(f'M{x-9} {y-6} L{x+9} {y+6} V{y-6} L{x-9} {y+6} Z',f='#2f6fd1') for x,y in ((309,128),(304,149),(318,170)))
svg('s-2',cloud(40,40,.9)+cloud(170,70,.7)+P('M0 190 Q120 130 250 180 T400 175 V260 H0 Z',f='#7dba62')+G(372,190,1,P('M0 0 Q-2 -50 -34 -82','#6f5338',10)+C(-46,-88,24,'#4f9a4a')+C(-64,-78,17,'#5cab55'))
 +person(110,96,1,skin='b',hair='long',hc='#7a4a24',top='#2f6fd1',legs='#3b4a63',arms='right')+person(196,128,.72,skin='b',hair='curly',hc='#3a2a1d',top='#f2b134',legs='#4a5568',arms='up')+P('M137 171 Q220 130 300 62','#444',2)+kite
 +P('M20 90 h60 q18 0 12 -14 M150 30 h70 M330 130 h50 M30 140 h34','#fff',5)+''.join(leaf(x,y,'#e8743b',a) for x,y,a in ((60,120,25),(245,105,-30),(250,215,10),(355,90,50))))
print('tamam')
