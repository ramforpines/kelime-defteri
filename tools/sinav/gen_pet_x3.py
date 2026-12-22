#!/usr/bin/env python3
"""B1 Sınav 3 · Listening Part 1 resimli şıklar ve Speaking Part 2/3 çizimleri, yazısız. Çıktı: ../../img/pet/g3-{l1,p2,p3}*.svg
Kullanım: python3 gen_pet_x3.py"""
import os, math, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'g3-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d,stroke='none',w=0,fill='none'):return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
FLOOR=rect(0,200,400,60,'#d8c3a5');GROUND=rect(0,200,400,60,'#8fc46a');ROAD=rect(0,200,400,60,'#8a8d93')
SUN=circ(345,42,22,'#ffd34d');WARM='#f3ebdd';SKY='#cfe9f6'
def tree(x,y):return rect(x-6,y,12,80,'#6f5338')+circ(x,y,34,'#4f9a4a')
def wheel(x,y,r=17):return circ(x,y,r,'#222')+circ(x,y,r//3,'#bbb')
def bike(y=165):return ''.join(circ(x,y,46,'none','stroke="#222" stroke-width="8"')+circ(x,y,6,'#222') for x in (110,290))+path(f'M110 {y} L165 {y-60} H255 L200 {y} Z M165 {y-60} L200 {y} M255 {y-60} L290 {y} M255 {y-60} L245 {y-93} h28 M165 {y-60} L157 {y-80} M140 {y-83} h36','#2f6fd1',8)+circ(200,y,13,'#555')
def walker(x,y,top='#e8743b',skin='#e0ac7e'):   # yürüyen/koşan kişi: (x,y) baş merkezi
    return (path(f'M{x} {y+55} l-28 40 l-18 30 M{x} {y+55} l26 34 l4 38','#3b4a63',14)+path(f'M{x+4} {y+20} L{x} {y+58}',top,30)
            +path(f'M{x} {y+26} l-28 20 l-4 20 M{x+6} {y+26} l24 18 l18 -8',skin,9)+circ(x+8,y,18,skin)+path(f'M{x-10} {y-4} q16 -26 36 -2',fill='#3a2a1d'))
def phone(x,y,s=1):return f'<g transform="translate({x},{y}) scale({s})">'+rect(0,0,80,140,'#2b2f36',12)+rect(7,12,66,108,'#9fd3f0',4)+circ(40,130,5,'#999')+'</g>'
def stroll(x,y,top,skin='#e0ac7e'):   # yavaş yürüyen kişi: dik gövde, küçük adım
    return (path(f'M{x} {y+55} l-12 38 l-4 34 M{x} {y+55} l14 36 l6 36','#3b4a63',14)+path(f'M{x} {y+20} V{y+58}',top,30)
            +path(f'M{x-8} {y+26} l-10 28 l-2 22 M{x+8} {y+26} l10 28 l6 20',skin,9)+circ(x+2,y,18,skin)+path(f'M{x-16} {y-4} q16 -26 36 -2',fill='#3a2a1d'))
# ---- l1a: sabah ilk iş ----
svg('l1a-water',FLOOR+path('M145 55 L160 205 Q200 215 240 205 L255 55 Z','#8aa9bb',5,'#fff')+path('M152 100 L162 200 Q200 208 238 200 L248 100 Z',fill='#56ccf2')+path('M175 115 l6 70','#fff',7),WARM)
svg('l1a-phone',rect(0,190,400,70,'#7a8fb8')+rect(25,150,120,55,'#fff',20)+phone(160,45,1.2)+path('M150 215 q20 -50 45 -40 M270 215 q-10 -50 -25 -55','#e0ac7e',18)+circ(340,40,20,'#ffd34d'),WARM)
svg('l1a-exercise',FLOOR+rect(70,215,260,14,'#8e5bb5',6)+path('M200 140 L165 215 M200 140 L235 215','#3b4a63',16)+path('M200 85 V142','#5fb38a',34)+path('M200 90 L135 40 M200 90 L265 40','#e0ac7e',11)+circ(200,58,20,'#e0ac7e')+path('M180 52 q20 -28 40 0',fill='#3a2a1d'),WARM)
# ---- l1b: ödev yeri ----
svg('l1b-bedroom',FLOOR+rect(30,95,18,120,'#6f4a2a')+rect(45,150,200,45,'#4a7bd1',8)+rect(55,132,60,30,'#fff',10)+rect(45,190,200,18,'#8d5a3b')+rect(280,140,100,12,'#8d5a3b')+rect(290,152,10,60,'#6f5338')+rect(362,152,10,60,'#6f5338')+path('M350 140 V100 l-20 -15','#444',5)+path('M315 75 l30 0 l-6 28 Z',fill='#f2c94c')+rect(295,128,32,12,'#d9452b')+win(150,25,90,60),WARM)
svg('l1b-cafe',FLOOR+rect(30,20,340,28,'#c0392b')+''.join(path(f'M{x} 48 a21 18 0 0 0 42 0',fill='#fff' if i%2 else '#c0392b') for i,x in enumerate(range(31,360,42)))+rect(110,140,180,14,'#8d6e4c',6)+rect(192,154,16,70,'#555')+rect(165,224,70,8,'#555')+path('M145 100 h50 v28 q-25 22 -50 0 Z M195 106 q22 4 0 22','#6f4a2a',5,'#fff')+path('M160 90 q-8 -12 0 -22 M178 90 q-8 -12 0 -22','#999',4)+rect(225,126,48,14,'#2f6690')+path('M230 126 h38','#fff',2),WARM)
svg('l1b-library',FLOOR+''.join(rect(25,y+52,350,9,'#6f4a2a')+''.join(rect(32+i*21,y+(i*7)%13,17,52-(i*7)%13,['#c0392b','#2f6fd1','#5fb38a','#f2b134','#8e5bb5'][(i+y)%5]) for i in range(16)) for y in (18,82,146)),WARM)
# ---- l1c: evdeki iş ----
svg('l1c-cat',FLOOR+path('M110 205 Q95 120 150 115 Q190 115 185 205 Z',fill='#8a8f98')+circ(150,95,38,'#8a8f98')+path('M118 75 l-4 -38 l30 22 Z M182 75 l4 -38 l-30 22 Z',fill='#8a8f98')+circ(137,92,5,'#222')+circ(163,92,5,'#222')+path('M145 107 q5 5 10 0 M120 105 l-30 -4 M180 105 l30 -4','#222',3)+path('M112 200 Q60 195 65 150','#8a8f98',14)+path('M235 175 h110 l-12 35 h-86 Z',fill='#d9452b')+''.join(circ(x,y,8,'#8d5a3b') for x,y in ((255,172),(272,166),(290,172),(308,165),(324,172))),WARM)
svg('l1c-rubbish',FLOOR+path('M150 95 Q95 160 125 215 Q200 232 275 215 Q305 160 250 95 Q200 110 150 95 Z',fill='#33373d')+path('M165 92 L150 50 L188 80 L200 45 L212 80 L250 50 L235 92 Z',fill='#33373d')+path('M160 93 q40 14 80 0','#f2c94c',8)+path('M160 130 q-20 35 -5 65','#666',7),WARM)
svg('l1c-plants',FLOOR+path('M230 170 h100 l-15 55 h-70 Z',fill='#b5603a')+path('M280 170 V100','#3e7d3a',8)+''.join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="14" fill="#4f9a4a" transform="rotate({a} {x} {y})"/>' for x,y,a in ((255,140,25),(306,128,-25),(262,103,35),(298,92,-35)))+rect(70,55,95,75,'#2f6690',12)+path('M162 75 L225 100','#2f6690',16)+path('M75 65 q-35 25 0 55','#2f6690',10)+''.join(circ(x,y,5,'#56ccf2') for x,y in ((232,115),(240,132),(250,118),(228,138))),WARM)
# ---- l1d: öğle yemeği ----
PLATE='<ellipse cx="200" cy="190" rx="150" ry="32" fill="#fff" stroke="#bbb" stroke-width="4"/>'
svg('l1d-sandwich',FLOOR+PLATE+path('M95 180 L200 55 L305 180 Z','#c98b4a',12,'#f3d9a4')+path('M98 186 q20 12 40 0 q20 12 40 0 q20 12 40 0 q20 12 40 0 q20 12 40 0','#5dbb63',10)+path('M100 200 H300','#e23b3b',9)+path('M98 212 H302','#c98b4a',14),WARM)
svg('l1d-soup',FLOOR+path('M85 125 H315 Q310 215 200 218 Q90 215 85 125 Z',fill='#2f6690')+'<ellipse cx="200" cy="125" rx="115" ry="24" fill="#e8743b" stroke="#fff" stroke-width="6"/>'+path('M160 92 q-16 -22 0 -40 q14 -16 0 -30 M200 92 q-16 -22 0 -40 q14 -16 0 -30 M240 92 q-16 -22 0 -40 q14 -16 0 -30','#aaa',6)+path('M300 120 l60 -55','#999',11),WARM)
svg('l1d-salad',FLOOR+path('M80 135 H320 Q305 222 200 222 Q95 222 80 135 Z','#8aa9bb',5,'#fff')+''.join(circ(x,y,r,c) for x,y,r,c in ((115,125,30,'#5dbb63'),(155,108,32,'#7ccf5a'),(205,115,34,'#4f9a4a'),(255,105,32,'#7ccf5a'),(292,128,28,'#5dbb63'),(140,130,16,'#e23b3b'),(235,128,17,'#e23b3b'),(185,95,15,'#f28c38'),(270,95,12,'#e23b3b')))+rect(84,133,232,8,'#8aa9bb'),WARM)
# ---- l1e: saatler ----
def clock(name,h,m):
    cx,cy=200,130
    s=circ(cx,cy,108,'#fff','stroke="#333" stroke-width="8"')
    for i in range(12):
        a=math.radians(i*30);r=82 if i%3==0 else 90
        s+=path(f'M{cx+r*math.sin(a):.1f} {cy-r*math.cos(a):.1f} L{cx+98*math.sin(a):.1f} {cy-98*math.cos(a):.1f}','#333',6 if i%3==0 else 3)
    ha=math.radians((h%12)*30+m*0.5);ma=math.radians(m*6)
    s+=path(f'M{cx} {cy} L{cx+52*math.sin(ha):.1f} {cy-52*math.cos(ha):.1f}','#222',11)+path(f'M{cx} {cy} L{cx+86*math.sin(ma):.1f} {cy-86*math.cos(ma):.1f}','#c0392b',6)+circ(cx,cy,8,'#222')
    svg(name,s)
clock('l1e-715',7,15);clock('l1e-730',7,30);clock('l1e-745',7,45)
# ---- l1f: kaybolan eşya ----
svg('l1f-glasses',FLOOR+''.join(circ(x,135,52,'#bfe3f7','stroke="#222" stroke-width="10"') for x in (130,270))+path('M182 128 q18 -18 36 0 M80 122 L40 85 M320 122 L360 85','#222',10)+path('M105 120 q10 -15 28 -15 M245 120 q10 -15 28 -15','#fff',6),WARM)
svg('l1f-keys',FLOOR+circ(130,110,48,'none','stroke="#888" stroke-width="12"')+path('M170 135 L310 185 M270 171 l-9 26 M298 181 l-9 26','#d4a017',18)+path('M160 80 L300 55 M268 61 l5 27 M295 56 l5 27','#9aa3ad',16),WARM)
svg('l1f-wallet',FLOOR+rect(120,50,100,80,'#5dbb63',4)+rect(160,62,100,70,'#9fd3f0',4)+rect(80,90,240,125,'#7a4a24',16)+path('M80 120 H320','#5e3719',4)+rect(245,135,85,45,'#8d5a3b',10)+circ(272,158,9,'#d4a017'),WARM)
# ---- l1g: okula gidiş ----
svg('l1g-tram',rect(0,200,400,60,'#b8a98f')+path('M0 228 H400','#555',6)+path('M0 25 H400','#444',3)+path('M175 70 L200 45 L175 27 M225 70 L200 45','#444',5)+rect(50,70,300,130,'#2e8b7a',26)+''.join(rect(x,92,52,52,'#bfe3f7',6) for x in (70,135,265))+rect(203,92,46,98,'#bfe3f7',5)+path('M226 92 v98','#1f6456',4)+rect(50,160,153,9,'#f2c94c')+wheel(115,205)+wheel(285,205),SKY)
svg('l1g-walk',ROAD+tree(60,120)+rect(178,98,30,44,'#2f6690',10)+stroll(215,75,'#e8743b')+SUN,SKY)
svg('l1g-bike',ROAD+bike()+SUN,SKY)
# ---- l1h: akşam ne yaptılar ----
def board(x,y):return rect(x,y,130,14,'#2f6690',3)+''.join(rect(x+6+i*15,y+3,11,8,'#fff' if i%2 else '#f2c94c') for i in range(8))+circ(x+35,y-6,7,'#e23b3b')+circ(x+90,y-6,7,'#5dbb63')+rect(x+56,y-18,18,18,'#fff',3,'stroke="#222" stroke-width="2"')+circ(x+65,y-9,2.5,'#222')
PLAY=person(80,62,skin='b',hair='short',top='#4a7bd1',arms='right')+person(320,62,skin='a',hair='long',hc='#7a4a24',top='#e8743b',arms='left')+person(200,48,skin='c',hair='bun',hc='#1f1610',top='#5fb38a',arms='forward')+table(40,152,320)+board(135,138)
svg('l1h-game',FLOOR+PLAY,WARM)
svg('l1h-tv',FLOOR+rect(95,30,210,130,'#222',8)+rect(105,40,190,110,'#5aa9d6')+path('M175 70 L232 96 L175 122 Z',fill='#fff')+rect(185,160,30,20,'#444')+rect(140,178,120,10,'#444')+rect(60,190,280,55,'#8e2a3a',18)+circ(150,188,24,'#3a2a1d')+circ(250,188,24,'#c8862f'),'#2b2540')
svg('l1h-walk',GROUND+path('M0 260 Q150 195 400 215 V240 Q200 225 90 260 Z',fill='#d8c3a5')+tree(45,120)+tree(360,125)+stroll(150,80,'#4a7bd1')+stroll(255,80,'#e5649a','#f0c9a0')+circ(70,40,18,'#f4f1e8'),'#f6c99f')
# ---- Konuşma Part 2: sabah koşusu / gece çalışması ----
svg('p2-run',path('M140 175 a60 60 0 0 1 120 0 Z',fill='#ffd34d')+''.join(path(f'M{200+70*math.cos(math.radians(a)):.0f} {175-70*math.sin(math.radians(a)):.0f} L{200+98*math.cos(math.radians(a)):.0f} {175-98*math.sin(math.radians(a)):.0f}','#f2994a',6) for a in range(20,170,28))
 +rect(0,175,400,85,'#8fc46a')+path('M120 260 Q180 190 215 175 Q250 190 320 260 Z',fill='#d8c3a5')+tree(48,100)+tree(352,108)+walker(195,85)+path('M150 130 h-30 M145 155 h-38','#fff',5),'#ffd9b0')
svg('p2-night',win(40,25,120,95,'#1f2a4d')+circ(115,58,17,'#f4f1e8')+circ(124,52,15,'#1f2a4d')+circ(65,50,2.5,'#fff')+circ(80,95,2.5,'#fff')+circ(140,100,2.5,'#fff')+path('M305 90 L235 160 H375 Z',fill='#fff3b0')+rect(0,215,400,45,'#4a3f55')
 +person(200,66,skin='a',hair='long',hc='#7a4a24',top='#5fb38a',arms='forward')+table(60,152,320)+rect(160,140,75,12,'#fff')+path('M197 140 v12','#999',2)+rect(90,138,50,14,'#c0392b')+rect(96,126,44,12,'#2f6fd1')+path('M340 152 V105 L312 82','#222',6)+path('M292 92 L312 68 L335 88 Z',fill='#f2b134'),'#6b6488')
# ---- Konuşma Part 3: telefon yerine yapılabilecekler ----
svg('p3-run',GROUND+SUN+tree(60,120)+walker(210,80,'#d9452b'),SKY)
svg('p3-read',FLOOR+rect(110,70,180,150,'#8e5bb5',30)+person(200,66,skin='b',hair='short',top='#4a7bd1',arms='forward')+rect(95,150,45,75,'#7a4a9e',14)+rect(260,150,45,75,'#7a4a9e',14)+path('M155 135 L200 148 L245 135 V180 L200 195 L155 180 Z','#c0392b',6,'#fff')+path('M200 148 V195','#c0392b',4),WARM)
svg('p3-cook',FLOOR+win(40,25,100,65)+person(200,62,skin='d',hair='curly',hc='#1f1610',top='#e8743b',apron=True,arms='forward')+table(60,152,280)+rect(252,122,60,30,'#9aa3ad',5)+path('M267 112 q-8 -14 0 -26 M297 112 q-8 -14 0 -26','#aaa',4)+circ(100,143,9,'#e23b3b')+circ(120,145,8,'#5dbb63')+circ(140,143,10,'#f28c38')+path('M210 130 L262 118','#8d6e4c',7),WARM)
svg('p3-game',FLOOR+person(110,62,skin='b',hair='short',top='#4a7bd1',arms='right')+person(290,62,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='left')+table(40,152,320)+board(135,138),WARM)
svg('p3-garden',GROUND+SUN+person(130,100,skin='a',hair='cap',hc='#2f6690',top='#5fb38a',legs='#3b4a63',arms='right')+rect(162,172,36,30,'#2f6690',6)+path('M196 180 l30 10','#2f6690',8)+''.join(circ(x,y,4,'#56ccf2') for x,y in ((236,198),(244,208),(230,212)))+rect(215,222,160,18,'#8d5a3b',5)+''.join(path(f'M{x} 222 v-22','#3e7d3a',5)+circ(x,196,11,c) for x,c in ((240,'#e23b3b'),(275,'#f2c94c'),(310,'#e5649a'),(345,'#f28c38'))),SKY)
print('g3 img tamam')
