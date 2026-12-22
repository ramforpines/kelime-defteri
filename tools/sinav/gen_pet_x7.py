#!/usr/bin/env python3
"""B1 Sınav 7 (Çevre ve doğa) · Listening Part 1 resimli şıklar ve Speaking Part 2/3 çizimleri, yazısız. Çıktı: ../../img/pet/g7-{l1,p2,p3}*.svg
Kullanım: python3 gen_pet_x7.py"""
import os, math, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'g7-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def oval(x,y,rx,ry,c,extra=''):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def path(d,stroke='none',w=0,fill='none'):return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def poly(d,c):return path(d,fill=c)
def g(x,y,inner,s=1,a=0):return f'<g transform="translate({x},{y}) rotate({a}) scale({s})">{inner}</g>'
SAND=rect(0,200,400,60,'#e9d29c')
FLOOR=rect(0,200,400,60,'#d8c3a5')
GRASS=rect(0,200,400,60,'#8fc46a')
SUN=circ(345,40,22,'#ffd34d')
SKY='#cfe9f6'
# ---- l1a: sahilde toplananlar ----
def bag(c):return path('M-30 -38 q0 -42 18 -28 M30 -38 q0 -42 -18 -28',c,9)+path('M-34 -42 L-14 -30 H14 L34 -42 L48 48 Q0 66 -48 48 Z','#7d8a99',3,c)
svg('l1a-bags',SAND+g(105,150,bag('#ffffff'),1.1,-8)+g(215,165,bag('#cfe0ff'),1,6)+g(310,145,bag('#f6f6f6'),1.05,14),SKY)
def bottle(c):return path('M-12 -90 h24 v24 q18 14 18 34 v88 q0 8 -8 8 h-44 q-8 0 -8 -8 v-88 q0 -20 18 -34 Z','#2f7a5a',3,c)+rect(-14,-104,28,16,'#d9452b',3)+rect(-30,-10,60,32,'#ffffffaa')
svg('l1a-bottles',SAND+''.join(g(x,155,bottle('#9fd8c0'),1,a) for x,a in ((105,-7),(200,2),(295,9))),SKY)
def can(c):return rect(-32,-48,64,96,c,8)+oval(0,-48,32,9,'#c3cad2')+oval(0,-48,16,4,'#7d8794')+oval(0,48,32,7,'#aab2bc')+rect(-32,-14,64,28,'#ffffff88')
svg('l1a-cans',SAND+g(105,170,can('#d9452b'),1,-6)+g(200,168,can('#2f6fd1'),1.05)+g(300,172,can('#3e9962'),1,8),SKY)
# ---- l1b: ulaşım ----
TREE=lambda x,y,s=1:g(x,y,rect(-7,0,14,45,'#6f5338')+circ(0,-12,30,'#4f9a4a')+circ(-18,6,20,'#5aa856')+circ(18,6,20,'#5aa856'),s)
def wheel(x,y,r=34):return circ(x,y,r,'none','stroke="#222" stroke-width="7"')+circ(x,y,5,'#222')
svg('l1b-car',rect(0,200,400,60,'#8b9096')+TREE(55,140)+path('M95 190 V150 L135 145 L170 100 H260 L300 148 L340 158 V190 Z','#8e2a2a',3,'#d9452b')+path('M178 112 H212 V145 H146 Z M224 112 H254 L284 145 H224 Z',fill='#bfe3f7')+''.join(circ(x,192,26,'#222')+circ(x,192,10,'#c3cad2') for x in (150,285)),SKY)
svg('l1b-bike',GRASS+TREE(50,140)+wheel(130,190)+wheel(285,190)+path('M130 190 L180 130 H250 L210 190 Z M180 130 L210 190 M250 130 L285 190 M180 130 L173 112 M250 130 L244 100 H266','#2f6fd1',8)+path('M158 110 h32','#222',10)+circ(210,190,9,'#444'),SKY)
svg('l1b-walk',GRASS+path('M0 235 Q130 205 220 235 T400 225','#5aa9d6',34)+path('M0 195 Q180 175 400 188','#e7d3a7',20)+TREE(60,115)+TREE(345,115,.9)+person(155,64,skin='b',hair='cap',hc='#2f6690',top='#e8743b',legs='#3b4a63',arms='right')+person(245,70,skin='c',hair='long',hc='#1f1610',top='#5fb38a',legs='#3b4a63',arms='left'),SKY)
# ---- l1c: getirilecek eşya ----
svg('l1c-spade',GRASS+rect(190,30,20,140,'#a9713d',5)+path('M175 30 h50','#6f4a2a',16)+path('M160 160 H240 V200 Q240 235 200 248 Q160 235 160 200 Z','#59636e',4,'#9aa3ad'),SKY)
def glove(c):return ''.join(rect(x,y,22,70,c,11) for x,y in ((-44,-66),(-20,-80),(4,-78),(28,-60)))+rect(-44,-20,94,80,c,20)+path('M-40 22 q-40 -10 -38 -46 q14 -12 24 4 l20 22 Z',fill=c)+rect(-36,58,78,26,'#3b4a63',5)
svg('l1c-gloves',FLOOR+g(130,135,glove('#f2b134'),1,-10)+g(285,135,'<g transform="scale(-1,1)">'+glove('#f2b134')+'</g>',1,10),'#f3ebdd')
BOOT=path('M-35 -80 H25 V10 Q68 14 72 44 V58 H-35 Z','#1f4d34',4,'#3e7a4a')+rect(-38,56,114,16,'#2b2b2b',5)+path('M-35 -62 H25','#2b5c40',8)
svg('l1c-boots',FLOOR+g(120,155,BOOT)+g(260,165,BOOT),'#eef2f6')
# ---- l1d: orman hayvanları ----
FOREST=GRASS+''.join(poly(f'M{x-32} 205 L{x} 70 L{x+32} 205 Z','#7fb08a') for x in (35,90,320,372))
deer=(''.join(rect(x,150,11,75,'#8d5a3b',4) for x in (150,172,240,262))+oval(210,145,72,36,'#b7793f')+poly('M248 145 L268 70 L298 78 L278 158 Z','#b7793f')+oval(296,72,30,19,'#b7793f')+circ(320,76,6,'#222')+circ(296,66,4,'#222')
      +poly('M268 58 L250 38 L282 52 Z','#b7793f')+path('M284 56 L276 18 M278 32 L258 16 M280 40 L298 22 M298 58 L312 18 M306 36 L330 24','#6f4a2a',6)+circ(140,138,12,'#fff'))
svg('l1d-deer',FOREST+deer,SKY)
fox=(poly('M150 170 Q60 190 62 110 Q100 150 165 140 Z','#e8743b')+poly('M62 110 Q68 135 86 142 Q72 150 64 140 Z','#fff')+''.join(rect(x,178,13,48,'#3a2a1d',4) for x in (165,188,232,252))+oval(212,165,68,32,'#e8743b')
     +poly('M240 90 L252 50 L275 92 Z','#e8743b')+poly('M292 92 L318 52 L322 100 Z','#e8743b')+poly('M232 100 Q282 66 332 100 L338 122 L282 168 L245 138 Z','#e8743b')+poly('M270 140 L338 120 L282 168 Z','#fff')+circ(338,121,7,'#222')+circ(268,110,5,'#222')+circ(303,108,5,'#222'))
svg('l1d-fox',FOREST+fox,SKY)
owl=(path('M60 215 H340','#6f4a2a',20)+oval(200,135,66,82,'#8d6e4c')+poly('M140 80 L140 30 L180 62 Z','#8d6e4c')+poly('M260 80 L260 30 L220 62 Z','#8d6e4c')+oval(200,165,40,45,'#d9c3a0')
     +''.join(circ(x,100,28,'#fff')+circ(x,100,15,'#f2b134')+circ(x,100,8,'#222') for x in (170,230))+poly('M188 120 H212 L200 144 Z','#f28c38')+path('M178 212 v12 M190 212 v12 M210 212 v12 M222 212 v12','#f28c38',6))
svg('l1d-owl',FOREST+owl,SKY)
# ---- l1e: saatler ----
def clock(name,h,m):
    cx,cy=200,128
    s=circ(cx,cy,104,'#fff','stroke="#333" stroke-width="8"')
    for i in range(12):
        a=math.radians(i*30);r=78 if i%3==0 else 84
        s+=path(f'M{cx+r*math.sin(a):.1f} {cy-r*math.cos(a):.1f} L{cx+94*math.sin(a):.1f} {cy-94*math.cos(a):.1f}','#333',5 if i%3==0 else 3)
    ha=math.radians((h%12)*30+m*0.5);ma=math.radians(m*6)
    s+=path(f'M{cx} {cy} L{cx+54*math.sin(ha):.1f} {cy-54*math.cos(ha):.1f}','#222',10)+path(f'M{cx} {cy} L{cx+82*math.sin(ma):.1f} {cy-82*math.cos(ma):.1f}','#c0392b',5)+circ(cx,cy,7,'#222')
    svg(name,s)
clock('l1e-0900',9,0);clock('l1e-0915',9,15);clock('l1e-0930',9,30)
# ---- l1f: balkonda yetiştirilen ----
def balcony(inner):return rect(0,220,400,40,'#c9c2b5')+inner+rect(110,168,180,62,'#c96f4a',8)+rect(100,158,200,18,'#a95a3a',5)
def leaf(x,y,a,c='#4f9a4a',s=1):return g(x,y,oval(0,-16,9,18,c)+path('M0 0 V-28','#2f6a34',2),s,a)
tom=''.join(path(f'M{x} 160 V45','#3e7a4a',7)+''.join(leaf(x,y,a) for y,a in ((75,-55),(100,60),(135,-60)))+''.join(circ(x+dx,y,14,'#d9342b')+poly(f'M{x+dx-7} {y-12} h14 l-7 8 Z','#2f6a34') for dx,y in ((-18,88),(17,118),(-16,143))) for x in (155,245))
svg('l1f-tomatoes',balcony(tom),SKY)
flw=''.join(path(f'M{x} 160 V{y}','#3e7a4a',5)+''.join(circ(x+13*math.cos(k*math.pi/3),y+13*math.sin(k*math.pi/3),9,c) for k in range(6))+circ(x,y,9,'#ffd34d')+leaf(x,150,45) for x,y,c in ((135,95,'#e5649a'),(178,62,'#8a5ad1'),(225,90,'#d9452b'),(266,68,'#f28c38')))
svg('l1f-flowers',balcony(flw),SKY)
herbs=''.join(''.join(leaf(x+dx,y,a,c,.9) for dx,y,a in ((0,160,0),(-8,160,-40),(8,160,40),(0,135,-30),(0,135,30),(0,115,0))) for x,c in ((140,'#5dbb63'),(200,'#3e9962'),(260,'#86c96a')))
svg('l1f-herbs',balcony(herbs),SKY)
# ---- l1g: pillerin yeri ----
def batt(x,y,s=1,a=0):return g(x,y,rect(-11,-22,22,48,'#2f3e46',4)+rect(-11,-22,22,14,'#f2b134',3)+rect(-5,-29,10,8,'#9aa3ad',2),s,a)
ARROWS=''.join(poly(f'M{x} {y} l20 -30 l20 30 h-12 v14 h-16 v-14 Z','#fff') for x,y in ((180,150),))
truck=rect(0,215,400,45,'#8b9096')+rect(35,60,170,155,'#3e9962',6)+poly('M22 62 L120 15 L218 62 Z','#2f7a4a')+rect(95,150,50,65,'#2b5c40')
contain=''.join(rect(x,135,48,80,c,5)+rect(x-3,128,54,12,'#333',3) for x,c in ((225,'#2f6fd1'),(283,'#f2c94c'),(341,'#d9452b')))
svg('l1g-centre',truck+g(-80,-55,ARROWS)+batt(249,100,1)+batt(308,95,1,15)+contain,SKY)
shop=FLOOR+rect(20,25,200,180,'#fff',6,'stroke="#8a94a0" stroke-width="4"')+''.join(path(f'M28 {y} H212','#8a94a0',5)+''.join(rect(x,y-34,24,32,c,3) for x,c in zip(range(36,200,36),('#d9452b','#f2b134','#3e9962','#2f6fd1','#e5649a'))) for y in (75,130,185))
cart=path('M235 95 H258 L278 175 H348 L366 120 H264','#555',6)+circ(285,195,10,'#222')+circ(340,195,10,'#222')
box=rect(150,160,90,75,'#8a5ad1',8)+rect(172,160,46,9,'#222',3)+batt(195,204,.9)
svg('l1g-market',shop+cart+box,'#eef2f6')
coat=(path('M200 40 q-4 -26 16 -24 q14 6 0 16','#555',4)+poly('M160 42 L200 62 L240 42 L300 75 L330 195 L285 205 L268 125 L272 245 H128 L132 125 L115 205 L70 195 L100 75 Z','#2f6690')+path('M200 62 V245','#1f4563',4)+''.join(circ(212,y,5,'#f2c94c') for y in (90,130,170,210))
      +batt(228,172,.8,-12)+batt(249,174,.8,12)+rect(214,175,48,40,'#3d7db0',4,'stroke="#1f4563" stroke-width="3"'))
svg('l1g-coat',rect(0,245,400,15,'#d8c3a5')+coat,'#f3ebdd')
# ---- l1h: pazarda alınan ----
svg('l1h-bag',FLOOR+path('M160 90 q0 -65 40 -65 q40 0 40 65','#b7955f',11)+poly('M115 85 H285 L305 225 H95 Z','#e3cfa0')+path('M115 100 H285','#b7955f',4)+leaf(200,185,-25,'#3e9962',2.2),'#f3ebdd')
svg('l1h-jar',FLOOR+rect(135,60,130,170,'#d8eef5',24,'stroke="#6f93a5" stroke-width="5"')+rect(148,38,104,28,'#a95a3a',6)+rect(143,130,114,94,'#fbf8ee',18)+''.join(oval(x,y,5,2.5,'#cfc4a0') for x in range(155,250,16) for y in range(143,218,13))+path('M152 80 v40','#fff',8),'#f3ebdd')
svg('l1h-bottle',FLOOR+rect(172,22,56,30,'#333',6)+path('M180 50 h40 v14 q30 12 30 45 v108 q0 14 -14 14 h-72 q-14 0 -14 -14 v-108 q0 -33 30 -45 Z','#6b7684',4,'#b9c2cc')+rect(150,120,100,55,'#2f9c9c')+path('M172 85 v130','#ffffffaa',9)+path('M222 30 q30 4 14 34','#333',6),'#f3ebdd')
# ---- Konuşma Part 2: doğada vakit ----
def sapling(x,y,s=1):return g(x,y,oval(0,0,24,7,'#8d5a3b')+path('M0 0 V-42','#6f5338',5)+leaf(0,-28,-55,'#4f9a4a')+leaf(0,-32,55,'#5aa856')+leaf(0,-42,0,'#4f9a4a'),s)
svg('p2-plant',GRASS+SUN+person(80,80,skin='b',hair='cap',hc='#2f6690',top='#e8743b',legs='#3b4a63',arms='right')+sapling(135,215)+person(215,75,skin='c',hair='long',hc='#1f1610',top='#e5649a',legs='#3b4a63',arms='forward')+sapling(215,235)
    +person(320,80,skin='d',hair='bun',hc='#1f1610',top='#5fb38a',legs='#3b4a63',arms='left')+sapling(265,212)+path('M360 130 L372 225','#8d5a3b',7)+poly('M362 220 h22 l-4 28 h-14 Z','#9aa3ad')+sapling(30,235,.8),SKY)
def duck(x,y,s=1):return g(x,y,oval(0,0,24,13,'#8d5a3b')+circ(20,-14,10,'#2f7a5a')+poly('M28 -16 l14 4 l-14 4 Z','#f2b134')+poly('M-20 -4 l-16 -10 l6 16 Z','#6f4a2a'),s)
lake=rect(0,140,400,120,'#8fc46a')+oval(295,175,150,45,'#5aa9d6')
man=(path('M60 215 q50 -20 90 5','#3b4a63',18)+person(78,122,skin='a',hair='short',top='#d9452b',arms='down')+path('M70 184 L98 158 M86 186 L112 158','#f0c9a0',8)+''.join(rect(x,142,30,16,'#222',6)+circ(x+30,150,9,'#555') for x in (84,))+rect(84,156,30,12,'#333',5))
svg('p2-watch',lake+SUN+TREE(30,105,1.2)+duck(230,170)+duck(300,190,.9)+duck(350,160,.8)+man+path('M180 225 q6 -30 0 -50 M195 228 q-2 -24 6 -40 M385 215 q-4 -30 4 -48','#3e7a4a',5),SKY)
# ---- Konuşma Part 3: okul çevre projeleri ----
RECYCLE=path('M-14 8 L0 -16 L14 8 Z','#fff',5)
svg('p3-bins',FLOOR+''.join(rect(x,95,80,125,c,8)+rect(x-6,75,92,24,c,6)+rect(x+22,81,36,7,'#222',3)+g(x+40,160,RECYCLE) for x,c in ((45,'#2f6fd1'),(160,'#f2b134'),(275,'#3e9962'))),'#eef2f6')
def bike(x,c):return g(x,195,wheel(-28,0,24)+wheel(34,0,24)+path('M-28 0 L-5 -34 H28 L8 0 Z M28 -34 L34 0 M28 -34 L24 -52 H36 M-5 -34 L-9 -46 H-18',c,5))
school=rect(70,25,260,120,'#d9a47a')+poly('M55 30 L200 0 L345 30 Z','#a95a3a')+''.join(rect(x,45,34,34,'#bfe3f7',3) for x in (90,140,226,276))+rect(180,85,40,60,'#6f4a3a')
rack=''.join(path(f'M{x} 222 v-45 q14 -16 28 0 v45','#6b7684',6) for x in (60,170,280))
svg('p3-bikes',rect(0,145,400,115,'#c9c2b5')+school+rack+bike(75,'#d9452b')+bike(195,'#2f6fd1')+bike(315,'#3e9962'),SKY)
beds=''
for x,c in ((30,'#d9342b'),(155,'#f28c38'),(280,'#7ccf5a')):
    beds+=rect(x,175,100,45,'#a9713d',5)+path(f'M{x} 195 h100','#7d522a',3)+''.join(leaf(x+d,176,a,'#4f9a4a',1.3) for d in (20,50,80) for a in (-35,35,0))+''.join(circ(x+d,162,10,c) for d in (32,68))
svg('p3-garden',GRASS+SUN+rect(0,110,400,8,'#b7955f')+''.join(rect(x,95,10,45,'#b7955f') for x in range(10,400,45))+beds,SKY)
bird=oval(0,0,22,15,'#e8743b')+circ(17,-12,11,'#2f6690')+circ(21,-14,2.5,'#fff')+poly('M27 -13 l13 3 l-13 4 Z','#333')+poly('M-19 -3 l-20 -10 l8 18 Z','#2f6690')+path('M-2 14 v9 M8 14 v9','#333',3)
svg('p3-birds',rect(0,0,95,260,'#8d5a3b')+path('M85 195 Q220 180 370 200','#6f4a2a',16)+rect(95,75,100,105,'#c98b4a',6)+poly('M82 85 L145 30 L208 85 Z','#a95a3a')+circ(145,115,20,'#3a2a1d')+rect(130,143,30,8,'#6f4a2a',3)+g(285,170,bird,1.2)+''.join(circ(x,y,r,'#5aa856') for x,y,r in ((60,20,55),(150,0,40),(330,30,45),(390,80,35))),SKY)
def shirt(x,c):return path(f'M{x} 62 v-12 q0 -8 8 -8','#555',3)+poly(f'M{x-12} 62 L{x} 70 L{x+12} 62 L{x+34} 80 L{x+24} 100 L{x+18} 94 V150 H{x-18} V94 L{x-24} 100 L{x-34} 80 Z',c)
svg('p3-swap',FLOOR+path('M40 48 H290 M50 48 V230 M280 48 V230','#555',7)+shirt(90,'#d9452b')+shirt(155,'#2f6fd1')+shirt(225,'#f2b134')+person(345,88,skin='c',hair='curly',hc='#1f1610',top='#8a5ad1',legs='#3b4a63',arms='left')+rect(110,185,110,45,'#c98b4a',5)+oval(140,185,26,10,'#3e9962')+oval(188,183,28,11,'#e5649a'),'#f3ebdd')
print('g7 img tamam')
