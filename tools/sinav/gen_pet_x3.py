#!/usr/bin/env python3
"""B1 Sınav 3 · Listening Part 1 resimli şıklar ve Speaking Part 2/3 çizimleri, yazısız. Çıktı: ../../img/pet/s3-{l1,p2,p3}*.svg
Kullanım: python3 gen_pet_x3.py"""
import os, math, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win, laptop
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'s3-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d,stroke='none',w=0,fill='none'):return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
FLOOR=rect(0,200,400,60,'#d8c3a5')
# ---- l1a: atölye ürünleri ----
svg('l1a-robot',FLOOR+path('M200 62 V36','#555',5)+circ(200,32,9,'#d9452b')+rect(155,60,90,62,'#9aa3ad',12)+circ(180,88,11,'#fff')+circ(220,88,11,'#fff')+circ(180,88,5,'#222')+circ(220,88,5,'#222')+path('M180 108 h40','#444',5)
 +rect(148,128,104,62,'#7f8c99',10)+circ(200,158,13,'#f2c94c')+path('M148 140 l-28 28 M252 140 l28 28','#9aa3ad',13)+path('M175 192 v20 M225 192 v20','#555',15))
svg('l1a-lamp',FLOOR+path('M205 70 L262 214 H138 Z',fill='#fff3b0')+rect(150,205,110,12,'#444',6)+path('M205 205 L250 130 L190 72','#555',9)+circ(250,130,8,'#333')+path('M150 62 L196 36 L232 92 L172 108 Z',fill='#e8743b')+circ(200,98,13,'#ffd34d'))
svg('l1a-stand',FLOOR+path('M120 205 H290 L270 185 H140 Z',fill='#8d5a3b')+path('M245 190 L280 80','#8d5a3b',16)+'<g transform="rotate(10 205 120)">'+rect(165,48,82,142,'#2b2f36',12)+rect(172,62,68,110,'#9fd3f0',4)+circ(206,181,4,'#999')+'</g>'+rect(138,180,130,14,'#6f4a2a',5))
# ---- l1b: ulaşım ----
ROAD=rect(0,200,400,60,'#777')+path('M20 232 h40 M110 232 h40 M200 232 h40 M290 232 h40 M370 232 h20','#fff',5)
def wheel(x,y,r=17):return circ(x,y,r,'#222')+circ(x,y,r//3,'#bbb')
svg('l1b-train',rect(0,200,400,60,'#b8a98f')+path('M0 222 H400 M0 240 H400','#555',5)+''.join(path(f'M{x} 214 l-10 34','#6f5338',6) for x in range(30,420,45))
 +path('M50 80 H290 Q350 90 362 175 V196 H50 Z',fill='#c0392b')+''.join(rect(x,100,44,36,'#bfe3f7',5) for x in (70,128,186,244))+path('M302 102 q30 8 38 40 h-38 Z',fill='#bfe3f7')+rect(50,160,310,8,'#f2c94c')+wheel(100,203)+wheel(150,203)+wheel(270,203)+wheel(320,203))
svg('l1b-bus',ROAD+rect(55,62,290,132,'#f2b134',18)+''.join(rect(x,82,48,44,'#bfe3f7',5) for x in (72,128,184,240))+rect(298,82,32,100,'#bfe3f7',5)+path('M314 82 v100','#555',3)+rect(55,142,238,9,'#c0392b')+wheel(115,196,24)+wheel(275,196,24)+circ(340,170,6,'#fff'))
svg('l1b-bike',ROAD+''.join(circ(x,165,46,'none','stroke="#222" stroke-width="8"')+circ(x,165,6,'#222') for x in (110,290))+path('M110 165 L165 105 H255 L200 165 Z M165 105 L200 165 M255 105 L290 165 M255 105 L245 72 h28 M165 105 L157 85 M140 82 h36','#2f6fd1',8)+circ(200,165,13,'#555'))
# ---- l1d: pazar etkinliği ----
svg('l1d-cycle',circ(345,42,22,'#ffd34d')+path('M0 260 V170 Q100 130 200 175 T400 160 V260 Z',fill='#8fc46a')+path('M230 205 q55 -30 140 -8 q-40 34 -140 8',fill='#5aa9d6')
 +''.join(circ(x,195,30,'none','stroke="#222" stroke-width="6"') for x in (75,175))+path('M75 195 L108 155 H152 L125 195 Z M108 155 L125 195 M152 155 L175 195 M152 155 L148 135 h16','#c0392b',6)
 +path('M112 148 L135 95 L165 135 M135 100 L120 155 L128 190','#3b4a63',10)+circ(140,75,15,'#e0ac7e')+path('M124 72 q16 -24 33 0',fill='#e8743b'))
svg('l1d-bread',FLOOR+rect(60,185,280,22,'#8d6e4c',6)+path('M110 185 Q95 105 200 100 Q305 105 290 185 Z',fill='#c98b4a')+path('M145 125 l20 30 M188 115 l20 34 M232 122 l18 30','#f3d9a4',9)+path('M165 75 q-10 -16 0 -30 M200 70 q-10 -16 0 -30 M235 75 q-10 -16 0 -30','#aaa',5),'#f3ebdd')
svg('l1d-film',rect(70,22,260,135,'#222',8)+rect(80,32,240,115,'#5aa9d6')+path('M180 65 L235 90 L180 115 Z',fill='#fff')+rect(45,185,310,60,'#8e2a3a',18)+rect(45,165,50,80,'#7a2230',14)+rect(305,165,50,80,'#7a2230',14)
 +path('M175 188 h50 l-8 38 h-34 Z',fill='#f4f1e8')+''.join(circ(x,y,9,'#ffe9a0') for x,y in ((184,185),(198,178),(213,184))),'#2b2540')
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
clock('l1e-1015',10,15);clock('l1e-1030',10,30);clock('l1e-1045',10,45)
# ---- l1f: kamp eşyaları ----
GROUND=rect(0,200,400,60,'#8fc46a')
svg('l1f-charger',GROUND+path('M175 130 C90 130 90 220 180 205 S300 175 320 120','#444',7)+rect(175,80,80,90,'#fff',14,'stroke="#999" stroke-width="4"')+path('M198 80 v-32 M232 80 v-32','#999',9)+rect(308,88,28,36,'#ccc',5)+rect(314,72,16,18,'#777',2)+path('M222 100 l-18 28 h16 l-10 28 l28 -36 h-17 l12 -20 Z',fill='#f2c94c'))
svg('l1f-torch',GROUND+path('M255 100 L390 45 V215 L255 160 Z',fill='#fff3b0')+rect(70,108,140,44,'#2f6690',10)+path('M205 108 L255 92 V168 L205 152 Z',fill='#24506e')+rect(250,92,14,76,'#cfd6de',5)+rect(120,98,34,12,'#d9452b',5),'#3b4a63')
svg('l1f-bottle',GROUND+rect(182,36,36,26,'#333',5)+path('M185 60 q-28 14 -28 40 V205 q0 14 14 14 h58 q14 0 14 -14 V100 q0 -26 -28 -40 Z',fill='#56ccf2')+rect(157,120,86,48,'#fff')+path('M200 128 q-18 22 0 32 q18 -10 0 -32',fill='#2f7fc1'))
# ---- l1g: okul çatısı ----
SCHOOL=rect(70,140,260,115,'#c9806a')+rect(55,128,290,14,'#8a5a48')+''.join(rect(x,160,36,34,'#bfe3f7',4) for x in (95,155,215,275))+rect(182,210,36,45,'#6f4a3a')
def panel(x):return path(f'M{x} 120 L{x+18} 72 H{x+78} L{x+60} 120 Z','#cfd6de',4,'#24466e')+path(f'M{x+9} 96 h60 M{x+38} 72 l-18 48 M{x+58} 72 l-18 48','#cfd6de',2)+path(f'M{x+10} 120 v8 M{x+55} 120 v8','#555',5)
svg('l1g-panels',SCHOOL+panel(72)+panel(160)+panel(248)+circ(345,40,22,'#ffd34d'),'#cfe9f6')
plants=''.join(rect(x,104,60,24,'#8d5a3b',4)+''.join(circ(x+d,100-(d%3)*4,11,'#4f9a4a') for d in (10,25,40,52))+circ(x+18,95,5,'#e23b3b')+circ(x+44,98,5,'#f28c38') for x in (72,139,206,273))
svg('l1g-garden',SCHOOL+plants+circ(345,40,22,'#ffd34d'),'#cfe9f6')
svg('l1g-turbine',SCHOOL+path('M196 128 L200 58 L204 128 Z','#7f8c99',5,'#7f8c99')+''.join(f'<g transform="rotate({a} 200 58)">'+path('M200 58 Q188 30 200 4 Q208 30 200 58',('#7f8c99'),3,'#fff')+'</g>' for a in (0,120,240))+circ(200,58,8,'#555'),'#cfe9f6')
# ---- Konuşma Part 2: iki "zorlu uğraş" sahnesi ----
holds=''.join(circ(x,y,7,c) for x,y,c in ((60,40,'#e23b3b'),(120,70,'#f2c94c'),(85,120,'#4a7bd1'),(150,30,'#5dbb63'),(185,100,'#e5649a'),(50,170,'#f28c38'),(140,160,'#e23b3b'),(200,180,'#f2c94c'),(215,45,'#4a7bd1')))
svg('p2-climb',rect(20,0,230,215,'#c9b9a3')+holds+rect(0,215,400,45,'#4a7bd1')+person(115,56,s=.9,skin='b',hair='helmet',hc='#d9452b',top='#e8743b',legs='#3b4a63',arms='up')+path('M135 110 Q260 20 330 140','#444',3)+person(330,130,s=.9,skin='a',hair='long',hc='#7a4a24',top='#5fb38a',legs='#3b4a63',arms='left'))
svg('p2-robot',FLOOR+win(30,24,100,70)+person(150,64,skin='c',hair='bun',hc='#1f1610',top='#e5649a',arms='forward')+table(60,152,300)+rect(236,100,52,40,'#9aa3ad',8)+circ(251,118,6,'#fff')+circ(273,118,6,'#fff')+path('M262 100 v-14','#555',4)+circ(262,82,5,'#d9452b')+rect(244,140,36,12,'#7f8c99')+path('M300 148 l30 -10','#555',6)+circ(112,148,6,'#f2c94c')+circ(130,149,5,'#888'),'#f3ebdd')
# ---- Konuşma Part 3: yeni öğrenci için fikirler ----
svg('p3-team',GROUND+circ(345,40,22,'#ffd34d')+''.join(person(x,y,skin=k,hair=h,top='#d9452b',legs='#222',arms=a) for x,y,k,h,a in ((80,90,'b','short','up'),(200,86,'d','curly','forward'),(320,90,'a','long','up')))+circ(230,222,17,'#fff','stroke="#333" stroke-width="3"')+circ(230,222,6,'#333'),'#cfe9f6')
svg('p3-workshop',FLOOR+person(115,62,skin='b',hair='short',top='#4a7bd1',apron=True,arms='forward')+person(285,62,skin='c',hair='long',hc='#1f1610',top='#5fb38a',apron=True,arms='forward')+table(40,152,320)+rect(165,122,70,30,'#c98b4a',3)+path('M175 122 l25 -28 l25 28',fill='#8d5a3b')+path('M82 148 l36 -16','#555',6)+rect(112,122,20,14,'#7f8c99',2)+path('M270 148 h40','#d9452b',7),'#f3ebdd')
svg('p3-cooking',FLOOR+win(150,22,100,66)+person(110,62,skin='a',hair='bun',hc='#7a4a24',top='#e8743b',apron=True,arms='forward')+person(290,62,skin='d',hair='curly',hc='#1f1610',top='#4a7bd1',apron=True,arms='forward')+table(40,152,320)+rect(170,122,60,30,'#9aa3ad',5)+path('M185 112 q-8 -14 0 -26 M215 112 q-8 -14 0 -26','#aaa',4)+circ(80,145,8,'#e23b3b')+circ(98,146,7,'#5dbb63')+circ(320,145,9,'#f28c38'),'#f3ebdd')
svg('p3-volunteer',GROUND+circ(345,40,22,'#ffd34d')+person(110,108,skin='b',hair='cap',hc='#2f6690',top='#5fb38a',legs='#3b4a63',arms='right')+person(290,108,skin='c',hair='long',hc='#1f1610',top='#f2b134',legs='#3b4a63',arms='left')+rect(196,150,8,66,'#6f5338')+circ(200,138,28,'#4f9a4a')+path('M165 218 q35 -18 70 0',fill='#8d5a3b'),'#cfe9f6')
faces=''.join(rect(x,y,48,40,'#fff',5)+circ(x+24,y+16,9,c)+path(f'M{x+10} {y+38} q14 -20 28 0',fill=c) for x,y,c in ((232,46,'#e0ac7e'),(286,46,'#8d5a3b'),(232,92,'#c98b5e'),(286,92,'#f0c9a0')))
svg('p3-online',FLOOR+rect(215,32,135,114,'#3b3f45',8)+faces+rect(195,146,175,10,'#777',4)+person(100,64,skin='a',hair='short',hc='#c8862f',top='#4a7bd1',arms='right')+table(40,156,330))
# ---- l1c: Nadia'nın istediği iş ----
svg('l1c-photos',FLOOR+rect(165,55,70,30,'#333',6)+rect(95,75,210,125,'#444',14)+circ(200,138,48,'#222')+circ(200,138,28,'#4a7bd1')+circ(188,126,8,'#bfe3f7')+rect(262,86,28,18,'#f2c94c',3))
svg('l1c-drawings',FLOOR+rect(95,35,160,190,'#fff',6,'stroke="#999" stroke-width="3"')+circ(150,95,30,'none','stroke="#2f6fd1" stroke-width="5"')+path('M115 195 L165 130 L200 175 L222 150 L240 195','#3e9962',5)+path('M265 190 L335 70','#f2b134',20)+path('M258 202 L265 190','#333',8))
svg('l1c-results',FLOOR+rect(90,30,180,195,'#fff',6,'stroke="#999" stroke-width="3"')+''.join(path(f'M110 {y} h60 M190 {y} h55','#555',6) for y in (65,95,125,155,185))+circ(285,160,42,'none','stroke="#c0392b" stroke-width="10"')+path('M315 192 L350 230','#c0392b',14))
# ---- l1h: atölyede yapılan şey ----
svg('l1h-clock',FLOOR+circ(200,115,80,'#8d5a3b')+circ(200,115,66,'#fff')+path('M200 115 V68 M200 115 L232 132','#222',8)+circ(200,115,7,'#222'),'#f3ebdd')
svg('l1h-kite',path('M200 25 L275 100 L200 190 L125 100 Z','#27457d',4,'#e8743b')+path('M200 25 V190 M125 100 H275','#27457d',4)+path('M200 190 q-30 25 0 40 q30 12 5 28','#555',3)+circ(70,55,22,'#fff')+circ(95,55,28,'#fff')+circ(122,58,20,'#fff'),'#bfe3f7')
svg('l1h-birdhouse',FLOOR+rect(188,185,24,40,'#6f5338')+rect(135,95,130,95,'#c98b4a',4)+path('M118 100 L200 35 L282 100 Z',fill='#8d5a3b')+circ(200,135,24,'#3a2a1c')+rect(188,166,24,7,'#6f4a2a'),'#cfe9f6')
print('s3 img tamam')
