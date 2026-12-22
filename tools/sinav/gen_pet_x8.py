#!/usr/bin/env python3
"""B1 Sınav 8 · Listening Part 1 resimli şıklar ve Speaking Part 2/3 çizimleri. Çıktı: ../../img/pet/g8-{l1,p2,p3}*.svg
Kullanım: python3 gen_pet_x8.py"""
import os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win, head
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'g8-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d,stroke='none',w=0,fill='none'):return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def text(x,y,s,size,c='#222'):return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-weight="bold" font-size="{size}" text-anchor="middle" fill="{c}">{s}</text>'
FLOOR=rect(0,200,400,60,'#d8c3a5');GROUND=rect(0,200,400,60,'#8fc46a');ROAD=rect(0,200,400,60,'#777')+path('M20 232 h40 M110 232 h40 M200 232 h40 M290 232 h40','#fff',5)
def wheel(x,y,r=17):return circ(x,y,r,'#222')+circ(x,y,r//3,'#bbb')
def bus(x,y):return rect(x,y,200,90,'#f2b134',14)+''.join(rect(x+14+i*45,y+14,34,32,'#bfe3f7',4) for i in range(4))+rect(x+10,y+56,180,7,'#c0392b')+wheel(x+45,y+92,18)+wheel(x+155,y+92,18)
def phone(x,y,w,h,inner):return rect(x,y,w,h,'#2b2f36',18)+rect(x+8,y+18,w-16,h-40,'#fff',5)+circ(x+w/2,y+h-11,6,'#888')+inner
def ell(x,y,rx,ry,c,extra=''):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def line(d,c,w):return path(d,c,w)
def bike(x,y,c='#2f8f5b'):return circ(x,y,34,'none','stroke="#222" stroke-width="6"')+circ(x+100,y,34,'none','stroke="#222" stroke-width="6"')+line(f'M{x} {y} L{x+32} {y-46} H{x+78} L{x+52} {y} Z M{x+78} {y-46} L{x+100} {y} M{x+78} {y-46} l-6 -24 h18 M{x+32} {y-46} l-6 -14 h-14',c,7)
# ---- l1a: meslekler ----
hat=path('M-22 6 q-20 -4 -14 -22 q6 -14 20 -8 q4 -18 18 -16 q16 0 16 16 q18 -6 22 10 q4 18 -18 20 v12 h-44 Z','#999',2,'#fff')
svg('l1a-cook',FLOOR+person(140,70,1.3,skin='a',hair='short',top='#f4f4f4',legs='#333',arms='right',extra=hat)+rect(230,150,110,60,'#555',6)+rect(245,112,80,40,'#9aa3ad',8)+path('M235 122 h-14 M335 122 h14','#666',8)+path('M265 100 q-12 -18 0 -34 M300 100 q-12 -18 0 -34','#aaa',6),'#f3ebdd')
svg('l1a-driver',ROAD+rect(40,70,220,125,'#2f6fd1',10)+path('M260 100 H320 L360 150 V195 H260 Z','#27457d',4,'#4a7bd1')+rect(272,112,44,38,'#bfe3f7',4)+head('short','#3a2a1d','#e0ac7e').join([f'<g transform="translate(292,112) scale(.8)">','</g>'])+rect(105,100,75,65,'#c98b4a',4)+path('M142 100 v65 M105 132 h75','#8d6236',6)+wheel(100,198,24)+wheel(310,198,24))
svg('l1a-painter',FLOOR+rect(0,0,400,200,'#e8e2d6')+rect(0,0,210,200,'#5fb38a')+person(270,70,1.3,skin='c',hair='cap',hc='#d9452b',top='#f4f4f4',legs='#4a5568',arms='left')+rect(178,108,52,26,'#2f6690',8)+path('M204 134 v14 h30 v8','#555',6)+rect(330,175,44,40,'#9aa3ad',4)+rect(330,175,44,10,'#5fb38a'))
# ---- l1b: evde unutulan ----
svg('l1b-laptop',FLOOR+rect(90,50,220,140,'#3b3f45',10)+rect(102,62,196,116,'#9fd3f0',4)+path('M55 210 H345 L315 190 H85 Z','#555',4,'#9aa3ad'))
svg('l1b-lunch',FLOOR+path('M80 180 L200 45 L320 180 Z','#b8860b',8,'#f3d9a4')+path('M112 160 Q150 140 180 160 T250 158 T292 162','#5dbb63',14)+path('M105 176 H298','#d9452b',12)+path('M80 190 H320','#c98b4a',16))
svg('l1b-charger',FLOOR+rect(70,70,90,100,'#f4f4f4',14,'stroke="#555" stroke-width="6"')+path('M95 70 v-30 M135 70 v-30','#888',10)+path('M115 170 C115 240 270 220 250 150 C232 90 300 70 320 120','#333',9)+rect(304,116,34,44,'#555',6)+rect(312,160,18,18,'#aaa')+path('M122 92 l-20 34 h20 l-8 28 l30 -40 h-20 l12 -22 Z',fill='#f2b134'),'#f3ebdd')
# ---- l1c: işe geliş ----
svg('l1c-walk',ROAD+circ(330,45,24,'#ffd34d')+circ(200,50,22,'#e0ac7e')+path('M178 42 q22 -30 44 0','#3a2a1d',12)+path('M198 74 L190 140','#4a7bd1',30)+path('M190 140 L152 200 M190 140 L232 198','#3b4a63',18)+path('M196 90 L150 122 M196 90 L240 116','#e0ac7e',11)+path('M140 204 h24 M230 202 h26','#222',10),'#cfe9f6')
svg('l1c-bus',ROAD+bus(100,95))
svg('l1c-bike',ROAD+bike(145,170)+circ(232,45,20,'#e0ac7e')+path('M222 68 L185 110','#d9452b',26)+path('M216 80 L232 112','#e0ac7e',10)+path('M185 112 L215 138 L197 170','#3b4a63',15),'#cfe9f6')
# ---- l1d: saatler ----
import math
def clock(h,m):
    def pt(a,r):return (200+r*math.sin(math.radians(a)),130-r*math.cos(math.radians(a)))
    s=circ(200,130,112,'#fff','stroke="#2f4a6b" stroke-width="10"')
    for i in range(12):
        x1,y1=pt(i*30,92);x2,y2=pt(i*30,102);s+=path(f'M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}','#333',7 if i%3==0 else 4)
    for n,(x,y) in zip((12,3,6,9),((200,62),(268,139),(200,212),(132,139))):s+=text(x,y,str(n),24)
    x,y=pt((h%12)*30+m*0.5,52);s+=path(f'M200 130 L{x:.1f} {y:.1f}','#222',11)
    x,y=pt(m*6,82);s+=path(f'M200 130 L{x:.1f} {y:.1f}','#d9452b',6)
    return s+circ(200,130,9,'#222')
svg('l1d-930',clock(9,30));svg('l1d-1015',clock(10,15));svg('l1d-1100',clock(11,0))
# ---- l1e: bozuk olan ----
def cross(x,y):return circ(x,y,30,'#fff','stroke="#e23b3b" stroke-width="7"')+path(f'M{x-12} {y-12} l24 24 M{x+12} {y-12} l-24 24','#e23b3b',8)
svg('l1e-printer',FLOOR+rect(130,30,140,70,'#fff',4,'stroke="#aaa" stroke-width="4"')+rect(80,90,240,90,'#6b7785',14)+rect(130,160,140,55,'#fff',4,'stroke="#aaa" stroke-width="4"')+path('M150 180 h100 M150 196 h70','#999',5)+circ(290,115,8,'#5dbb63')+cross(345,50))
svg('l1e-coffee',FLOOR+rect(110,30,160,190,'#444',14)+rect(135,55,110,40,'#9fd3f0',5)+rect(140,110,100,95,'#222',6)+rect(178,110,24,20,'#999')+path('M165 160 h50 v30 q0 14 -14 14 h-22 q-14 0 -14 -14 Z','#999',3,'#fff')+path('M215 168 q22 0 0 22','#fff',5)+path('M190 148 v8','#8d5a3b',8)+cross(345,50))
svg('l1e-lift',FLOOR+rect(95,25,210,190,'#8a94a0',6)+rect(108,48,90,167,'#cfd6de')+rect(202,48,90,167,'#cfd6de')+path('M200 48 v167','#555',5)+path('M180 40 l10 -12 l10 12 M205 30 l10 12 l10 -12','#f2c94c',5)+rect(318,110,26,56,'#666',5)+circ(331,125,6,'#fff')+circ(331,150,6,'#fff')+cross(350,50))
# ---- l1f: yeni dükkânın yeri ----
def shop(x):return rect(x,95,130,120,'#e3c29b')+''.join(path(f'M{x+i*26} 75 h26 v26 q-13 14 -26 0 Z',fill=c) for i,c in enumerate(('#d9452b','#fff','#d9452b','#fff','#d9452b')))+rect(x+12,125,66,55,'#bfe3f7',4)+rect(x+90,140,30,75,'#6f4a3a')+path(f'M{x+28} 165 h34 l-5 -22 h-24 Z M{x+36} 143 q9 -16 18 0','#7d4fa0',3,'#e5649a')
ground=rect(0,215,400,45,'#bbb')
svg('l1f-station',ground+shop(30)+rect(175,85,215,115,'#c0392b',16)+''.join(rect(x,105,42,36,'#bfe3f7',4) for x in (192,248,304))+rect(175,165,215,10,'#f2c94c')+wheel(215,203,13)+wheel(350,203,13)+path('M165 217 H400','#444',6),'#cfe9f6')
svg('l1f-school',rect(0,215,400,45,'#777')+path('M5 238 h30 M70 238 h30 M135 238 h30 M200 238 h30 M265 238 h30 M330 238 h30','#fff',5)+shop(20)+rect(215,95,170,120,'#d9a066')+path('M208 97 L300 40 L392 97 Z',fill='#8a5a48')+circ(300,77,15,'#fff')+path('M300 77 v-9 M300 77 h7','#222',3)+''.join(rect(x,112,32,30,'#bfe3f7',3) for x in (228,284,340))+rect(284,160,32,55,'#6f4a3a')+path('M215 40 v55','#555',4)+path('M215 40 h36 v20 h-36 Z',fill='#e23b3b'),'#cfe9f6')
tree=lambda x,y,r=36:rect(x-7,y,14,215-y,'#6f5338')+circ(x,y-8,r,'#4f9a4a')
svg('l1f-park',rect(0,215,400,45,'#8fc46a')+shop(30)+tree(215,130)+tree(355,140)+path('M248 190 h80 M258 190 v24 M318 190 v24 M248 170 h80','#8d5a3b',9)+circ(285,45,22,'#ffd34d'),'#cfe9f6')
# ---- l1g: veda hediyesi ----
svg('l1g-pen',FLOOR+'<g transform="rotate(-35 200 130)">'+rect(85,112,200,36,'#27457d',10)+rect(85,112,55,36,'#f2c94c',8)+path('M285 112 L335 130 L285 148 Z','#888',3,'#cfd6de')+path('M95 108 h90','#f2c94c',8)+'</g>','#f3ebdd')
svg('l1g-book',FLOOR+path('M200 70 Q130 35 50 60 V190 Q130 165 200 200 Q270 165 350 190 V60 Q270 35 200 70 Z','#8a2f22',8,'#fffdf5')+path('M200 70 V200','#8a2f22',5)+''.join(path(f'M75 {y} q50 -12 100 6 M225 {y+6} q50 -18 100 -6','#999',5) for y in (90,115,140)),'#f3ebdd')
svg('l1g-clock',FLOOR+path('M95 215 V120 Q95 30 200 30 Q305 30 305 120 V215 Z','#5a3a22',6,'#8d5a3b')+circ(200,125,70,'#fff','stroke="#f2c94c" stroke-width="10"')+path('M200 125 V80 M200 125 L232 140','#222',7)+''.join(circ(x,y,5,'#222') for x,y in ((200,68),(257,125),(200,182),(143,125))),'#f3ebdd')
# ---- l1h: ilk maaş ----
svg('l1h-headphones',FLOOR+path('M110 150 V120 a90 90 0 0 1 180 0 V150','#333',18)+rect(80,125,60,90,'#d9452b',24)+rect(260,125,60,90,'#d9452b',24),'#f3ebdd')
svg('l1h-bicycle',GROUND+bike(150,175,'#d9452b'),'#cfe9f6')
svg('l1h-guitar',FLOOR+'<g transform="rotate(35 200 130)">'+circ(200,180,55,'#c96f20')+circ(200,120,40,'#c96f20')+circ(200,150,18,'#3a2a1d')+rect(188,15,24,130,'#6f4a3a')+rect(180,0,40,32,'#3a2a1d',6)+path('M194 20 V200 M200 20 V200 M206 20 V200','#eee',1.5)+rect(175,195,50,10,'#3a2a1d')+'</g>','#f3ebdd')
# ---- Konuşma Part 2: evde ve ofiste çalışmak ----
lap=lambda x,y:rect(x,y,66,42,'#3b3f45',4)+rect(x+4,y+4,58,34,'#9fd3f0')+rect(x-8,y+42,82,7,'#666',3)
cat=ell(300,140,26,30,'#f28c38')+circ(300,100,20,'#f28c38')+path('M284 92 l-2 -22 l18 12 Z M316 92 l2 -22 l-18 12 Z',fill='#f28c38')+circ(293,99,3,'#222')+circ(307,99,3,'#222')+path('M322 160 q34 -4 24 -40','#f28c38',10)
svg('p2-home',FLOOR+win(30,20,110,90)+circ(108,45,14,'#ffd34d')+rect(330,40,50,70,'#c98b4a',4)+person(190,70,skin='b',hair='long',hc='#7a4a24',top='#5fb38a',arms='forward')+table(60,170,300)+lap(157,121)+rect(100,146,24,24,'#d9452b',4)+path('M124 150 q14 8 0 16','#d9452b',5)+f'<g transform="translate(0,0)">{cat}</g>','#f3ebdd')
chart=rect(120,15,160,95,'#fff',6,'stroke="#555" stroke-width="4"')+''.join(rect(x,100-h,24,h,c) for x,h,c in ((138,30,'#4a7bd1'),(172,48,'#5dbb63'),(206,40,'#f2b134'),(240,72,'#d9452b')))
svg('p2-office',FLOOR+chart+win(20,25,75,80)+win(305,25,75,80)+person(75,84,skin='a',hair='short',top='#4a7bd1',arms='forward')+person(200,84,skin='d',hair='curly',hc='#1f1610',top='#e5649a',arms='forward')+person(325,84,skin='c',hair='bald',hc='#222',top='#7a8899',arms='forward')+table(20,178,360,'#b9c2cc')+lap(42,130)+lap(167,130)+lap(292,130))
# ---- Konuşma Part 3: ilk işe hazırlık ----
svg('p3-fair',FLOOR+rect(30,20,200,40,'#2f6fd1',6)+circ(70,40,11,'#fff')+rect(105,32,100,16,'#fff',4)+person(120,74,skin='d',hair='bun',hc='#1f1610',top='#2f6fd1',arms='right')+table(40,158,170,'#c0392b')+rect(60,140,30,18,'#fff')+rect(100,140,30,18,'#fff')+person(270,80,skin='a',hair='short',top='#3e9962',legs='#3b4a63',arms='left')+person(345,82,s=.95,skin='b',hair='long',hc='#c8862f',top='#e8743b',legs='#555'))
svg('p3-course',FLOOR+rect(20,20,140,80,'#2f4f3f',4)+path('M40 45 h80 M40 65 h95 M40 85 h55','#fff',4)+person(110,74,skin='c',hair='short',top='#7d4fa0',legs='#3b4a63',arms='right')+person(285,70,skin='a',hair='long',hc='#7a4a24',top='#e8743b',arms='left')+table(170,164,200)+rect(185,100,70,54,'#3b3f45',4)+rect(190,105,60,44,'#9fd3f0')+rect(212,154,16,10,'#555'),'#f3ebdd')
helmet=path('M-24 8 q0 -30 24 -30 q24 0 24 30 Z','#b8860b',3,'#f2c94c')+path('M-30 9 h60','#f2c94c',7)
gear=lambda x,y,r:circ(x,y,r,'#777','stroke="#555" stroke-width="10" stroke-dasharray="12 9"')+circ(x,y,r//3,'#ddd')
svg('p3-factory',FLOOR+path('M0 0 H400 M40 0 v26 M360 0 v26','#888',8)+rect(225,70,165,140,'#8a94a0',10)+gear(275,120,30)+gear(340,155,24)+path('M245 72 L230 20 L175 45','#f28c38',16)+circ(175,45,11,'#555')+person(65,78,skin='b',hair='short',top='#f28c38',legs='#3b4a63',extra=helmet)+person(135,82,s=.95,skin='d',hair='long',hc='#1f1610',top='#5fb38a',legs='#555',extra=helmet))
svg('p3-shop',FLOOR+''.join(rect(20,y,190,8,'#8d6236')+''.join(rect(x,y-28,24,28,c,3) for x,c in zip((30,66,102,138,174),('#d9452b','#4a7bd1','#f2b134','#5dbb63','#7d4fa0'))) for y in (60,110))+person(110,86,skin='c',hair='short',top='#3e9962',apron=True,arms='right')+person(310,76,s=1.05,skin='a',hair='bun',hc='#e8e8e8',top='#7d4fa0',legs='#555',arms='left')+rect(40,168,210,70,'#b98a55',4)+rect(180,145,40,24,'#333',3)+path('M232 150 h34 v20 h-34 Z','#8d5a3b',2,'#c98b4a'),'#f3ebdd')
svg('p3-video',FLOOR+rect(60,20,280,180,'#2b2f36',12)+rect(72,32,256,150,'#cfe9f6',4)+person(140,70,s=1,skin='b',hair='long',hc='#1f1610',top='#e5649a',arms='right')+circ(248,100,32,'#d9452b')+path('M238 83 L266 100 L238 117 Z',fill='#fff')+path('M90 170 H310','#888',6)+path('M90 170 H180','#d9452b',6)+circ(180,170,8,'#d9452b')+rect(180,200,40,18,'#555')+rect(140,214,120,10,'#555',4))
print('g8 img tamam')
