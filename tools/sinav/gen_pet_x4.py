#!/usr/bin/env python3
"""Sınav 4 görselleri: Listening Part 1 resimli şıklar (l1a, l1b, l1d, l1e, l1f) ve Konuşma Part 2-3 (s2, s3).
gen_svg.py'deki person() vb. yardımcıları kullanır (gen_svg.py'nin kendi çizimleri yeniden üretilmez). Çıktı: ../../img/pet/s4-*.svg
Kullanım: python3 gen_pet_x4.py"""
import os, math
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'s4-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d,c='none',s='none',w=0):return f'<path d="{d}" fill="{c}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
TABLE=rect(0,200,400,60,'#d8c3a5')
SEA=rect(0,185,400,75,'#5aa9d6')+path('M0 215 q25 -10 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0',s='#bfe8f5',w=4)
# ---- l1a: hediyelikler ----
svg('l1a-plate',TABLE+circ(200,120,92,'#fff','stroke="#2f6690" stroke-width="10"')+circ(200,120,60,'#fff','stroke="#2f6690" stroke-width="3"')
 +''.join(circ(round(200+75*math.cos(i*math.pi/6),1),round(120+75*math.sin(i*math.pi/6),1),6,'#e8743b') for i in range(12))
 +''.join(circ(200+dx,120+dy,18,'#4a7bd1') for dx,dy in [(0,-22),(22,0),(0,22),(-22,0)])+circ(200,120,13,'#f2c94c'))
svg('l1a-hat',TABLE+f'<ellipse cx="200" cy="175" rx="140" ry="34" fill="#e3bd6a"/>'+path('M128 175 q0 -110 72 -110 q72 0 72 110 q-72 22 -144 0z','#efcd80')+path('M131 148 q69 22 138 0 l3 22 q-72 24 -144 0z','#c0392b'))
svg('l1a-boat',TABLE+path('M70 150 H330 L290 200 H115z','#a8713f','#6f4a2a',4)+path('M82 166 H316 M98 183 H303',s='#6f4a2a',w=3)+rect(196,40,9,110,'#6f4a2a')+path('M205 45 L290 135 H205z','#e9d3a8','#6f4a2a',3)+path('M196 62 L130 135 H196z','#dcc08e','#6f4a2a',3))
# ---- l1b: ulaşım ----
ROAD=rect(0,195,400,65,'#777')+rect(20,225,60,8,'#fff')+rect(170,225,60,8,'#fff')+rect(320,225,60,8,'#fff')
svg('l1b-bus',ROAD+rect(60,70,280,120,'#e8743b',18)+''.join(rect(80+i*50,90,38,42,'#bfe3f7',4) for i in range(4))+rect(285,90,38,85,'#bfe3f7',4)+circ(115,192,24,'#333')+circ(115,192,9,'#aaa')+circ(280,192,24,'#333')+circ(280,192,9,'#aaa'),'#dbe9f1')
svg('l1b-boat',path('M60 150 H340 L300 200 H95z','#c0392b')+rect(120,105,150,45,'#fff',6,'stroke="#999" stroke-width="3"')+''.join(circ(145+i*33,127,10,'#5aa9d6') for i in range(4))+rect(225,70,28,35,'#333')+rect(225,70,28,10,'#f2c94c')+SEA,'#cfe9f6')
svg('l1b-plane',rect(0,225,400,35,'#8fc46a')+path('M60 130 q0 -25 40 -25 H300 q45 5 55 25 q-10 22 -55 24 H100 q-30 -4 -40 -24z','#fff','#4a6a85',4)+path('M70 112 L55 55 H90 L125 106z','#4a7bd1')+path('M170 140 L125 210 H165 L245 142z','#4a7bd1')+''.join(circ(150+i*28,122,7,'#5aa9d6') for i in range(5))+path('M320 114 q18 4 26 14 h-30z','#5aa9d6'),'#bfe3f7')
# ---- l1d: bağışlar ----
svg('l1d-books',TABLE+''.join(rect(x,y,w,30,c,4)+rect(x+w-24,y+5,18,20,'#fff') for x,y,w,c in [(95,170,210,'#2f6690'),(110,140,185,'#c0392b'),(90,110,200,'#3e9962'),(120,80,170,'#8e5ea2')]))
svg('l1d-toys',TABLE+circ(135,85,20,'#b5773f')+circ(195,85,20,'#b5773f')+circ(165,115,45,'#c98b5e')+f'<ellipse cx="165" cy="180" rx="48" ry="42" fill="#c98b5e"/>'+circ(150,108,5,'#222')+circ(180,108,5,'#222')+circ(165,128,13,'#f0d2ac')+circ(165,123,5,'#222')+circ(278,170,32,'#e23b3b')+path('M248 160 q30 16 60 0',s='#fff',w=7)+rect(55,170,34,34,'#4a7bd1',4)+rect(60,136,34,34,'#f2c94c',4))
def coat(x,c,d):return f'<g transform="translate({x},0)">'+path('M-30 55 L30 55 L75 95 L60 120 L42 108 L50 210 H-50 L-42 108 L-60 120 L-75 95z',c,d,4)+path('M-30 55 L0 90 L30 55',s=d,w=5)+path('M0 90 V210',s=d,w=3)+''.join(circ(10,110+i*28,5,d) for i in range(4))+'</g>'
svg('l1d-coats',TABLE+coat(122,'#4a7bd1','#27457d')+coat(278,'#c0392b','#7d2018'))
# ---- l1e: duvar resimleri ----
WALL=rect(0,0,400,260,'#c9856b')+''.join(path(f'M0 {y} H400',s='#b36f57',w=2) for y in range(20,260,22))+rect(35,20,330,205,'#dff0fa',6)+rect(0,235,400,25,'#777')
svg('l1e-tree',WALL+rect(186,130,28,95,'#7a5233')+circ(200,100,62,'#4f9a4a')+circ(150,128,40,'#5aae55')+circ(250,128,40,'#5aae55')+''.join(circ(x,y,8,'#e23b3b') for x,y in [(170,90),(225,80),(245,135),(155,135),(200,120)]))
svg('l1e-bird',WALL+path('M110 140 L55 105 L70 150 L55 185z','#27457d')+f'<ellipse cx="180" cy="145" rx="85" ry="52" fill="#3f7fd1"/>'+circ(258,100,38,'#3f7fd1')+path('M290 90 L345 105 L290 118z','#f2a32c')+circ(268,92,7,'#fff')+circ(270,92,4,'#222')+path('M140 130 q50 -85 90 -20 q-30 65 -90 20z','#f2c94c')+path('M170 196 v24 M205 194 v26',s='#f2a32c',w=7))
svg('l1e-whale',WALL+path('M70 140 q10 -65 120 -55 q90 10 100 55 l50 -45 q-5 35 -20 50 q22 15 20 45 q-35 -5 -52 -32 q-30 42 -108 42 q-100 0 -110 -60z','#35618e')+path('M78 160 q50 35 150 22 q-40 22 -80 18 q-55 -6 -70 -40z','#cfe0ee')+circ(115,130,7,'#fff')+circ(115,130,3,'#222')+path('M150 82 v-22 q-4 -22 -26 -16 M150 60 q4 -22 26 -16',s='#5aa9d6',w=6))
# ---- l1f: kurslar ----
svg('l1f-photography',TABLE+rect(155,55,70,30,'#333',6)+rect(90,75,220,128,'#444',14)+rect(90,100,220,22,'#888')+circ(200,142,52,'#222','stroke="#bbb" stroke-width="8"')+circ(200,142,28,'#4a7bd1')+circ(190,132,8,'#bfe3f7')+rect(265,85,30,18,'#f2c94c',3))
svg('l1f-pottery',TABLE+f'<ellipse cx="200" cy="205" rx="105" ry="18" fill="#8d9199"/><ellipse cx="200" cy="198" rx="105" ry="18" fill="#b9bec6"/>'+path('M168 60 h64 q-18 25 8 50 q35 35 8 85 h-96 q-27 -50 8 -85 q26 -25 8 -50z','#c4764a','#8d4f2e',4)+path('M155 130 q45 14 90 0 M150 158 q50 16 100 0',s='#8d4f2e',w=3)+path('M95 120 q35 -5 60 18 M305 120 q-35 -5 -60 18',s='#e0ac7e',w=20))
svg('l1f-guitar',TABLE+'<g transform="rotate(30 200 130)">'+rect(193,10,14,110,'#6f5338')+rect(188,0,24,26,'#4a3526',4)+'<ellipse cx="200" cy="170" rx="46" ry="40" fill="#c98b5e"/><ellipse cx="200" cy="120" rx="32" ry="28" fill="#c98b5e"/>'+circ(200,150,14,'#3a2a1c')+rect(180,190,40,8,'#6f5338')+''.join(f'<line x1="{x}" y1="26" x2="{x}" y2="190" stroke="#eee" stroke-width="1.5"/>' for x in (194,198,202,206))+'</g>')
# ---- Konuşma Part 2 ve 3 ----
G={'__file__':os.path.join(HERE,'gen_svg.py')}
exec(open(G['__file__'],encoding='utf8').read().split('\n# 1 ')[0],G)
person,table,win,laptop=G['person'],G['table'],G['win'],G['laptop']
FLOOR=rect(0,200,400,60,'#c9a77c')
svg('s2-class',FLOOR+rect(120,25,180,90,'#2f5d4a',6,'stroke="#8d6e4c" stroke-width="6"')+path('M140 55 h90 M140 75 h130 M140 93 h60',s='#fff',w=4)
 +person(65,62,skin='a',hair='bun',hc='#7a4a24',top='#8e5ea2',legs='#3b4a63',arms='right')
 +person(160,120,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='forward')+person(245,120,skin='d',hair='curly',hc='#1f1610',top='#f2b134',arms='forward')+person(330,120,skin='b',hair='short',top='#4a7bd1',arms='forward')
 +table(115,195,270),'#f3ebdd')
svg('s2-online',FLOOR+win(40,30,100,80,'#27355c')+circ(115,55,12,'#f2e9b0')+person(230,78,skin='a',hair='long',hc='#c8862f',top='#5fb38a',arms='forward')
 +table(100,165,240)+laptop(160,130)+path('M300 165 v-55 l-25 -15',s='#555',w=5)+path('M255 100 l30 -22 l12 24z','#f2c94c'),'#d9d3e6')
svg('s3-food',FLOOR+rect(100,30,200,190,'#a8713f',8)+rect(112,42,176,166,'#f3ebdd')+rect(112,95,176,8,'#a8713f')+rect(112,152,176,8,'#a8713f')
 +''.join(rect(125+i*40,58,28,37,c,4)+rect(125+i*40,68,28,12,'#fff') for i,c in enumerate(['#e23b3b','#3e9962','#f2c94c','#4a7bd1']))
 +''.join(circ(x,138,14,c) for x,c in [(135,'#e23b3b'),(165,'#f28c38'),(195,'#5dbb63')])+f'<ellipse cx="248" cy="138" rx="30" ry="15" fill="#c98b5e"/>'+rect(130,168,60,40,'#e3bd6a',4)+rect(215,162,30,46,'#fff',4,'stroke="#999" stroke-width="3"'))
def shirt(x,c):return path(f'M{x} 62 v12 l-30 22 l10 16 l12 -7 v80 h16 v-80 l12 7 l10 -16 l-30 -22',c,'#333',2)
svg('s3-clothes',FLOOR+path('M45 60 H355 M55 60 V225 M345 60 V225',s='#555',w=7)+''.join(shirt(x,c) for x,c in [(95,'#e5649a'),(165,'#4a7bd1'),(235,'#f2b134'),(305,'#3e9962')]))
svg('s3-mural',rect(0,0,400,260,'#c9856b')+rect(40,25,230,170,'#dff0fa',6)+circ(95,70,25,'#f2c94c')+path('M40 195 l60 -80 l50 55 l45 -45 l75 70z','#4f9a4a')+rect(0,225,400,35,'#777')+person(315,90,skin='c',hair='cap',hc='#2f6690',top='#e8743b',legs='#3b4a63',arms='left')+path('M262 165 l-20 -20',s='#6f5338',w=5)+circ(240,142,8,'#e23b3b')+rect(345,205,30,28,'#4a7bd1',3))
svg('s3-phone',FLOOR+rect(70,95,260,110,'#8e5ea2',22)+person(140,74,skin='a',hair='bald',hc='#ddd',top='#7a8899',arms='hold')+person(250,80,skin='b',hair='long',hc='#1f1610',top='#56ccf2',arms='left')
 +rect(168,135,34,56,'#222',6)+rect(172,141,26,42,'#9fd3f0'),'#f3ebdd')
svg('s3-beach',rect(0,110,400,60,'#5aa9d6')+rect(0,165,400,95,'#efd9a0')+circ(340,45,22,'#ffd34d')+person(170,62,skin='d',hair='cap',hc='#c0392b',top='#3e9962',legs='#3b4a63',arms='right')
 +path('M222 132 l45 70',s='#555',w=5)+path('M105 150 q-35 25 -25 70 q28 16 55 0 q8 -45 -20 -70z','#333')+rect(270,208,14,32,'#9fd3f0',5,'transform="rotate(60 277 224)"')+rect(320,190,24,18,'#e23b3b',3)+circ(60,235,9,'#bbb'),'#cfe9f6')
# ---- l1c: filmi neden göremedi ----
svg('l1c-soldout',TABLE+path('M80 70 H320 V110 q-22 0 -22 22 t22 22 V195 H80 V154 q22 0 22 -22 t-22 -22z','#f2c94c','#8d6e2f',4)+path('M130 80 L270 185 M270 80 L130 185',s='#c0392b',w=16))
svg('l1c-work',rect(0,0,400,260,'#2b3550')+circ(330,55,28,'#f7e9a0')+circ(343,47,24,'#2b3550')+TABLE+rect(130,95,140,90,'#222',8)+rect(140,105,120,70,'#9fd3f0')+rect(115,185,170,14,'#888',4)+circ(75,80,38,'#fff')+path('M75 80 V55 M75 80 L93 90',s='#222',w=5))
svg('l1c-nobus',rect(0,195,400,65,'#777')+rect(92,55,9,150,'#555')+circ(96,55,28,'#2f6690')+rect(80,48,32,14,'#fff',3)+rect(170,150,120,12,'#8d6e4c',3)+rect(182,162,9,38,'#555')+rect(268,162,9,38,'#555')+path('M305 75 q0 -28 28 -28 t28 26 q0 16 -26 30 v18',s='#c0392b',w=13)+circ(335,148,9,'#c0392b'),'#dbe9f1')
# ---- l1g: gezide ne değişti ----
svg('l1g-time',TABLE+circ(200,115,85,'#fff','stroke="#333" stroke-width="9"')+path('M200 115 L160 92 M200 115 V50',s='#222',w=10)+circ(200,115,8,'#c0392b'))
svg('l1g-price',TABLE+''.join(f'<ellipse cx="150" cy="{y}" rx="55" ry="16" fill="#f2c94c" stroke="#a8842a" stroke-width="4"/>' for y in (190,168,146,124))+rect(215,90,130,75,'#8fc9a0',8,'stroke="#3e7a55" stroke-width="4"')+circ(280,128,22,'#3e7a55'))
svg('l1g-place',rect(55,45,290,180,'#e5efd8',8,'stroke="#8d9a7a" stroke-width="4"')+path('M55 165 L160 130 L250 185 L345 140 M160 45 V130 L200 225',s='#fff',w=14)+path('M250 160 q-52 -60 -40 -90 q10 -32 40 -32 t40 32 q12 30 -40 90z','#c0392b')+circ(250,73,15,'#fff'))
# ---- l1h: tekne gezisinde görülen ----
svg('l1h-whale',path('M70 120 q10 -65 120 -55 q90 10 100 55 l50 -45 q-5 35 -20 50 q22 15 20 45 q-35 -5 -52 -32 q-30 42 -108 42 q-100 0 -110 -60z','#35618e')+circ(115,112,7,'#fff')+circ(115,112,3,'#222')+path('M150 62 v-18 q-4 -20 -26 -14 M150 44 q4 -20 26 -14',s='#5aa9d6',w=6)+SEA,'#cfe9f6')
def dolphin(x,y):return f'<g transform="translate({x},{y})">'+path('M0 60 Q35 -5 115 20 L150 35 L112 40 Q70 45 35 62 L20 85 L18 62 Z','#7f93a8')+path('M55 14 L68 -16 L86 12z','#7f93a8')+circ(108,27,4,'#222')+'</g>'
svg('l1h-dolphins',dolphin(45,95)+dolphin(205,55)+SEA,'#cfe9f6')
def seal(x):return f'<g transform="translate({x},0)">'+path('M0 185 Q5 120 45 105 Q55 70 85 80 Q108 95 90 120 Q85 165 130 180 L150 165 L148 195 Z','#8a7a6c')+circ(78,97,4,'#222')+circ(94,108,5,'#222')+'</g>'
svg('l1h-seals',SEA+path('M40 225 Q80 165 200 180 T370 225z','#9a9a92')+seal(60)+seal(200),'#cfe9f6')
print('s4 img tamam')
