#!/usr/bin/env python3
"""Sınav 4 görselleri: Listening Part 1 resimli şıklar (l1a-l1h) ve Konuşma Part 2-3 (s2, s3).
gen_svg.py'deki person() vb. yardımcıları kullanır (gen_svg.py'nin kendi çizimleri yeniden üretilmez). Çıktı: ../../img/pet/g4-*.svg
Kullanım: python3 gen_pet_x4.py"""
import os, math
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'g4-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d,c='none',s='none',w=0):return f'<path d="{d}" fill="{c}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
TABLE=rect(0,200,400,60,'#d8c3a5')
SEA=rect(0,185,400,75,'#5aa9d6')+path('M0 215 q25 -10 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0',s='#bfe8f5',w=4)
G={'__file__':os.path.join(HERE,'gen_svg.py')}
exec(open(G['__file__'],encoding='utf8').read().split('\n# 1 ')[0],G)
person,table=G['person'],G['table']
FLOOR=rect(0,200,400,60,'#c9a77c')
ROAD=rect(0,195,400,65,'#777')+rect(20,225,60,8,'#fff')+rect(170,225,60,8,'#fff')+rect(320,225,60,8,'#fff')
GRASS=rect(0,200,400,60,'#8fc46a')
def line(d,c,w):return path(d,s=c,w=w)
def wheel(x,y,r):return circ(x,y,r,'none','stroke="#222" stroke-width="7"')+circ(x,y,5,'#222')
def bike(x,y,s=1,c='#c0392b'):
    return f'<g transform="translate({x},{y}) scale({s})">'+wheel(-60,0,36)+wheel(60,0,36)+line('M-60 0 L-20 -50 H35 L5 0 H-60 M5 0 L-28 -66 M35 -50 L60 0 M35 -50 L28 -72 h18',c,7)+rect(-42,-72,28,8,'#222',3)+'</g>'
def tree(x,y,s=1):return f'<g transform="translate({x},{y}) scale({s})">'+rect(-9,-55,18,55,'#7a5233')+circ(0,-78,36,'#4f9a4a')+circ(-24,-60,24,'#5aae55')+circ(24,-60,24,'#5aae55')+'</g>'
def books(x,y,n,h=44):
    cs=['#c0392b','#2f6690','#3e9962','#f2b134','#8e5ea2','#e8743b']
    return ''.join(rect(x+i*15,y-h+(i%3)*5,12,h-(i%3)*5,cs[i%6],2) for i in range(n))
def building(x,y,w,h,c,cols,rows):
    return rect(x,y,w,h,c,3)+''.join(rect(x+10+i*(w-20)/cols,y+12+j*(h-24)/rows,(w-20)/cols-8,(h-24)/rows-9,'#fdf3c4',2) for i in range(cols) for j in range(rows))
# ---- l1a: işe nasıl gidiyor ----
svg('l1a-bike',ROAD+bike(195,185,1.1)+line('M165 108 L208 135 L198 180 h14','#3b4a63',15)+person(167,18,skin='b',hair='helmet',hc='#2f6690',top='#e8743b',arms='forward')+line('M180 80 L228 106','#e0ac7e',9),'#dbe9f1')
svg('l1a-tram',ROAD+line('M0 30 H400','#555',4)+line('M170 70 L200 32 L230 70','#333',5)+rect(45,70,310,125,'#3e9962',22)+''.join(rect(65+i*56,90,44,48,'#bfe3f7',5) for i in range(5))+rect(45,155,310,14,'#fff')+circ(105,197,16,'#333')+circ(295,197,16,'#333'),'#dbe9f1')
svg('l1a-walk',rect(0,210,400,50,'#bbb')+tree(70,210,1.2)+tree(340,210)+f'<g transform="translate(200,42) scale(1.25)">'+line('M-8 88 L-30 132 h-10','#3b4a63',14)+line('M8 88 L26 130 l14 4','#3b4a63',14)+'</g>'+person(200,42,s=1.25,skin='c',hair='short',top='#8e5ea2',arms='forward'),'#dff0fa')
# ---- l1b: nerede yaşıyor ----
svg('l1b-boat',rect(0,190,400,70,'#5aa9d6')+path('M30 160 H370 L335 208 H65z','#2f6690')+rect(90,95,210,65,'#e8743b',8)+rect(80,85,230,14,'#7a5233',5)+''.join(rect(110+i*48,112,32,30,'#bfe3f7',4) for i in range(4))+rect(325,110,10,50,'#555')+line('M0 225 q25 -10 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0','#bfe8f5',4)+circ(50,190,12,'#fff')+circ(60,180,7,'#fff')+path('M66 179 l12 3 l-12 4z','#f2a32c'),'#cfe9f6')
svg('l1b-tower',GRASS+building(135,10,130,215,'#7a8899',3,8)+rect(185,200,30,25,'#4a3526')+tree(70,220,.8)+tree(340,220,.8),'#dff0fa')
svg('l1b-tiny',GRASS+rect(105,100,190,100,'#c98b5e')+path('M90 105 L200 40 L310 105z','#8d4f2e')+rect(130,130,38,38,'#bfe3f7',4)+rect(230,128,40,72,'#4a3526',3)+rect(185,70,30,22,'#bfe3f7',3)+rect(75,200,250,10,'#555')+wheel(150,220,17)+wheel(250,220,17)+line('M75 206 h-35','#555',7),'#dff0fa')
# ---- l1c: okul çatısında ne var ----
ROOF=rect(35,185,330,75,'#c9856b')+''.join(rect(60+i*62,205,36,36,'#bfe3f7',3) for i in range(5))+rect(25,170,350,18,'#8a8f98')
svg('l1c-garden',ROOF+''.join(rect(x,140,85,30,'#7a5233',4) for x in (50,158,266))+''.join(circ(x+d,132,11,'#4f9a4a')+circ(x+d,116,8,c) for x,c in [(50,'#e23b3b'),(158,'#f2c94c'),(266,'#8e5ea2')] for d in (18,42,66)),'#dff0fa')
svg('l1c-solar',ROOF+circ(345,40,24,'#ffd34d')+''.join(path(f'M{x} 165 l30 -75 h75 l-30 75z','#27457d','#cfd8e3',4)+line(f'M{x+15} 128 h75 M{x+52} 90 l-30 75','#cfd8e3',3) for x in (40,148,256)),'#dff0fa')
svg('l1c-court',ROOF+rect(285,40,10,130,'#555')+rect(235,30,62,45,'#fff',3,'stroke="#333" stroke-width="4"')+f'<ellipse cx="248" cy="76" rx="24" ry="7" fill="none" stroke="#e8743b" stroke-width="6"/>'+line('M226 80 l8 26 h28 l8 -26 M240 82 l6 24 M256 82 l-6 24','#999',2)+circ(150,110,28,'#e8743b','stroke="#333" stroke-width="3"')+line('M122 110 h56 M150 82 v56 M130 90 q22 20 0 40 M170 90 q-22 20 0 40','#333',2)+person(80,75,s=.8,skin='d',hair='curly',hc='#1f1610',top='#e23b3b',legs='#333',arms='up'),'#dff0fa')
# ---- l1d: trende ne unutuldu ----
SEAT=rect(0,0,400,260,'#eef0f4')+rect(40,30,320,170,'#4a6a85',20)+rect(25,195,350,35,'#34495e',10)
svg('l1d-suitcase',SEAT+line('M170 75 v-28 h60 v28','#222',10)+rect(125,72,150,135,'#c0392b',16)+line('M160 80 v120 M240 80 v120','#7d2018',7)+circ(150,213,10,'#222')+circ(250,213,10,'#222'))
svg('l1d-backpack',SEAT+line('M165 70 q35 -45 70 0','#27457d',12)+rect(130,62,140,145,'#3e9962',45)+rect(150,130,100,68,'#2f7a4c',16)+line('M160 146 h80','#f2c94c',5)+line('M138 95 q-28 45 -4 100 M262 95 q28 45 4 100','#27457d',11))
svg('l1d-umbrella',SEAT+path('M55 125 Q60 35 200 35 T345 125 q-24 -18 -48 0 q-24 -18 -48 0 q-24 -18 -49 0 q-25 -18 -49 0 q-24 -18 -48 0 q-24 -18 -48 0z','#222')+line('M200 40 v150 q0 24 -26 22 q-14 -2 -14 -16','#8d6e4c',9))
# ---- l1e: buluşma yeri ----
svg('l1e-clock',rect(0,225,400,35,'#999')+rect(155,60,90,170,'#c9856b')+path('M145 65 L200 8 L255 65z','#7d2018')+circ(200,105,34,'#fff','stroke="#333" stroke-width="5"')+line('M200 105 V82 M200 105 L218 114','#222',5)+rect(182,180,36,50,'#4a3526',16),'#dff0fa')
svg('l1e-fountain',rect(0,215,400,45,'#bbb')+path('M70 170 H330 L305 220 H95z','#a7adb5','#6d737c',4)+rect(188,90,24,85,'#a7adb5')+f'<ellipse cx="200" cy="100" rx="55" ry="13" fill="#a7adb5"/>'+line('M200 92 v-55 M200 45 q-50 -5 -60 50 M200 45 q50 -5 60 50 M200 40 q-25 -5 -32 35 M200 40 q25 -5 32 35','#4a9fd6',6)+f'<ellipse cx="200" cy="172" rx="125" ry="9" fill="#5aa9d6"/>','#e8f3f8')
svg('l1e-bridge',rect(0,170,400,90,'#5aa9d6')+line('M0 215 q25 -10 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0','#bfe8f5',4)+path('M0 120 Q200 70 400 120 V215 H345 Q340 140 285 140 T225 215 H175 Q170 140 115 140 T55 215 H0z','#b08a68','#7a5233',4)+line('M0 92 Q200 42 400 92','#555',6)+''.join(line(f'M{x} {round(92-100*(x/400)*(1-x/400))} v28','#555',5) for x in range(20,400,40)),'#dff0fa')
# ---- l1f: mutfakta beklenen eşya ----
svg('l1f-cooker',FLOOR+rect(105,55,190,160,'#e8eaed',8,'stroke="#777" stroke-width="4"')+rect(105,55,190,30,'#444',5)+''.join(circ(135+i*43,70,8,'#ddd') for i in range(4))+rect(130,105,140,80,'#333',6)+line('M140 96 h120','#777',7)+''.join(f'<ellipse cx="{x}" cy="50" rx="30" ry="8" fill="#222"/>' for x in (150,250)))
svg('l1f-table',FLOOR+rect(70,105,260,20,'#8d6e4c',5)+rect(90,125,16,90,'#6f5338')+rect(294,125,16,90,'#6f5338')+rect(130,125,12,70,'#6f5338')+rect(258,125,12,70,'#6f5338')+rect(180,80,40,25,'#4a7bd1',6))
svg('l1f-fridge',FLOOR+rect(135,15,130,215,'#f7f9fb',14,'stroke="#667" stroke-width="5"')+line('M135 95 H265','#667',5)+line('M155 45 v30 M155 115 v55','#667',9)+circ(225,50,9,'#e23b3b')+rect(215,120,28,34,'#f2c94c',3))
# ---- l1g: eski sinema şimdi ne ----
ROOM=rect(0,0,400,260,'#f3ebdd')+FLOOR
svg('l1g-market',ROOM+line('M60 60 h35 l30 100 h150 l28 -75 H105','#444',8)+line('M135 110 h150 M145 135 h132 M165 88 l8 70 M215 88 v70 M262 88 l-8 70','#444',4)+circ(140,190,15,'#222')+circ(262,190,15,'#222')+circ(150,70,20,'#e23b3b')+rect(180,45,40,45,'#3e9962',5)+circ(250,68,22,'#f28c38'))
svg('l1g-library',ROOM+rect(50,20,300,200,'#8d6e4c',6)+''.join(rect(62,y,276,56,'#6f5338')+books(68,y+56,18,50) for y in (30,92,154)))
svg('l1g-gym',ROOM+line('M70 120 H330','#777',12)+''.join(rect(x,y,22,h,'#222',6) for x,y,h in [(80,60,120),(108,75,90),(270,75,90),(298,60,120)])+person(200,100,skin='c',hair='short',top='#e23b3b',legs='#333',arms='up'))
# ---- l1h: boş araziye ne yapılsın ----
svg('l1h-skate',rect(0,215,400,45,'#999')+path('M0 60 H45 Q55 200 175 215 H0z','#b9bec6','#666',4)+path('M400 60 H355 Q345 200 225 215 H400z','#b9bec6','#666',4)+'<g transform="rotate(-10 200 165)">'+person(200,28,skin='b',hair='cap',hc='#c0392b',top='#3e9962',legs='#3b4a63',arms='up')+rect(160,166,80,9,'#e8743b',4)+circ(172,182,7,'#222')+circ(228,182,7,'#222')+'</g>','#dff0fa')
svg('l1h-pool',rect(0,0,400,260,'#e5d9c3')+rect(35,40,330,190,'#4a9fd6',10,'stroke="#fff" stroke-width="10"')+''.join(line(f'M40 {y} H360','#fff',4) for y in (103,166))+''.join(line(f'M50 {y} q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0','#bfe8f5',3) for y in (70,200))+circ(215,134,15,'#e0ac7e')+path('M200 130 q15 -22 30 0z','#c0392b')+line('M195 140 l-35 -20 M235 140 l35 12','#e0ac7e',8)+line('M330 25 v45 M355 25 v45 M330 45 h25','#888',6))
def car(x,y,c):return rect(x,y+22,80,30,c,8)+path(f'M{x+14} {y+22} l12 -22 h30 l14 22z',c)+rect(x+29,y+6,24,15,'#bfe3f7')+circ(x+18,y+54,10,'#222')+circ(x+62,y+54,10,'#222')
svg('l1h-carpark',rect(0,0,400,260,'#8a8f98')+''.join(line(f'M{x} 40 v190','#fff',4) for x in (25,135,245,355))+car(40,60,'#c0392b')+car(260,60,'#4a7bd1')+car(150,150,'#f2c94c')+rect(175,30,50,55,'#2f6690',8)+'<text x="200" y="72" font-size="40" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#fff">P</text>')
# ---- Konuşma Part 2: şehirde daire / köyde ev ----
svg('s2-city',building(5,30,70,170,'#8a8f98',2,5)+building(325,15,70,185,'#a0826d',2,6)+rect(95,0,210,195,'#c9856b')+rect(150,25,100,100,'#4a3526',4)+person(200,42,skin='b',hair='short',top='#4a7bd1',legs='#3b4a63',arms='forward')+rect(125,115,150,8,'#333')+''.join(line(f'M{x} 120 v55','#333',5) for x in range(130,275,20))+rect(120,173,160,12,'#777')+ROAD+rect(20,188,100,40,'#f2b134',8)+''.join(rect(28+i*30,194,22,16,'#bfe3f7',2) for i in range(3))+circ(42,230,9,'#222')+circ(100,230,9,'#222')+car(280,180,'#4a7bd1'),'#dbe9f1')
svg('s2-village',path('M0 150 Q80 60 180 140 Q290 50 400 135 V200 H0z','#8fc46a')+GRASS+circ(355,40,22,'#ffd34d')+tree(355,200,.9)+rect(40,105,140,100,'#f3ebdd')+path('M25 110 L110 45 L195 110z','#c0392b')+rect(95,145,34,60,'#6f5338',3)+rect(52,130,30,30,'#bfe3f7',3)+rect(140,130,30,30,'#bfe3f7',3)+person(265,84,skin='a',hair='long',hc='#c8862f',top='#e5649a',legs='#3b4a63',arms='right')+line('M300 158 l20 66','#7a5233',6)+line('M308 226 h28','#555',8)+''.join(circ(x,230,9,'#4f9a4a')+circ(x,218,5,'#e23b3b') for x in (45,85,125,165,205)),'#dff0fa')
# ---- Konuşma Part 3 ----
svg('s3-trees',rect(0,195,400,65,'#999')+building(230,50,140,145,'#c9856b',3,3)+rect(95,200,90,20,'#7a5233',8)+line('M140 205 V100 M140 130 l-25 -25 M140 120 l25 -25','#7a5233',9)+circ(140,85,32,'#5aae55')+circ(112,103,18,'#4f9a4a')+circ(167,95,18,'#4f9a4a')+person(62,80,skin='c',hair='cap',hc='#2f6690',top='#e8743b',legs='#3b4a63',arms='right')+line('M92 155 l20 55','#555',7),'#dff0fa')
svg('s3-playground',GRASS+line('M40 210 V70 H95 V210 M40 100 h55 M40 130 h55 M40 160 h55','#555',6)+path('M95 70 Q130 90 175 210 H145 Q115 110 95 100z','#e23b3b')+line('M205 215 L225 50 H355 L375 215','#2f6690',9)+line('M255 52 v110 M295 52 v110','#555',4)+rect(246,160,58,10,'#f2b134',3)+person(275,101,s=.7,skin='b',hair='curly',top='#8e5ea2',arms='up'),'#dff0fa')
svg('s3-racks',rect(0,195,400,65,'#bbb')+''.join(line(f'M{x} 225 v-75 q0 -20 25 -20 t25 20 v75','#555',8) for x in (60,175,290))+bike(110,180,.8)+bike(285,180,.8,'#2f6690'),'#e8f3f8')
svg('s3-market',rect(0,210,400,50,'#bbb')+rect(65,55,10,160,'#7a5233')+rect(325,55,10,160,'#7a5233')+''.join(path(f'M{45+i*44} 30 h44 v40 q-22 22 -44 0z','#e23b3b' if i%2==0 else '#fff','#999',2) for i in range(7))+rect(55,150,290,65,'#a8713f',6)+''.join(circ(85+i*22,142,12,c) for i,c in enumerate(['#e23b3b','#e23b3b','#e23b3b','#f28c38','#f28c38','#f28c38','#5dbb63','#5dbb63','#5dbb63','#f2c94c','#f2c94c','#f2c94c'])),'#dff0fa')
svg('s3-books',GRASS+rect(190,160,20,75,'#7a5233')+rect(115,55,170,110,'#2f6690',6)+path('M100 62 L200 12 L300 62z','#c0392b')+rect(128,68,144,85,'#cfe9f6')+books(134,110,9,36)+books(134,150,9,34)+line('M128 112 h144','#7a5233',5)+person(335,90,skin='d',hair='bun',hc='#1f1610',top='#f2b134',legs='#3b4a63',arms='left'),'#f3ebdd')
print('g4 img tamam')
