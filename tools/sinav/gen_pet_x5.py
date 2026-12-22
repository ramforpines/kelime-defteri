#!/usr/bin/env python3
"""PET Sınav 5 · Listening Part 1 resimli şıklar ve konuşma resimleri. Çıktı: ../../img/pet/g5-*.svg
Kullanım: python3 gen_pet_x5.py"""
import os, math
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'g5-'+name+'.svg'),'w',encoding='utf8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
FLOOR='<rect x="0" y="200" width="400" height="60" fill="#d8c3a5"/>'
def rect(x,y,w,h,c,r=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d,c='none',s=None,w=4):
    st=f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ''
    return f'<path d="{d}" fill="{c}"{st}/>'

def ell(x,y,rx,ry,c,extra=''):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def line(d,c,w=4):return path(d,'none',c,w)
def stars(pts,c='#fff'):return ''.join(circ(x,y,3,c) for x,y in pts)
# ---- l1a: müzede en sevilen ----
def bone(x1,y1,x2,y2,w=12,c='#f3ead2'):return line(f'M{x1} {y1} L{x2} {y2}',c,w)+''.join(circ(x,y,w*0.75,c) for x,y in ((x1,y1),(x2,y2)))
svg('l1a-bones',rect(0,215,400,45,'#6f5338')+line('M50 170 Q90 185 130 140 Q185 95 260 125 Q290 130 300 80','#f3ead2',14)
    +''.join(line(f'M{x} {y} q-6 40 10 58','#f3ead2',7) for x,y in [(160,122),(185,115),(210,113),(235,118)])
    +bone(150,145,135,210)+bone(175,150,185,210)+bone(250,140,240,210)+bone(268,140,285,210)
    +path('M282 55 Q330 35 368 72 L365 90 L318 92 L292 88z','#f3ead2')+circ(312,66,8,'#4a3b2a')+line('M322 82 l8 10 l8 -10 l8 10 l8 -10','#4a3b2a',3),'#8fa3b0')
svg('l1a-rocket',FLOOR+path('M200 12 Q250 60 244 185 H156 Q150 60 200 12z','#eef2f6')+path('M200 12 Q222 32 233 58 H167 Q178 32 200 12z','#c0392b')
    +circ(200,100,22,'#56ccf2','stroke="#555" stroke-width="6"')+path('M157 140 L112 205 L158 190z M243 140 L288 205 L242 190z','#c0392b')+path('M170 185 L182 235 L200 205 L218 235 L230 185z','#f2994a'))
svg('l1a-robot',FLOOR+line('M200 42 V20','#555',6)+circ(200,18,9,'#c0392b')+rect(160,42,80,62,'#9aa3ad',12)+circ(182,70,10,'#f2c94c')+circ(218,70,10,'#f2c94c')+rect(178,88,44,7,'#555',3)
    +rect(145,108,110,88,'#7d8894',14)+circ(175,135,9,'#c0392b')+circ(200,135,9,'#2f9e62')+circ(225,135,9,'#2f6690')+rect(168,158,64,22,'#cfd8e0',4)
    +line('M145 125 L105 165 L108 195','#555',14)+line('M255 125 L300 105 L305 55','#555',14)+circ(305,48,13,'#9aa3ad')+line('M330 40 q12 16 0 34 M346 30 q18 26 0 54','#8a939c',4)
    +rect(166,196,24,40,'#555',5)+rect(210,196,24,40,'#555',5),'#f3ebdd')
# ---- l1b: gece çekilen fotoğraf (fotoğraf çerçevesi içinde) ----
def photo(name,sky,inner):svg(name,rect(30,20,340,220,'#fff',8)+rect(45,35,310,190,sky)+inner,'#8d6e4c')
CITY=path('M45 225 V185 h45 v-20 h40 v35 h60 v-28 h38 v40 h55 v-25 h35 v15 h37 v23z','#0d0b12')
cloud=lambda x,y,c,s=1:f'<g transform="translate({x},{y}) scale({s})">'+circ(0,10,24,c)+circ(30,0,32,c)+circ(64,12,22,c)+rect(0,10,66,24,c,10)+'</g>'
photo('l1b-lightning','#2b2147',cloud(70,62,'#6b6785',1.3)+cloud(230,58,'#5b5775')+path('M205 90 L165 160 H197 L178 215 L250 135 H215 L240 90z','#ffe27a')+CITY)
photo('l1b-moon','#14183a',stars([(80,60),(120,120),(300,55),(330,130),(260,170),(90,165)])+circ(200,115,62,'#f6f0cf')+''.join(circ(x,y,r,'#d9d2ac') for x,y,r in [(178,95,13),(222,128,17),(190,148,8),(230,88,7)])+CITY)
photo('l1b-rainbow','#bfe3f7',''.join(line(f'M{200-r} 215 A{r} {r} 0 0 1 {200+r} 215',c,13) for r,c in [(140,'#e23b3b'),(127,'#f2994a'),(114,'#f2d64c'),(101,'#4f9a4a'),(88,'#2f80c9'),(75,'#8e5ea2')])+rect(45,200,310,25,'#7cc36a'))
# ---- l1c: proje hayvanı ----
SEA='#2f80a8'
bubbles=''.join(circ(x,y,r,'none','stroke="#cfeaf5" stroke-width="3"') for x,y,r in [(50,60,8),(70,35,5),(345,200,7),(360,170,4)])
svg('l1c-whale',bubbles+path('M55 145 Q70 70 190 80 Q280 90 310 140 L345 95 Q352 125 385 118 Q365 140 362 170 L325 155 Q290 205 180 200 Q70 195 55 145z','#3b4a63')
    +path('M58 160 Q130 185 220 190 Q140 210 90 188z','#cfd8e0')+circ(105,135,8,'#fff')+circ(105,135,4,'#111')+line('M120 80 q-5 -35 -35 -40 M120 80 q5 -40 35 -45','#cfeaf5',7),SEA)
svg('l1c-turtle',bubbles+ell(120,85,42,18,'#6fae5a','transform="rotate(35 120 85)"')+ell(120,190,42,18,'#6fae5a','transform="rotate(-35 120 190)"')+ell(255,90,30,14,'#6fae5a','transform="rotate(-35 255 90)"')+ell(255,185,30,14,'#6fae5a','transform="rotate(35 255 185)"')
    +circ(305,137,32,'#7cc36a')+circ(318,128,5,'#111')+path('M95 137 L65 127 L65 150z','#6fae5a')+ell(190,137,100,68,'#8d6e3a')
    +line('M190 72 V202 M140 85 L165 137 L140 190 M240 85 L215 137 L240 190 M165 137 H215 M92 137 H165 M215 137 H288','#5d4824',5),SEA)
svg('l1c-dolphin',path('M65 190 Q80 75 210 65 Q295 62 325 120 L378 142 L322 148 Q270 118 215 125 Q135 140 105 195 L130 238 L90 215 L50 232z','#8a9bb0')
    +path('M185 68 Q200 25 240 25 Q222 45 228 66z','#8a9bb0')+path('M205 125 Q205 170 245 180 Q230 150 245 126z','#6d7f96')+circ(295,110,6,'#111')+line('M325 140 L372 143','#5d6d82',3)
    +line('M20 245 q25 -18 50 0 q25 18 50 0 q25 -18 50 0 q25 18 50 0 q25 -18 50 0 q25 18 50 0 q25 -18 50 0','#2f80a8',7),'#cfeaf5')
# ---- l1d: kulübe getirilecek ----
BENCH=rect(0,215,400,45,'#c9a77c')
svg('l1d-glass',BENCH+line('M235 150 L320 220','#6f4429',26)+circ(180,100,78,'#cfeaf5','stroke="#555" stroke-width="14"')+line('M140 75 q15 -22 40 -26','#fff',9))
svg('l1d-bottle',BENCH+rect(176,18,48,24,'#2f6690',4)+path('M180 42 H220 V65 Q250 80 250 108 V215 Q250 230 232 230 H168 Q150 230 150 215 V108 Q150 80 180 65z','#dff2fa','#5a8fb0',5)
    +line('M150 125 H250 M150 145 H250 M150 185 H250','#8ab8d0',4)+line('M168 100 V205','#fff',8))
glove=lambda:path('M0 150 L-5 80 L-38 45 Q-42 25 -22 30 L2 55 V0 Q10 -14 22 0 V50 L26 -12 Q36 -26 46 -12 V50 L52 0 Q62 -12 72 2 L70 65 L78 30 Q90 20 96 34 L84 100 L72 150z','#f2c94c','#b8902a',5)+rect(-2,150,76,30,'#2f9e62',6)
svg('l1d-gloves',BENCH+f'<g transform="translate(75,45)">{glove()}</g><g transform="translate(330,45) scale(-1,1)">{glove()}</g>')
# ---- l1e: akşam hava durumu ----
HILL=path('M0 260 V205 q90 -40 190 -5 q100 30 210 -15 V260z','#1d2b22')
svg('l1e-clear',stars([(40,40),(90,100),(140,35),(190,85),(250,30),(285,125),(355,110),(60,150),(215,150),(330,165),(120,160)])+circ(330,55,30,'#f6f0cf')+HILL,'#14183a')
svg('l1e-cloudy',cloud(30,55,'#9aa3ad',1.5)+cloud(210,35,'#8a939c',1.6)+cloud(100,120,'#aab3bc',1.7)+cloud(270,125,'#9aa3ad',1.2)+HILL,'#4b5570')
svg('l1e-rain',cloud(60,40,'#8a939c',1.7)+cloud(200,35,'#9aa3ad',1.7)+''.join(line(f'M{x} {y} l-10 26','#8fd0f5',6) for y in (115,165) for x in range(70,351,40))+HILL,'#3b4560')
# ---- l1f: hediye ----
svg('l1f-telescope',FLOOR+line('M200 140 L145 232 M200 140 L255 232 M200 140 V225','#6f5338',10)+'<g transform="rotate(-30 200 125)">'+rect(85,103,200,44,'#2f6690',8)+rect(280,96,45,58,'#1d3f5c',6)+rect(58,112,30,26,'#333',4)+'</g>'+circ(200,140,12,'#555'))
tube=lambda x:rect(x,70,80,140,'#2b2f36',18)+rect(x+15,40,50,35,'#444',6)+ell(x+40,208,38,14,'#56ccf2','stroke="#111" stroke-width="6"')+ell(x+40,42,24,8,'#8fd0f5')
svg('l1f-binoculars',FLOOR+line('M140 80 Q200 -5 260 80','#8d5a3b',9)+tube(95)+tube(225)+rect(172,100,56,34,'#444',6)+circ(200,117,9,'#8a939c'))
svg('l1f-microscope',FLOOR+rect(120,208,180,28,'#333',8)+path('M255 210 Q310 150 250 70 L225 90 Q265 145 225 210z','#2f6690')+'<g transform="rotate(-28 200 90)">'+rect(180,35,40,100,'#444',8)+rect(186,12,28,28,'#222',4)+rect(188,135,24,22,'#888',3)+'</g>'
    +rect(135,170,115,14,'#555',3)+rect(165,162,50,8,'#8fd0f5')+circ(265,150,17,'#8a939c','stroke="#333" stroke-width="5"'))
# ---- l1g: saatler ----
def clock(name,h,m):
    cx,cy=200,130
    s=circ(cx,cy,105,'#fff','stroke="#333" stroke-width="8"')
    for i in range(12):
        a=math.radians(i*30);r1=80 if i%3 else 76
        s+=path(f'M{cx+r1*math.sin(a):.1f} {cy-r1*math.cos(a):.1f} L{cx+94*math.sin(a):.1f} {cy-94*math.cos(a):.1f}','none','#333',5 if i%3==0 else 3)
    ha=math.radians((h%12)*30+m*0.5);ma=math.radians(m*6)
    s+=path(f'M{cx} {cy} L{cx+52*math.sin(ha):.1f} {cy-52*math.cos(ha):.1f}','none','#222',9)
    s+=path(f'M{cx} {cy} L{cx+80*math.sin(ma):.1f} {cy-80*math.cos(ma):.1f}','none','#c0392b',5)+circ(cx,cy,7,'#222')
    svg(name,s)
clock('l1g-215',2,15);clock('l1g-245',2,45);clock('l1g-315',3,15)
# ---- l1h: bilim projesi ----
TB1=rect(0,205,400,55,'#c9a77c')
svg('l1h-volcano',TB1+path('M75 210 L165 90 H235 L325 210z','#8d5a3b')+path('M165 90 H235 L245 104 Q232 150 222 112 Q212 175 198 112 Q185 145 178 110 Q165 135 155 104z','#e8542b')
    +''.join(circ(x,y,r,c) for x,y,r,c in [(200,62,20,'#f2994a'),(170,45,11,'#e8542b'),(232,40,13,'#e8542b'),(205,22,8,'#f2c94c')]))
svg('l1h-planets',circ(200,130,30,'#f2c94c')+''.join(ell(200,130,r,r*0.55,'none','stroke="#8a93b8" stroke-width="2"') for r in (65,115,170))
    +circ(248,93,11,'#4a7bd1')+circ(95,155,17,'#c0392b')+circ(310,57,20,'#e8b465')+ell(310,57,36,8,'none','stroke="#f6e7a1" stroke-width="4"')+circ(150,149,8,'#cfd8e0'),'#1d2448')
svg('l1h-rocket',TB1+path('M172 75 H228 V190 H172z','#fff','#8a939c',4)+path('M172 75 L200 20 L228 75z','#e8743b')+path('M172 145 L135 205 H172z M228 145 L265 205 H228z','#2f9e62')
    +line('M172 110 H228 M172 160 H228','#e5649a',7)+line('M285 185 l45 -45 M305 185 l45 -45','#8a939c',6)+circ(283,196,12,'none','stroke="#c0392b" stroke-width="5"')+circ(308,198,12,'none','stroke="#c0392b" stroke-width="5"'),'#f3ebdd')
print('pet g5 L1 img tamam')

# ---- Konuşma: Part 2 iki "fotoğraf" + Part 3 seçenek panosu ----
# gen_svg.py'deki person/table/win yardımcıları; dosyanın çizim kısmı çalıştırılmaz (img/sx'e yazmasın)
G={'__file__':os.path.join(HERE,'gen_svg.py')}
exec(open(G['__file__'],encoding='utf8').read().split('# 1 B1')[0],G)
person,table,win=G['person'],G['table'],G['win']
FL=rect(0,190,400,70,'#c9a77c')
flask=lambda x,y,c:path(f'M{x-6} {y} h12 v14 l12 22 q2 6 -5 6 h-26 q-7 0 -5 -6 l12 -22z','#eef7fb','#5a8fb0',3)+path(f'M{x-14} {y+28} h28 l4 8 q1 4 -4 4 h-28 q-5 0 -4 -4z',c)
scope=lambda x,y:rect(x,y+38,44,8,'#333',3)+line(f'M{x+34} {y+38} Q{x+48} {y+14} {x+24} {y+6}','#2f6690',7)+line(f'M{x+10} {y} L{x+24} {y+24}','#444',10)+rect(x+4,y+28,28,4,'#555')
svg('s2-lab',FL+win(20,20,90,65)+rect(250,40,130,8,'#8d6e4c')+''.join(rect(262+i*28,16,16,24,c,4) for i,c in enumerate(['#2f9e62','#e5649a','#2f6690','#f2c94c']))
    +person(115,62,skin='a',hair='short',top='#fff',arms='right')+person(285,62,skin='d',hair='long',hc='#1f1610',top='#fff',arms='left')+table(40,155,320,'#9aa3ad')
    +flask(160,115,'#56ccf2')+flask(200,115,'#f2994a')+flask(240,115,'#7cc36a')+scope(285,109),'#dde4ea')
tree=lambda x,y,r:rect(x-7,y,14,200-y,'#8d6e4c')+circ(x,y,r,'#4f9a4a')+circ(x-r*0.6,y+12,r*0.65,'#5aae55')+circ(x+r*0.6,y+12,r*0.65,'#5aae55')
svg('s2-park',rect(0,190,400,70,'#7cc36a')+circ(355,40,22,'#ffd34d')+tree(60,75,40)+tree(335,115,32)
    +person(170,70,skin='b',hair='curly',top='#e8743b',legs='#3b4a63',arms='right')+circ(235,148,20,'#cfeaf5','stroke="#444" stroke-width="6"')+line('M222 162 L209 146','#6f4429',8)
    +''.join(circ(x,y,r,c) for x,y,r,c in [(252,178,18,'#4f9a4a'),(276,186,16,'#5aae55'),(232,192,14,'#3f7d3a'),(110,200,10,'#4f9a4a')])+circ(234,148,6,'#c0392b')
    +ell(283,92,13,9,'#8e5ea2','transform="rotate(-30 283 92)"')+ell(303,92,13,9,'#8e5ea2','transform="rotate(30 303 92)"')+line('M293 86 v18','#333',4),'#cfe9f6')
svg('s3-planetarium',path('M20 180 Q200 -90 380 180z','#14183a')+stars([(100,120),(140,75),(190,45),(250,70),(310,130),(120,160),(280,160),(200,140)])+circ(245,115,22,'#e8b465')+ell(245,115,38,8,'none','stroke="#f6e7a1" stroke-width="4"')+circ(150,120,14,'#4a7bd1')
    +''.join(circ(x,205,18,c)+rect(x-30,218,60,42,'#7d2b2b',10) for x,c in [(80,'#3a2a1d'),(160,'#c8862f'),(240,'#1f1610'),(320,'#7a4a24')]),'#3b3560')
svg('s3-show',FL+person(200,50,skin='c',hair='bun',hc='#1f1610',top='#fff',arms='up')+table(110,140,180,'#9aa3ad')+flask(200,100,'#e5649a')
    +''.join(circ(x,y,r,c) for x,y,r,c in [(200,45,16,'#e5649a'),(175,30,11,'#56ccf2'),(230,28,13,'#f2c94c'),(152,52,8,'#7cc36a'),(252,58,9,'#e5649a'),(205,14,8,'#f2994a')])
    +''.join(circ(x,218,18,c)+path(f'M{x-28} 260 q0 -30 28 -30 q28 0 28 30z',t) for x,c,t in [(50,'#3a2a1d','#2f9e62'),(130,'#c8862f','#4a7bd1'),(275,'#1f1610','#e8743b'),(355,'#7a4a24','#8e5ea2')]),'#f3ebdd')
svg('s3-walk',rect(0,190,400,70,'#9ccf6b')+path('M150 260 Q190 220 185 190 h30 Q225 225 270 260z','#c9a77c')+tree(45,70,38)+tree(350,85,42)+tree(245,110,24)
    +person(120,85,skin='a',hair='long',hc='#7a4a24',top='#2f6690',legs='#3b4a63',arms='right')+person(185,85,skin='d',hair='cap',hc='#c0392b',top='#f2b134',legs='#2f3e46',arms='down')
    +path('M290 60 q10 -12 20 0 q10 -12 20 0','none','#333',3),'#cfe9f6')
svg('s3-talk',FL+rect(160,20,210,110,'#fff',6,'stroke="#555" stroke-width="5"')+circ(225,75,30,'#4a7bd1')+path('M210 60 q18 -8 24 8 q-6 14 -20 8z','#4f9a4a')+circ(320,60,14,'#cfd8e0')+ell(225,75,50,14,'none','stroke="#8a939c" stroke-width="3"')
    +person(80,56,skin='b',hair='short',hc='#8a939c',top='#3c6e71',legs='#333',arms='right')
    +''.join(circ(x,212,18,c)+path(f'M{x-28} 260 q0 -34 28 -34 q28 0 28 34z',t) for x,c,t in [(160,'#3a2a1d','#e5649a'),(235,'#c8862f','#2f9e62'),(310,'#1f1610','#4a7bd1')]),'#eaf1f5')
gear=lambda x,y,r,c:''.join(line(f'M{x} {y} L{x+(r+7)*math.cos(math.radians(a)):.0f} {y+(r+7)*math.sin(math.radians(a)):.0f}',c,9) for a in range(0,360,45))+circ(x,y,r,c)+circ(x,y,r*0.35,'#fff')
svg('s3-invent',FL+person(100,62,skin='a',hair='bun',top='#5fb38a',arms='right')+person(245,62,skin='c',hair='short',top='#4a7bd1',arms='left')+table(30,155,340)
    +rect(145,118,60,30,'#e8743b',5)+circ(158,150,9,'#333')+circ(192,150,9,'#333')+line('M175 118 V98','#555',5)+circ(175,94,7,'#c0392b')+gear(62,140,11,'#8a939c')
    +path('M310 100 h46 q0 32 -23 34 q-23 -2 -23 -34z','#f2c94c','#b8902a',4)+line('M310 106 q-16 2 -8 16 l10 6 M356 106 q16 2 8 16 l-10 6','#b8902a',5)+rect(327,133,12,14,'#b8902a')+rect(314,146,38,9,'#6f4429',2),'#f6efe4')
print('pet g5 konuşma img tamam')
