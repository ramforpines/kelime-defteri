#!/usr/bin/env python3
"""B1 Sınav 6 · Listening Part 1 resimli şıklar ve Speaking Part 2/3 çizimleri, yazısız. Çıktı: ../../img/pet/s6-{l1,p2,p3}*.svg
Kullanım: python3 gen_pet_x6.py"""
import os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'s6-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def ell(x,y,a,b,c,extra=''):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {extra}/>'
def path(d,stroke='none',w=0,fill='none'):return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
FLOOR=rect(0,200,400,60,'#d8c3a5');GROUND=rect(0,200,400,60,'#8fc46a')
PLATE=ell(200,175,165,55,'#fff','stroke="#bbb" stroke-width="5"')+ell(200,172,125,38,'#f4f4f4')
# ---- l1a: yemekler ----
svg('l1a-fish',PLATE+path('M95 165 Q165 95 260 160 Q165 220 95 165 Z','#2f5f7f',4,'#7fb3d5')+path('M258 160 L315 125 L305 165 L315 200 Z','#2f5f7f',4,'#7fb3d5')+circ(125,155,7,'#222')+path('M150 135 q18 28 0 56','#2f5f7f',4)+path('M285 90 a30 30 0 0 1 60 0 Z','#e0b400',3,'#f7dc4a'),'#f3ebdd')
svg('l1a-omelette',PLATE+path('M85 180 Q95 95 200 95 Q305 95 315 180 Q200 205 85 180 Z','#d99a1f',5,'#f7cf46')+''.join(circ(x,y,7,c) for x,y,c in ((140,150,'#5dbb63'),(185,128,'#e23b3b'),(235,148,'#5dbb63'),(260,170,'#e23b3b'),(200,168,'#5dbb63'))),'#f3ebdd')
svg('l1a-pasta',PLATE+''.join(path(f'M{100+i*12} {180-(i%3)*8} q30 -{70+(i%4)*10} 70 0 t60 -8','#eab93c',7) for i in range(7))+ell(200,125,48,24,'#c0392b')+circ(185,120,11,'#8a5a3a')+circ(216,124,11,'#8a5a3a')+path('M205 100 q18 -20 34 -8 q-16 18 -34 8','#2e7d32',2,'#4f9a4a'),'#f3ebdd')
# ---- l1b: çalgılar ----
svg('l1b-violin',FLOOR+'<g transform="rotate(35 200 130)">'+ell(200,165,48,52,'#a5521f')+ell(200,105,36,38,'#a5521f')+rect(180,118,40,30,'#a5521f')+rect(193,20,14,120,'#3a2416',3)+circ(200,18,13,'#a5521f')+path('M196 25 V190 M204 25 V190','#eee',2)+rect(182,178,36,7,'#3a2416')+'</g>'+path('M70 215 L300 30','#7a4a24',6),'#f3ebdd')
svg('l1b-flute',FLOOR+'<g transform="rotate(-18 200 130)">'+rect(40,117,320,26,'#cfd6de',12,'stroke="#7f8c99" stroke-width="4"')+''.join(circ(x,130,7,'#555') for x in (130,160,190,220,250,280,310))+ell(75,130,11,7,'#333')+'</g>','#f3ebdd')
svg('l1b-drums',FLOOR+circ(200,160,58,'#fff','stroke="#c0392b" stroke-width="16"')+''.join(rect(x,95,70,42,'#c0392b',6)+ell(x+35,95,35,10,'#eee')+path(f'M{x+35} 137 V225','#555',6) for x in (60,270))+path('M55 55 h80 M300 45 h80','#e0b400',8)+path('M95 58 V95 M340 48 V95','#555',5)+path('M160 40 L205 100 M245 40 L200 100','#8d5a3b',8),'#f3ebdd')
# ---- l1c: saatin yeri ----
def watch(x,y):return rect(x-9,y-34,18,68,'#222',6)+rect(x-19,y-20,38,40,'#333',10)+rect(x-13,y-14,26,28,'#56ccf2',5)
svg('l1c-coat',FLOOR+path('M150 40 L95 75 L70 190 L105 198 L130 115 V235 H270 V115 L295 198 L330 190 L305 75 L250 40 L200 75 Z','#27457d',5,'#3d63a8')+path('M200 75 V235','#27457d',4)+watch(235,150)+rect(212,155,48,42,'#31528f',4,'stroke="#f2c94c" stroke-width="4"'))
svg('l1c-bag',FLOOR+path('M140 115 q0 -60 60 -60 q60 0 60 60','#333',10)+ell(200,120,120,22,'#4a1f27')+watch(200,108)+path('M80 120 Q200 160 320 120 L305 220 H95 Z','#7a2230',5,'#a93245')+rect(120,170,160,12,'#f4f1e8',4))
svg('l1c-shelf',rect(50,160,300,16,'#8d5a3b',3)+path('M80 176 v40 l30 -40 M320 176 v40 l-30 -40','#6f5338',8)+watch(200,126)+rect(80,90,22,70,'#2f6fd1',3)+rect(106,100,20,60,'#e8743b',3)+rect(285,120,36,40,'#c9806a',6)+circ(303,105,20,'#4f9a4a'),'#f3ebdd')
# ---- l1d: egzersizler ----
def stick(d,hx,hy,c='#3b4a63'):return path(d,c,13)+circ(hx,hy,18,'#e0ac7e')
svg('l1d-jog',GROUND+path('M0 235 H400','#c9a77a',26)+stick('M210 90 L190 145 M205 105 L165 125 L150 100 M205 105 L245 130 L270 115 M190 145 L235 170 L225 215 M190 145 L150 185 L110 180',218,66)+path('M70 110 h50 M55 140 h50 M80 170 h35','#999',5),'#cfe9f6')
svg('l1d-swim',rect(0,130,400,130,'#3f9fd4')+stick('M140 150 L260 165 M160 152 Q190 70 240 110 M260 165 L320 150',115,135,'#e0ac7e')+path('M0 165 q25 -18 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0','#fff',6)+path('M0 215 q25 -18 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0','#bfe3f7',5),'#cfe9f6')
svg('l1d-yoga',FLOOR+rect(80,215,240,14,'#7b5ea7',7)+stick('M200 90 V165 M200 110 L150 150 L135 180 M200 110 L250 150 L265 180 M200 165 L130 195 L225 208 M200 165 L270 195 L175 208',200,62,'#2e7d6b')+circ(135,183,8,'#e0ac7e')+circ(265,183,8,'#e0ac7e'),'#f3ebdd')
# ---- l1e: gece göğü ----
HILL=path('M0 260 V205 Q100 170 200 210 T400 200 V260 Z',fill='#2f5d3a')
def cloud(x,y,c):return circ(x,y,30,c)+circ(x+35,y-15,38,c)+circ(x+75,y,30,c)+rect(x,y,75,30,c)
svg('l1e-rain',cloud(70,80,'#7f8c99')+cloud(230,70,'#6c7884')+''.join(path(f'M{x} {y} l-10 24','#8fd0f5',5) for x in range(70,360,40) for y in (125,165))+HILL,'#3b4a63')
svg('l1e-clear',circ(315,60,32,'#f7e9a0')+circ(330,50,28,'#101a3a')+''.join(path(f'M{x} {y-9} l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 Z',fill='#fff') for x,y in ((40,40),(95,100),(140,35),(190,85),(245,30),(260,130),(60,150),(160,150),(360,130),(215,165),(110,180),(330,180)))+HILL,'#101a3a')
svg('l1e-cloud',circ(320,55,28,'#f7e9a0')+cloud(30,70,'#8c97a3')+cloud(150,120,'#a3adb8')+cloud(260,75,'#8c97a3')+cloud(40,160,'#77828e')+cloud(260,160,'#77828e')+HILL,'#26345c')
# ---- l1f: galeri dükkânı ----
def lighthouse(x,y,s):return f'<g transform="translate({x} {y}) scale({s})">'+path('M-14 40 L-9 -30 H9 L14 40 Z',fill='#fff')+rect(-11,-5,22,14,'#c0392b')+rect(-8,-44,16,14,'#f2c94c')+path('M-12 -44 L0 -56 L12 -44 Z',fill='#c0392b')+path('M-30 40 H30','#555',6)+'</g>'
def card(x,y,a,c):return f'<g transform="rotate({a} {x+60} {y+40})">'+rect(x,y,120,82,'#fff',4,'stroke="#999" stroke-width="3"')+rect(x+8,y+8,104,66,c,2)+circ(x+85,y+28,11,'#ffd34d')+path(f'M{x+8} {y+74} l35 -30 30 22 20 -14 19 22 Z',fill='#4f9a4a')+'</g>'
svg('l1f-postcards',FLOOR+card(60,75,-18,'#9fd3f0')+card(215,80,16,'#f4b183')+card(140,105,-2,'#bfe3f7'),'#f3ebdd')
svg('l1f-poster',rect(105,12,190,236,'#fff',4,'stroke="#999" stroke-width="4"')+rect(118,25,164,210,'#5aa9d6')+rect(118,185,164,50,'#2f7fc1')+path('M140 210 Q200 165 260 210 Z',fill='#8d8d8d')+lighthouse(200,135,1.4)+''.join(circ(x,y,7,'#d9452b') for x,y in ((110,17),(290,17))),'#e8dccb')
svg('l1f-mug',FLOOR+path('M262 105 q70 0 55 50 q-10 35 -60 30','#2f6690',18)+rect(130,80,140,145,'#2f6690',16)+ell(200,83,70,14,'#1d4563')+lighthouse(200,160,.8)+path('M175 55 q-10 -16 0 -30 M215 55 q-10 -16 0 -30','#aaa',5),'#f3ebdd')
# ---- l1g: kostüm parçaları ----
svg('l1g-hat',FLOOR+ell(200,170,150,36,'#d9a95b')+path('M125 165 Q125 60 200 60 Q275 60 275 165 Q200 190 125 165 Z','#a9772f',4,'#e6bd73')+path('M128 140 Q200 165 272 140','#7a2230',18),'#f3ebdd')
def glove(x,flip):
    g=''.join(rect(x+i*24,60+(0 if i in(1,2) else 16),21,90,'#4f9a4a',10) for i in range(4))+rect(x,115,93,80,'#4f9a4a',18)+rect(x+6,185,81,35,'#2e6b34',6)
    g+=path(f'M{x+5} 150 L{x-28} 112','#4f9a4a',24)
    return f'<g transform="translate({2*x+93} 0) scale(-1 1)">{g}</g>' if flip else g
svg('l1g-gloves',FLOOR+glove(78,False)+glove(232,True),'#f3ebdd')
svg('l1g-scarf',FLOOR+path('M110 60 Q200 130 290 60','#c0392b',38)+path('M170 95 L150 215','#c0392b',38)+path('M235 92 L252 190','#a93226',38)+''.join(path(f'M{x} {y} l-3 20','#c0392b',5) for x,y in ((136,228),(148,230),(160,232)))+''.join(path(f'M{x} {y} l3 20','#a93226',5) for x,y in ((243,208),(255,206),(267,204)))+path('M145 165 l36 7 M242 135 l34 -6','#f2c94c',8),'#f3ebdd')
# ---- l1h: resim sergisi ----
def frame(inner):return rect(70,25,260,200,'#8d5a3b',6)+rect(86,41,228,168,'#dff0fa')+inner
svg('l1h-boat',frame(rect(86,150,228,59,'#3f9fd4')+path('M135 145 H265 L240 180 H160 Z',fill='#c0392b')+path('M200 145 V60','#555',5)+path('M205 65 L255 135 H205 Z',fill='#fff')+path('M195 80 L155 135 H195 Z',fill='#f2c94c')),'#e8dccb')
svg('l1h-tree',frame(rect(86,175,228,34,'#8fc46a')+rect(188,130,24,55,'#6f5338')+''.join(circ(x,y,34,'#3e8e4f') for x,y in ((165,115),(235,115),(200,85),(200,130)))+''.join(circ(x,y,6,'#e23b3b') for x,y in ((160,110),(215,80),(235,125),(195,135)))),'#e8dccb')
svg('l1h-dog',frame(ell(200,175,55,42,'#c98b4a')+circ(200,110,45,'#d99f5c')+ell(152,110,18,38,'#8d5a3b')+ell(248,110,18,38,'#8d5a3b')+circ(183,100,6,'#222')+circ(217,100,6,'#222')+ell(200,122,13,9,'#222')+path('M186 138 q14 12 28 0','#222',4)),'#e8dccb')
# ---- Konuşma Part 2: sinema ve ev ----
heads=''.join(rect(x-30,y+10,60,60,'#8e2a3a',14)+circ(x,y,20,c) for x,y,c in ((70,195,'#3a2a1d'),(150,200,'#c8862f'),(235,195,'#1f1610'),(325,200,'#7a4a24')))
svg('p2-cinema',rect(45,20,310,135,'#dff0fa',4)+rect(45,110,310,45,'#8fc46a')+circ(290,55,18,'#ffd34d')+path('M70 155 L150 65 L230 155 Z',fill='#7f8c99')+heads,'#1c1a2e')
svg('p2-sofa',FLOOR+win(30,25,85,65)+rect(300,70,88,62,'#222',5)+rect(306,76,76,50,'#5aa9d6')+path('M335 90 l20 11 -20 11 Z',fill='#fff')+rect(315,132,58,68,'#8d5a3b',4)+rect(45,120,215,80,'#2f6690',18)+person(105,95,skin='b',hair='short',top='#e8743b',arms='right')+person(195,95,skin='c',hair='long',hc='#1f1610',top='#5fb38a',arms='left')+rect(45,180,215,45,'#24506e',12)+table(240,195,100)+path('M265 175 h50 l-8 20 h-34 Z',fill='#c0392b')+''.join(circ(x,174,8,'#ffe9a0') for x in (275,289,303)),'#f3ebdd')
# ---- Konuşma Part 3: 70. yaş günü ----
old=dict(hair='bun',hc='#bbb')
svg('p3-meal',FLOOR+person(200,62,skin='a',top='#7b5ea7',**old)+person(90,70,skin='b',hair='short',top='#4a7bd1',arms='right')+person(310,70,skin='b',hair='long',hc='#7a4a24',top='#5fb38a',arms='left')+table(40,152,320)+''.join(ell(x,150,30,8,'#fff') for x in (100,200,300))+ell(100,145,18,7,'#e8743b')+rect(180,128,40,20,'#f4b6c2',4)+path('M200 128 v-14','#f2c94c',5)+ell(300,145,18,7,'#5dbb63'),'#f3ebdd')
svg('p3-video',FLOOR+rect(175,40,190,135,'#3b3f45',8)+rect(185,50,170,115,'#bfe3f7')+person(235,80,s=.8,skin='a',top='#7b5ea7',**old)+person(305,95,s=.65,skin='b',hair='curly',top='#e8743b')+rect(40,100,90,62,'#333',8)+path('M130 118 L165 100 V162 L130 145 Z',fill='#555')+circ(65,88,18,'#555')+circ(105,88,18,'#555')+path('M85 162 L60 225 M85 162 L110 225','#555',7),'#f3ebdd')
svg('p3-portrait',FLOOR+path('M135 40 L100 235 M265 40 L300 235','#8d5a3b',9)+rect(115,30,170,170,'#fff',4,'stroke="#8d5a3b" stroke-width="7"')+person(200,60,s=1.4,skin='a',top='#7b5ea7',**old)+circ(330,190,28,'#d9a95b')+''.join(circ(x,y,6,c) for x,y,c in ((320,180,'#e23b3b'),(338,182,'#4a7bd1'),(328,200,'#5dbb63'))),'#f3ebdd')
svg('p3-concert',rect(0,180,400,80,'#6f4a3a')+''.join(path(f'M{x} 0 L{x-55} 180 H{x+55} Z',fill=c) for x,c in ((80,'#5b3f7a'),(200,'#7a5a2a'),(320,'#2a5a6a')))+person(80,85,skin='b',hair='short',top='#e8743b',arms='forward')+person(200,75,skin='d',hair='curly',hc='#1f1610',top='#f4f1e8',arms='up')+person(320,85,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='forward')+ell(80,150,20,26,'#a5521f')+path('M80 135 L120 100','#3a2416',6)+circ(320,155,24,'#fff','stroke="#c0392b" stroke-width="7"')+''.join(circ(x,235,16,'#111') for x in range(30,400,55)),'#241f3a')
svg('p3-picnic',GROUND+circ(345,40,22,'#ffd34d')+rect(55,90,22,120,'#6f5338')+circ(66,75,48,'#4f9a4a')+path('M95 195 H330 L370 248 H70 Z','#c0392b',3,'#e86b5a')+path('M160 195 L150 248 M235 195 L245 248 M82 220 H350','#fff',5)+path('M150 165 q30 -45 60 0','#8d5a3b',7)+rect(145,165,70,45,'#c98b4a',6)+ell(265,212,30,9,'#fff')+circ(258,205,9,'#e23b3b')+circ(275,207,9,'#f28c38')+rect(305,180,16,35,'#5aa9d6',4),'#cfe9f6')
print('s6 img tamam')
