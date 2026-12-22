#!/usr/bin/env python3
"""B1 Sınav 6 · Listening Part 1 resimli şıklar ve Speaking Part 2/3 çizimleri, yazısız. Çıktı: ../../img/pet/g6-{l1,p2,p3}*.svg
Kullanım: python3 gen_pet_x6.py"""
import os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'g6-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def ell(x,y,a,b,c,extra=''):return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {extra}/>'
def path(d,stroke='none',w=0,fill='none'):return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
FLOOR=rect(0,200,400,60,'#d8c3a5');GROUND=rect(0,200,400,60,'#8fc46a')
PLATE=ell(200,175,165,55,'#fff','stroke="#bbb" stroke-width="5"')+ell(200,172,125,38,'#f4f4f4')
def txt_free_clock(h,m):
    import math
    def hand(deg,L,w):
        a=math.radians(deg-90);return path(f'M200 130 L{200+L*math.cos(a):.0f} {130+L*math.sin(a):.0f}','#222',w)
    ticks=''.join(path(f'M{200+92*math.cos(math.radians(i*30)):.0f} {130+92*math.sin(math.radians(i*30)):.0f} L{200+104*math.cos(math.radians(i*30)):.0f} {130+104*math.sin(math.radians(i*30)):.0f}','#555',7 if i%3==0 else 4) for i in range(12))
    return circ(200,130,115,'#fff','stroke="#2f6690" stroke-width="12"')+ticks+hand((h%12)*30+m/2,55,11)+hand(m*6,90,6)+circ(200,130,9,'#c0392b')
# ---- l1a: okul eşyaları ----
svg('l1a-calculator',FLOOR+rect(130,25,140,210,'#3b3f45',14)+rect(145,42,110,48,'#c9e4b5',5)+''.join(rect(147+c*28,105+r*31,22,22,'#f2994a' if c==3 else '#e8eaed',4) for r in range(4) for c in range(4)),'#f3ebdd')
svg('l1a-ruler',FLOOR+'<g transform="rotate(-25 200 130)">'+rect(30,100,340,60,'#f7dc4a',5,'stroke="#b8960a" stroke-width="4"')+''.join(path(f'M{45+i*14} 100 v{28 if i%5==0 else 15}','#4a3b00',3) for i in range(23))+'</g>','#f3ebdd')
svg('l1a-dictionary',FLOOR+rect(95,45,215,175,'#f4f1e8',6)+rect(85,35,210,175,'#2e6b8f',8)+rect(85,35,30,175,'#1d4563',4)+''.join(rect(295,60+i*34,18,24,c,3) for i,c in enumerate(('#e23b3b','#f2c94c','#5dbb63','#f2994a')))+circ(205,122,45,'#bfe3f7')+path('M160 122 h90 M205 77 v90 M205 77 q-35 45 0 90 M205 77 q35 45 0 90','#1d4563',3),'#f3ebdd')
# ---- l1b: kulüpler ----
def pawn(x,c):return circ(x,85,20,c)+path(f'M{x-12} 100 L{x-28} 175 H{x+28} L{x+12} 100 Z',fill=c)+rect(x-34,172,68,16,c,5)
svg('l1b-chess',''.join(rect(40+i*40,190+j*25,40,25,'#222' if (i+j)%2 else '#fff') for i in range(8) for j in range(2))+pawn(120,'#2b2b2b')+path('M250 188 L262 105 L245 100 L245 50 H262 V70 H275 V50 H295 V70 H308 V50 H325 V100 L308 105 L320 188 Z','#555',4,'#fff'),'#e8dccb')
svg('l1b-camera',FLOOR+rect(80,80,240,140,'#3b3f45',16)+rect(145,55,80,30,'#3b3f45',6)+circ(200,150,58,'#999')+circ(200,150,42,'#1d4563')+circ(185,135,11,'#bfe3f7')+rect(270,96,30,18,'#f4f1e8',3)+rect(98,66,28,16,'#c0392b',4),'#f3ebdd')
def sprout(x,y):return path(f'M{x} {y} v-45','#2e7d32',7)+ell(x-16,y-45,18,9,'#4f9a4a')+ell(x+16,y-52,18,9,'#5dbb63')
svg('l1b-garden',GROUND+rect(40,185,220,50,'#6f4a2a',6)+''.join(sprout(x,187) for x in (75,130,185,230))+path('M295 130 L370 130 L360 200 H305 Z','#2f6690',4,'#5aa9d6')+path('M305 130 q28 -50 55 0','#2f6690',9)+path('M297 165 L250 110','#2f6690',13)+''.join(circ(x,y,4,'#3f9fd4') for x,y in ((240,120),(232,135),(248,138),(228,155))),'#cfe9f6')
# ---- l1c: kitabın yeri ----
def book(x,y,a=0):return f'<g transform="rotate({a} {x} {y})">'+rect(x-32,y-13,64,26,'#c0392b',3)+rect(x-28,y+4,60,7,'#fff')+'</g>'
svg('l1c-bed',FLOOR+rect(50,70,20,160,'#8d5a3b',4)+rect(330,110,20,120,'#8d5a3b',4)+rect(60,125,280,50,'#5b7fb5',10)+rect(75,100,80,35,'#fff',12)+book(215,214,-8),'#f3ebdd')
svg('l1c-car',GROUND+path('M40 180 V140 Q50 125 100 120 L140 60 H275 L325 120 Q365 125 365 150 V180 Z','#7a2230',5,'#c0392b')+path('M150 72 H205 V120 H120 Z M218 72 H268 L305 120 H218 Z',fill='#dff0fa')+circ(110,190,32,'#222')+circ(110,190,13,'#bbb')+circ(295,190,32,'#222')+circ(295,190,13,'#bbb')+rect(214,104,66,18,'#555')+book(248,98,-10),'#cfe9f6')
svg('l1c-table',FLOOR+win(30,25,85,65)+rect(285,35,80,45,'#c9a77c',5)+circ(305,57,12,'#fff')+circ(342,57,12,'#fff')+table(70,150,260)+book(170,136)+ell(265,146,32,7,'#fff')+rect(250,120,26,24,'#5aa9d6',4),'#f3ebdd')
# ---- l1d: ulaşım ----
def stick(d,hx,hy,c='#3b4a63'):return path(d,c,13)+circ(hx,hy,18,'#e0ac7e')
svg('l1d-walk',GROUND+path('M0 232 H400','#c9a77a',24)+stick('M200 85 V155 M200 100 L170 140 M200 100 L235 135 M200 155 L170 220 L155 220 M200 155 L228 218 L246 218',200,62)+rect(165,95,28,45,'#c0392b',8),'#cfe9f6')
svg('l1d-bus',GROUND+rect(40,60,320,140,'#f2a93b',20)+''.join(rect(60+i*58,80,46,48,'#dff0fa',5) for i in range(4))+rect(298,80,46,105,'#8fc3e0',5)+rect(40,148,250,10,'#c0392b')+circ(105,200,28,'#222')+circ(105,200,11,'#bbb')+circ(270,200,28,'#222')+circ(270,200,11,'#bbb'),'#cfe9f6')
svg('l1d-bike',GROUND+''.join(f'<circle cx="{x}" cy="175" r="52" fill="none" stroke="#222" stroke-width="9"/>' for x in (100,300))+path('M100 175 L160 100 H265 L200 175 H100 M160 100 L200 175 M265 100 L300 175 M265 100 L255 70 H285','#c0392b',9)+path('M160 100 L153 82 M135 80 H172','#222',9)+circ(200,175,13,'#555'),'#cfe9f6')
# ---- l1e: saatler ----
svg('l1e-nine',txt_free_clock(9,0),'#f3ebdd')
svg('l1e-halfnine',txt_free_clock(9,30),'#f3ebdd')
svg('l1e-ten',txt_free_clock(10,0),'#f3ebdd')
# ---- l1f: sanat dersi ----
svg('l1f-kite',path('M200 20 L285 100 L200 190 L115 100 Z','#7a2230',5,'#e8743b')+path('M200 20 V190 M115 100 H285','#7a2230',4)+path('M200 190 q40 20 10 40 q-30 15 5 28','#555',3)+''.join(path(f'M{x-12} {y-7} L{x} {y} L{x-12} {y+7} Z M{x+12} {y-7} L{x} {y} L{x+12} {y+7} Z',fill='#2f6690') for x,y in ((222,207),(198,232))),'#cfe9f6')
svg('l1f-pot',FLOOR+path('M160 60 H240 L232 85 Q310 130 270 200 Q255 225 200 225 Q145 225 130 200 Q90 130 168 85 Z','#7a3e22',5,'#c4713f')+ell(200,60,45,11,'#8a4a2a')+path('M122 150 Q200 170 278 150','#f3d9a4',8),'#f3ebdd')
svg('l1f-mask',path('M95 60 Q200 10 305 60 Q320 180 200 240 Q80 180 95 60 Z','#5b3f7a',6,'#f2c94c')+ell(155,105,30,18,'#2b2038')+ell(245,105,30,18,'#2b2038')+path('M200 110 L185 160 H215 Z',fill='#e8743b')+path('M155 185 Q200 215 245 185','#c0392b',10)+path('M95 85 L40 70 M305 85 L360 70','#555',5),'#f3ebdd')
# ---- l1g: hayvanlar ----
svg('l1g-owl',path('M30 215 H370','#6f5338',18)+ell(200,135,80,85,'#8d6a45')+path('M130 85 L135 30 L175 65 Z M270 85 L265 30 L225 65 Z',fill='#8d6a45')+ell(200,165,48,48,'#d9bd8c')+circ(168,100,32,'#fff')+circ(232,100,32,'#fff')+circ(168,100,14,'#222')+circ(232,100,14,'#222')+path('M188 122 L212 122 L200 145 Z',fill='#f2a93b'),'#26345c')
def wing(s):return f'<g transform="translate(200 0) scale({s} 1)">'+path('M8 110 Q60 10 150 50 Q165 120 8 135 Z','#7a3e22',5,'#f28c38')+path('M8 140 Q130 130 120 200 Q60 240 8 160 Z','#7a3e22',5,'#f2c94c')+circ(95,85,18,'#fff')+circ(70,175,12,'#c0392b')+'</g>'
svg('l1g-butterfly',wing(1)+wing(-1)+ell(200,140,12,65,'#3a2416')+circ(200,68,15,'#3a2416')+path('M195 58 q-18 -35 -35 -35 M205 58 q18 -35 35 -35','#3a2416',5),'#cfe9f6')
svg('l1g-frog',rect(0,185,400,75,'#3f9fd4')+ell(200,200,150,32,'#2e7d32')+ell(125,175,45,22,'#4f9a4a')+ell(275,175,45,22,'#4f9a4a')+ell(200,140,80,58,'#6cbf4b')+circ(155,85,28,'#6cbf4b')+circ(245,85,28,'#6cbf4b')+circ(155,82,15,'#fff')+circ(245,82,15,'#fff')+circ(155,82,8,'#222')+circ(245,82,8,'#222')+path('M150 140 Q200 175 250 140','#1f5a26',6),'#cfe9f6')
# ---- l1h: marangozluk ----
svg('l1h-chair',FLOOR+rect(130,30,18,200,'#a9722f',4)+rect(148,45,100,20,'#c48a45',4)+rect(148,80,100,20,'#c48a45',4)+rect(130,135,160,22,'#c48a45',5)+rect(268,157,18,73,'#a9722f',3),'#f3ebdd')
svg('l1h-shelf',rect(50,140,300,22,'#c48a45',4)+path('M85 162 v55 L140 162 Z M315 162 v55 L260 162 Z',fill='#a9722f')+''.join(rect(x,y,w,140-y,c,3) for x,y,w,c in ((80,60,26,'#2f6fd1'),(110,75,22,'#e8743b'),(136,65,28,'#4f9a4a')))+path('M270 110 h50 l-8 30 h-34 Z',fill='#c0392b')+circ(295,95,22,'#4f9a4a'),'#f3ebdd')
svg('l1h-box',FLOOR+path('M95 130 H305 V225 H95 Z','#7a4a24',5,'#c48a45')+path('M95 130 L125 45 H335 L305 130 Z','#7a4a24',5,'#d9a866')+path('M95 130 H305','#7a4a24',8)+rect(185,150,30,28,'#f2c94c',4),'#f3ebdd')
# ---- Konuşma Part 2: sınıf ve evde çevrim içi ders ----
def student(x,c,skin,hair,hc):return person(x,150,s=.8,skin=skin,hair=hair,hc=hc,top=c,arms='forward')+table(x-45,205,90)
svg('p2-classroom',FLOOR+rect(110,20,230,100,'#2f5d46',4,'stroke="#8d5a3b" stroke-width="8"')+path('M135 50 h90 M135 75 h130 M135 98 h60','#fff',5)+circ(300,60,18,'none','stroke="#fff" stroke-width="4"')+person(65,55,skin='a',hair='bun',hc='#7a4a24',top='#7b5ea7',legs='#333',arms='right')+student(150,'#4a7bd1','b','short','#3a2a1d')+student(255,'#e8743b','d','curly','#1f1610')+student(350,'#5fb38a','c','long','#1f1610'),'#f3ebdd')
svg('p2-online',FLOOR+win(30,25,95,75)+rect(285,30,85,10,'#8d5a3b')+rect(295,5,14,25,'#c0392b')+rect(312,9,12,21,'#2f6690')+person(115,85,s=1.3,skin='b',hair='long',hc='#3a2a1d',top='#e5649a',arms='forward')+rect(190,95,130,85,'#3b3f45',6)+rect(198,103,114,69,'#bfe3f7')+person(255,110,s=.55,skin='c',hair='short',top='#4a7bd1')+rect(175,180,160,9,'#555',3)+table(60,190,310)+rect(345,165,22,25,'#c0392b',4),'#f3ebdd')
# ---- Konuşma Part 3: okul neye para harcasın ----
svg('p3-library',FLOOR+''.join(rect(40,y+52,320,10,'#6f5338')+''.join(rect(48+i*22,y+(i%3)*6,17,52-(i%3)*6,('#c0392b','#2f6fd1','#4f9a4a','#f2c94c','#7b5ea7')[(i+y)%5],2) for i in range(14)) for y in (15,85))+table(100,185,200)+path('M165 180 q18 -10 35 0 q18 -10 35 0 v-6 q-18 -10 -35 0 q-18 -10 -35 0 Z','#555',2,'#fff'),'#e8dccb')
svg('p3-computers',FLOOR+table(20,165,360,'#b9c2cc')+''.join(rect(x,75,100,70,'#3b3f45',6)+rect(x+7,82,86,56,'#9fd3f0')+rect(x+42,145,16,14,'#555')+rect(x+12,157,76,8,'#555',3) for x in (35,150,265)),'#e8eef2')
svg('p3-garden',GROUND+circ(340,45,24,'#ffd34d')+''.join(rect(x,160,150,55,'#8d5a3b',5)+''.join(sprout(x+25+i*33,162) for i in range(4)) for x in (25,200))+path('M165 75 H225 L218 125 H172 Z','#2f6690',4,'#5aa9d6')+path('M222 95 L260 70 M172 75 q22 -38 46 0','#2f6690',9)+circ(60,155,12,'#e23b3b')+circ(330,155,12,'#e23b3b'),'#cfe9f6')
svg('p3-sport',FLOOR+rect(235,25,130,85,'#fff',5,'stroke="#555" stroke-width="5"')+rect(280,70,42,30,'none',0,'stroke="#c0392b" stroke-width="5"')+path('M275 108 H328 M280 110 L290 145 H312 L322 110','#c0392b',5)+circ(90,185,45,'#e8743b')+path('M45 185 H135 M90 140 V230 M58 154 q32 31 0 62 M122 154 q-32 31 0 62','#6f3315',3)+ell(195,90,42,55,'none','stroke="#2f6690" stroke-width="10"')+path('M170 70 h50 M165 90 h60 M170 110 h50 M180 45 v90 M195 40 v100 M210 45 v90','#999',2)+path('M195 147 V230','#2f6690',14)+circ(285,205,28,'#cde83c'),'#f3ebdd')
svg('p3-art',FLOOR+path('M110 35 L65 235 M220 35 L265 235','#8d5a3b',9)+rect(85,35,160,125,'#fff',4,'stroke="#8d5a3b" stroke-width="6"')+rect(92,110,146,43,'#8fc46a')+circ(200,70,18,'#ffd34d')+path('M100 115 L145 65 L190 115 Z',fill='#7f8c99')+ell(320,195,58,35,'#d9a95b')+''.join(circ(x,y,9,c) for x,y,c in ((290,190,'#e23b3b'),(310,178,'#2f6fd1'),(335,180,'#5dbb63'),(352,196,'#f2c94c')))+path('M300 140 L345 60 M325 145 L375 75','#555',7)+circ(346,57,8,'#e23b3b')+circ(377,72,8,'#2f6fd1'),'#f3ebdd')
print('g6 img tamam')
