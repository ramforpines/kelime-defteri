#!/usr/bin/env python3
"""B1 Sınav 7 · Listening Part 1 resimli şıklar ve Speaking Part 2/3 çizimleri, yazısız. Çıktı: ../../img/pet/s7-{l1,p2,p3}*.svg
Kullanım: python3 gen_pet_x7.py"""
import os, math, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win, laptop
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'s7-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def oval(x,y,rx,ry,c,extra=''):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def path(d,stroke='none',w=0,fill='none'):return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def poly(d,c):return path(d,fill=c)
FLOOR=rect(0,200,400,60,'#d8c3a5')
GRASS=rect(0,200,400,60,'#8fc46a')
SUN=circ(345,40,22,'#ffd34d')
SKY='#cfe9f6'
# ---- l1a: seramik ----
svg('l1a-mug',FLOOR+rect(135,85,100,125,'#c96f4a',14)+path('M235 115 q55 0 45 40 q-6 28 -45 26','#c96f4a',16)+oval(185,87,50,11,'#8a4630'),'#f3ebdd')
svg('l1a-bowl',FLOOR+path('M90 115 Q100 210 200 210 Q300 210 310 115 Z',fill='#c96f4a')+oval(200,115,110,24,'#8a4630')+path('M115 150 q85 30 170 0','#f2c94c',8),'#f3ebdd')
svg('l1a-plate',FLOOR+oval(200,155,145,62,'#c96f4a')+oval(200,150,105,42,'#e08b63')+oval(200,150,60,23,'#c96f4a'),'#f3ebdd')
# ---- l1b: kaleye ulaşım ----
CASTLE=rect(265,55,100,70,'#b9b2a6')+''.join(rect(x,35,22,35,'#a39c90') for x in (265,304,343))+rect(303,90,24,35,'#5a4a3a',10)
HILL=path('M150 260 Q300 40 400 130 V260 Z',fill='#8fc46a')
svg('l1b-cable',HILL+CASTLE+path('M10 225 L290 85','#444',4)+path('M135 162 v28','#444',5)+rect(95,188,82,56,'#d9452b',12)+rect(105,196,26,22,'#bfe3f7',3)+rect(140,196,26,22,'#bfe3f7',3),SKY)
svg('l1b-train',HILL+CASTLE+path('M0 232 H230','#555',5)+''.join(path(f'M{x} 228 v14','#6f5338',5) for x in range(10,240,28))+rect(30,160,90,55,'#2f6690',8)+rect(125,175,80,40,'#e8743b',6)+''.join(rect(x,170,22,20,'#bfe3f7',3) for x in (40,70))+''.join(rect(x,182,20,16,'#bfe3f7',3) for x in (137,170))+rect(98,135,14,26,'#333')+''.join(circ(x,220,11,'#222') for x in (48,100,145,188)),SKY)
svg('l1b-walk',HILL+CASTLE+path('M70 260 Q200 220 205 180 T300 128','#e7d3a7',26)+person(105,100,skin='b',hair='cap',hc='#2f6690',top='#e8743b',legs='#3b4a63')+rect(70,148,22,36,'#5a4a8a',8),SKY)
# ---- l1c: sanat malzemeleri ----
svg('l1c-paper',FLOOR+''.join(rect(110+d,45+d,150,170,'#fff',4,'stroke="#999" stroke-width="3"') for d in (24,12,0)),'#dfe8f0')
def brush(x,c):return rect(x,95,14,120,'#b7793f',6)+rect(x-3,72,20,28,'#b9c2cc',3)+path(f'M{x-2} 72 Q{x+7} 20 {x+16} 72 Z',fill=c)
svg('l1c-brushes',FLOOR+brush(140,'#d9452b')+brush(193,'#2f6fd1')+brush(246,'#3e9962'),'#f3ebdd')
def tube(x,c):return path(f'M{x} 70 H{x+56} L{x+46} 190 H{x+10} Z','#888',3,'#e9ecef')+rect(x,58,56,14,'#9aa3ad',3)+rect(x+12,190,32,22,c,4)+rect(x+8,105,40,45,c,4)
svg('l1c-paint',FLOOR+tube(90,'#d9452b')+tube(172,'#f2c94c')+tube(254,'#2f6fd1'),'#eef2f6')
# ---- l1d: cumartesi planı ----
def note(x,y,c='#222'):return oval(x,y,11,8,c)+path(f'M{x+10} {y} v-36 q14 4 14 18',c,4)
svg('l1d-concert',rect(0,200,400,60,'#4a3b5c')+rect(40,180,320,35,'#8a5a48')+person(160,88,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='forward')+path('M188 150 V110','#333',5)+circ(188,105,9,'#333')+person(260,88,skin='a',hair='short',top='#4a7bd1',arms='forward')+oval(262,160,26,32,'#c98b4a')+circ(262,160,9,'#4a2f1a')+path('M262 135 L295 90','#6f4a2a',7)+note(70,80,'#f2c94c')+note(110,55,'#f2c94c')+note(330,70,'#f2c94c'),'#2b2540')
svg('l1d-museum',rect(0,215,400,45,'#c9c2b5')+poly('M60 80 L200 20 L340 80 Z','#9c8f7c')+rect(70,80,260,16,'#b9ad99')+''.join(rect(x,96,22,105,'#e6dfd1') for x in (85,140,238,293))+rect(182,140,36,61,'#6f4a3a')+rect(60,200,280,16,'#b9ad99')+circ(200,57,14,'#e8743b')+oval(200,57,26,7,'none','stroke="#fff" stroke-width="3"'),SKY)
svg('l1d-puppet',rect(70,40,260,220,'#8e2a3a',8)+rect(100,70,200,110,'#2b2540')+path('M100 70 q35 40 0 110 Z',fill='#d9452b')+path('M300 70 q-35 40 0 110 Z',fill='#d9452b')+''.join(circ(x,125,24,c)+circ(x-8,120,3,'#222')+circ(x+8,120,3,'#222')+path(f'M{x-9} 134 q9 8 18 0','#222',3)+poly(f'M{x-30} 180 L{x} 146 L{x+30} 180 Z',t) for x,c,t in ((160,'#f0c9a0','#5fb38a'),(240,'#e0ac7e','#f2b134')))+poly('M136 108 L160 74 L184 108 Z','#4a7bd1')+rect(85,180,230,16,'#6f4a2a'),'#f3ebdd')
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
clock('l1e-0715',7,15);clock('l1e-0730',7,30);clock('l1e-0745',7,45)
# ---- l1f: kitap kapakları ----
def book(name,cover,art):svg(name,FLOOR+rect(112,18,184,226,'#00000033',8)+rect(104,12,184,226,cover,8)+rect(104,12,20,226,'#00000040',4)+rect(140,34,130,180,'#cfe9f6',4)+art,'#f3ebdd')
book('l1f-sea','#2f6690',rect(140,150,130,64,'#2f7fc1')+path('M145 172 q15 -12 30 0 t30 0 t30 0 t30 0','#fff',4)+poly('M170 142 H245 L230 160 H185 Z','#8d5a3b')+path('M206 142 V62','#444',4)+poly('M210 66 L250 134 H210 Z','#fff')+poly('M202 80 L172 134 H202 Z','#e8743b'))
book('l1f-mountain','#3e7a4a',poly('M140 214 L192 80 L232 214 Z','#7f8c99')+poly('M180 214 L232 108 L270 186 V214 Z','#5f6c79')+poly('M192 80 L177 118 L190 110 L200 122 L208 108 Z','#fff')+circ(244,62,16,'#ffd34d')+rect(140,200,130,14,'#4f9a4a'))
book('l1f-castle','#8e2a3a',rect(160,120,90,94,'#b9b2a6')+''.join(rect(x,90,24,124,'#a39c90')+poly(f'M{x-4} 92 L{x+12} 58 L{x+28} 92 Z','#d9452b') for x in (146,238))+rect(190,170,30,44,'#5a4a3a',14)+''.join(rect(x,108,12,14,'#a39c90') for x in (176,199,222)))
# ---- l1g: biletin yeri ----
def ticket(x,y,a=0):return f'<g transform="rotate({a} {x} {y})">'+rect(x-34,y-18,68,36,'#f2c94c',4,'stroke="#a77b12" stroke-width="3"')+path(f'M{x+12} {y-16} v32','#a77b12',3).replace('stroke-linecap','stroke-dasharray="4 5" stroke-linecap')+'</g>'
svg('l1g-bag',FLOOR+path('M150 95 q0 -55 50 -55 q50 0 50 55','#7a2230',12)+ticket(215,92,-18)+rect(105,95,190,130,'#b0473a',24)+rect(140,150,120,52,'#8e2a3a',12)+path('M145 165 h110','#f2c94c',4),'#f3ebdd')
svg('l1g-book',FLOOR+path('M200 80 Q140 55 55 75 V205 Q140 185 200 212 Q260 185 345 205 V75 Q260 55 200 80 Z','#27457d',6,'#fff')+path('M200 80 V212','#27457d',4)+''.join(path(f'M{x} {y} q30 -6 80 4','#aab',4) for x in (78,) for y in (108,132,156,180))+ticket(262,130,70),'#f3ebdd')
svg('l1g-fridge',rect(0,225,400,35,'#d8c3a5')+rect(125,12,150,224,'#e9ecef',12,'stroke="#8a94a0" stroke-width="4"')+path('M125 90 H275','#8a94a0',4)+path('M145 45 v28 M145 110 v50','#8a94a0',8)+ticket(215,140,-8)+circ(215,120,8,'#d9452b')+rect(185,35,28,24,'#5aa9d6',3),'#f3ebdd')
# ---- l1h: müze dükkânı ----
ART=lambda x,y,w,h:rect(x,y,w,h,'#bfe3f7')+circ(x+w*0.75,y+h*0.25,h*0.11,'#ffd34d')+poly(f'M{x} {y+h} L{x+w*0.35} {y+h*0.35} L{x+w*0.6} {y+h*0.75} L{x+w*0.75} {y+h*0.55} L{x+w} {y+h} Z','#3e9962')
svg('l1h-poster',FLOOR+rect(120,10,160,236,'#fff',2,'stroke="#999" stroke-width="3"')+ART(132,24,136,180)+path('M150 222 h100','#555',7)+circ(126,16,6,'#d9452b')+circ(274,16,6,'#d9452b'),'#f3ebdd')
svg('l1h-postcard',FLOOR+'<g transform="rotate(-6 200 130)">'+rect(70,55,260,160,'#fff',6,'stroke="#999" stroke-width="3"')+ART(82,67,140,136)+path('M248 135 h64 M248 160 h64 M248 185 h50','#777',4)+rect(280,68,36,40,'#d9452b',3,'stroke="#fff" stroke-width="3"')+'</g>','#f3ebdd')
svg('l1h-keyring',circ(150,80,48,'none','stroke="#8a94a0" stroke-width="13"')+''.join(circ(x,y,11,'none','stroke="#8a94a0" stroke-width="6"') for x,y in ((187,115),(201,128)))+rect(195,130,100,100,'#e8743b',22)+circ(214,147,8,'#eaf1f5')+ART(214,165,62,48))
# ---- Konuşma Part 2: açık havada boş zaman ----
svg('p2-read',GRASS+SUN+rect(95,90,34,125,'#6f5338')+circ(112,75,62,'#4f9a4a')+circ(65,100,38,'#5aa856')+circ(165,95,42,'#5aa856')+person(195,128,skin='b',hair='long',hc='#7a4a24',top='#e5649a',arms='hold')+path('M165 220 q55 -18 100 6','#3b4a63',17)+path('M195 200 q-20 -8 -36 0 v-28 q16 -8 36 0 q20 -8 36 0 v28 q-16 -8 -36 0 Z','#27457d',4,'#fff'),SKY)
svg('p2-street',rect(0,200,400,60,'#c9c2b5')+''.join(rect(x,50,80,150,c)+''.join(rect(x+d,y,20,26,'#bfe3f7',3) for d in (12,48) for y in (68,112)) for x,c in ((0,'#d9a47a'),(84,'#e2c08d'),(168,'#c9806a')))+person(95,95,skin='c',hair='curly',hc='#1f1610',top='#d9452b',legs='#222',arms='up')+''.join(circ(x,y,10,c) for x,y,c in ((55,72,'#f2c94c'),(95,42,'#4a7bd1'),(137,72,'#5dbb63')))+person(240,110,s=.85,skin='a',hair='short',top='#4a7bd1',legs='#3b4a63')+person(300,110,s=.85,skin='d',hair='bun',hc='#1f1610',top='#5fb38a',legs='#3b4a63')+person(355,148,s=.6,skin='b',hair='short',top='#f2b134',legs='#3b4a63',arms='up'),SKY)
# ---- Konuşma Part 3: emeklilikte yeni uğraşlar ----
OLD='#c9ccd1'
svg('p3-paint',FLOOR+path('M250 70 L215 235 M250 70 L300 235','#6f5338',8)+rect(205,55,100,90,'#fff',3,'stroke="#999" stroke-width="3"')+ART(213,63,84,74)+person(120,75,skin='b',hair='bald',hc=OLD,top='#5fb38a',legs='#3b4a63',arms='right',apron=True)+path('M168 134 l38 -24','#8d5a3b',6),'#f3ebdd')
svg('p3-computer',FLOOR+win(150,20,100,66)+person(130,66,skin='b',hair='bald',hc=OLD,top='#7a8899',arms='forward')+person(285,56,skin='c',hair='long',hc='#1f1610',top='#e8743b',arms='left')+table(50,156,310)+laptop(160,122),'#f3ebdd')
board=rect(155,138,90,16,'#e7d3a7')+''.join(rect(155+i*15,138,15,8,'#5a4a3a') for i in range(0,6,2))+''.join(circ(x,126,6,c)+rect(x-4,128,8,12,c) for x,c in ((168,'#222'),(192,'#fff'),(222,'#222')))
svg('p3-chess',FLOOR+person(105,64,skin='a',hair='short',hc=OLD,top='#4a7bd1',arms='forward')+person(295,64,skin='d',hair='bun',hc=OLD,top='#e5649a',arms='forward')+table(60,154,280)+board,'#dfe8f0')
flowers=''.join(path(f'M{x} 225 v-30','#3e7a4a',5)+circ(x,190,11,c)+circ(x,190,4,'#ffd34d') for x,c in ((205,'#d9452b'),(245,'#e5649a'),(285,'#f28c38'),(325,'#8a5ad1')))
svg('p3-garden',GRASS+SUN+rect(185,222,170,22,'#8d5a3b',6)+flowers+person(110,100,skin='b',hair='cap',hc='#6a8d73',top='#f2b134',legs='#3b4a63',arms='right')+rect(150,178,22,20,'#9aa3ad',3),SKY)
svg('p3-walk',path('M0 190 Q100 90 210 170 Q300 80 400 160 V260 H0 Z',fill='#8fc46a')+SUN+path('M0 245 Q200 205 400 235','#e7d3a7',24)+''.join(rect(x-36,y+48,20,38,b,8)+person(x,y,skin=k,hair=h,hc=c,top=t,legs='#3b4a63',arms='right') for x,y,k,h,c,t,b in ((90,100,'b','bald',OLD,'#d9452b','#5a4a8a'),(200,96,'c','bun',OLD,'#4a7bd1','#2f6690'),(310,100,'a','cap','#5a4a3a','#f2b134','#7a2230'))),SKY)
print('s7 img tamam')
