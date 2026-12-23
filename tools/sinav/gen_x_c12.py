#!/usr/bin/env python3
"""C1 Sınav 2 · Listening Part 1 resimli şıklar ve Speaking Part 2 çizimleri. Çıktı: ../../img/pet/xc12-*.svg
Kullanım: python3 gen_x_c12.py"""
import os, io, math, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, head
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','img','pet')
def svg(n,s,bg='#eaf1f5'):open(os.path.join(OUT,'xc12-'+n+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{s}</svg>\n')
R=lambda x,y,w,h,c,rx=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
E=lambda x,y,a,b,c,e='':f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>'
P=lambda d,s='none',w=0,f='none':f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round"/>'
T=lambda x,y,s,z:f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-weight="bold" font-size="{z}" text-anchor="middle" fill="#222">{s}</text>'
BENCH=R(0,205,400,55,'#c9a77c')
# 1: arızalı alet (her alette yalnız nesne)
warn=P('M340 24 L374 84 H306 Z','#222',5,'#ffd34d')+P('M340 44 v18','#222',8)+C(340,73,4.5,'#222')
svg('l1a-scales',BENCH+R(90,150,220,56,'#8a94a0',10)+R(178,110,44,40,'#6b7785')+E(200,106,110,14,'#cfd6de','stroke="#6b7785" stroke-width="4"')+R(150,162,100,32,'#20343a',4)+P('M162 178 l12 -8 l12 16 l12 -16 l12 14 l12 -10 l12 6','#ff6b5a',4)+warn)
svg('l1a-micro',BENCH+R(120,190,170,18,'#3b4a63',6)+P('M250 190 C290 150 280 80 220 62','#3b4a63',24)+R(146,30,44,92,'#4a7bd1',8,'transform="rotate(-24 168 76)"')+R(130,20,36,20,'#222',4,'transform="rotate(-24 148 30)"')+R(178,114,24,26,'#888',3,'transform="rotate(-24 190 127)"')+R(140,154,110,12,'#222',3)+R(176,148,38,7,'#9fd3f0')+C(270,130,14,'#9aa3ad')+warn)
svg('l1a-tele',C(60,45,3,'#fff')+C(120,80,2,'#fff')+C(270,30,3,'#fff')+C(240,110,2,'#fff')+C(40,140,2,'#fff')+P('M350 130 a26 26 0 1 0 20 40 a22 22 0 0 1 -20 -40z',f='#f2f2c4')+R(0,215,400,45,'#3f4a5a')
 +P('M180 140 L130 232 M180 140 L230 232 M180 140 L182 225','#c9a77c',10)+'<g transform="translate(180,130) rotate(-32)">'+R(-100,-24,190,48,'#d9d9e0',8)+R(84,-32,30,64,'#3b4a63',5)+R(-126,-10,30,20,'#222',4)+'</g>'+warn,'#1d2b4a')
# 2: defterin bulunduğu yer
def book(x,y,s=1):return f'<g transform="translate({x},{y}) scale({s})">'+R(-30,-20,60,40,'#d9452b',4)+R(-22,-20,7,40,'#8a2a18')+R(-6,-10,28,10,'#fff',2)+'</g>'
def flask(x,y,c):return P(f'M{x-9} {y-60} h18 M{x-6} {y-60} v24 L{x-28} {y+4} q-4 8 6 8 h44 q10 0 6 -8 L{x+6} {y-36} v-24','#55707c',4,'#ffffffaa')+P(f'M{x-19} {y-12} h38 l8 16 q2 5 -5 5 h-44 q-7 0 -5 -5z',f=c)
svg('l1b-lab',R(0,165,400,95,'#8a94a0')+R(0,155,400,14,'#3b3f45')+flask(70,143,'#5dbb63')+flask(140,143,'#e5649a')+book(255,143,1.3)+''.join(C(x,128,19,'#bfe3f5','stroke="#2f6690" stroke-width="6"') for x in (232,278))+P('M251 128 h8 M213 126 q-20 -6 -26 8 M297 126 q20 -6 26 8','#2f6690',5)+R(300,30,70,70,'#cfd6de',4)+P('M312 45 h46 M312 65 h46 M312 85 h30','#8a94a0',5),'#dde8ea')
svg('l1b-train',R(0,0,400,22,'#c2ccd4')+''.join(R(x,36,110,80,'#bfe3f5',12,'stroke="#6b7785" stroke-width="6"')+P(f'M{x+10} 98 q25 -30 45 -6 q20 -22 45 2','#5cab55',8) for x in (18,145,272))+R(0,220,400,40,'#6b7785')
 +''.join(R(x,120,44,104,'#27457d',12)+R(x,184,108,34,'#2f6fd1',8) for x in (30,230))+book(285,175,1.1),'#e3e8ec')
shelf=''.join(R(20,y+52,360,8,'#6f4a3a')+''.join(R(28+i*19,y+(6 if i%3 else 14),14,46 if i%3 else 38,('#4a7bd1','#5fb38a','#f2b134','#7d4fa0','#c96f4a')[(i+y)%5],2) for i in range(18)) for y in (10,74))
svg('l1b-library',shelf+table(70,170,260)+book(200,158,1.2)+P('M290 170 v-42 l-24 -12','#3b3f45',6)+P('M250 108 l34 0 l-6 22 l-26 0z',f='#2f8f5b'),'#f3ebdd')
# 3: hayvanlar
svg('l1c-bat',C(330,55,28,'#f2f2c4')+P('M200 100 Q150 40 40 70 Q70 90 68 130 Q100 108 120 142 Q145 120 172 156 L200 140 L228 156 Q255 120 280 142 Q300 108 332 130 Q330 90 360 70 Q250 40 200 100Z',f='#3a2f45')+E(200,128,30,44,'#4a3d55')+C(200,90,26,'#4a3d55')+P('M180 76 L172 38 L196 66Z M220 76 L228 38 L204 66Z',f='#4a3d55')+C(190,88,5,'#ffd34d')+C(210,88,5,'#ffd34d')+P('M192 102 l4 8 l4 -8 l4 8 l4 -8','#fff',3),'#35507a')
svg('l1c-frog',E(200,215,170,30,'#4f8f5a')+E(100,168,26,52,'#3f8a45','transform="rotate(38 100 168)"')+E(300,168,26,52,'#3f8a45','transform="rotate(-38 300 168)"')+E(200,160,88,62,'#5dbb63')+E(200,180,54,38,'#d9f0b4')+C(155,95,30,'#5dbb63')+C(245,95,30,'#5dbb63')+C(155,93,16,'#fff')+C(245,93,16,'#fff')+C(155,95,8,'#222')+C(245,95,8,'#222')+P('M158 135 q42 30 84 0','#2f6a34',6)+P('M165 195 v26 l-20 8 M165 221 l2 14 M235 195 v26 l20 8 M235 221 l-2 14','#3f8a45',9),'#cfe9f6')
svg('l1c-bee',''.join(C(70+38*math.cos(a*math.pi/3),185+38*math.sin(a*math.pi/3),24,'#e5649a') for a in range(6))+C(70,185,22,'#ffd34d')
 +E(205,75,34,58,'#ffffffdd','stroke="#8a94a0" stroke-width="3" transform="rotate(-24 205 75)"')+E(270,75,30,52,'#ffffffdd','stroke="#8a94a0" stroke-width="3" transform="rotate(24 270 75)"')
 +E(235,150,92,58,'#f2c230')+P('M212 96 q-20 54 0 108 M254 94 q22 56 0 112','#222',22)+C(140,142,36,'#222')+C(128,134,8,'#fff')+P('M135 108 q-10 -34 -36 -36 M158 108 q0 -34 -20 -48','#222',5)+P('M326 150 l30 4 l-30 12z',f='#222'),'#d6f0fb')
# 4: grafikler
def graph(pts):
    s=R(40,25,320,210,'#fff',8)+''.join(P(f'M70 {y} H340','#e3e8ec',2) for y in (60,100,140,180))+P('M70 45 V210 H345','#333',5)+P('M62 55 L70 42 L78 55 M332 202 L346 210 L332 218','#333',5)
    return s+P('M'+' L'.join(f'{x} {y}' for x,y in pts),'#d9452b',9)+''.join(C(x,y,7,'#8a2a18') for x,y in pts)
svg('l1d-flat',graph([(80,60),(125,115),(165,170),(225,170),(280,170),(335,170)]))
svg('l1d-fall',graph([(80,60),(131,88),(182,116),(233,144),(284,172),(335,198)]))
svg('l1d-rise',graph([(80,60),(140,125),(200,185),(265,130),(335,70)]))
# 5: saatler
def clock(h,m):
    def pt(a,r):return (200+r*math.sin(math.radians(a)),130-r*math.cos(math.radians(a)))
    s=C(200,130,112,'#fff','stroke="#2f4a6b" stroke-width="10"')
    for i in range(12):
        x1,y1=pt(i*30,92);x2,y2=pt(i*30,102);s+=P(f'M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}','#333',7 if i%3==0 else 4)
    s+=''.join(T(x,y,n,24) for n,x,y in ((12,200,62),(3,268,139),(6,200,212),(9,132,139)))
    x,y=pt((h%12)*30+m*0.5,52);s+=P(f'M200 130 L{x:.1f} {y:.1f}','#222',11)
    x,y=pt(m*6,82);s+=P(f'M200 130 L{x:.1f} {y:.1f}','#d9452b',6)
    return s+C(200,130,9,'#222')
for n,h,m in (('630',6,30),('600',6,0),('715',7,15)):svg('l1e-'+n,clock(h,m))
# 6: veri toplama yöntemi
svg('l1f-talk',BENCH+person(85,62,1.25,skin='a',hair='long',hc='#7a4a24',top='#7d4fa0',arms='right')+person(315,62,1.25,skin='d',hair='bald',hc='#ddd',top='#5fb38a',arms='left')+table(110,160,180)+R(180,138,40,24,'#2b2f36',5)+C(192,150,6,'#888')+C(210,150,4,'#e23b3b')+P('M128 34 h60 q10 0 10 10 v18 q0 10 -10 10 h-36 l-18 14 l4 -14 h-10 q-10 0 -10 -10 v-18 q0 -10 10 -10z M222 14 h60 q10 0 10 10 v18 q0 10 -10 10 h-6 l8 16 l-22 -16 h-40 q-10 0 -10 -10 v-18 q0 -10 10 -10z','#6b7785',3,'#fff'))
svg('l1f-online',R(60,25,280,180,'#3b3f45',12)+R(74,39,252,152,'#fff',4)+''.join(R(95,58+i*42,26,26,'#fff',4,'stroke="#2f6fd1" stroke-width="4"')+P(f'M138 {71+i*42} h{150-i*20}','#9aa3ad',8) for i in range(3))+P('M100 70 l8 8 l14 -18 M100 154 l8 8 l14 -18','#2f8f5b',6)+P('M25 228 H375 L340 205 H60Z',f='#9aa3ad')+P('M285 130 l0 52 l14 -12 l10 22 l12 -6 l-10 -20 h18z','#222',3,'#fff'))
def env(x,y,a=0):return f'<g transform="translate({x},{y}) rotate({a})">'+R(-48,-30,96,60,'#fff',4,'stroke="#8a6d3b" stroke-width="4"')+P('M-48 -30 L0 6 L48 -30','#8a6d3b',4)+R(24,-22,16,18,'#d9452b',2)+'</g>'
svg('l1f-post',BENCH+R(220,40,130,170,'#c0392b',26)+R(245,75,80,14,'#222',6)+R(250,110,70,40,'#f2e3c6',4)+P('M262 124 h46 M262 138 h32','#8a6d3b',4)+env(95,80,-12)+env(115,165,8)+env(196,80,18),'#f3ebdd')
# 7: güneş
def rays(c):return ''.join(P(f'M{200+92*math.cos(i*math.pi/6):.0f} {115+92*math.sin(i*math.pi/6):.0f} L{200+108*math.cos(i*math.pi/6):.0f} {115+108*math.sin(i*math.pi/6):.0f}',c,6) for i in range(12))
land=P('M0 225 Q100 205 200 228 T400 222 V260 H0z',f='#2f4a3a')
svg('l1g-part',rays('#f2c94c')+C(200,115,75,'#ffd34d')+C(262,90,62,'#5b8fc9')+land,'#5b8fc9')
svg('l1g-total',''.join(C(200,115,r,'#ffffff',f'opacity="{o}"') for r,o in ((112,.12),(96,.2),(84,.4)))+C(200,115,78,'#0b0f1e')+''.join(C(x,y,2.5,'#fff') for x,y in ((40,40),(80,110),(340,50),(360,150),(50,180)))+land,'#1d2b4a')
cloud=lambda x,y,c:C(x,y,34,c)+C(x+40,y-20,42,c)+C(x+86,y,36,c)+R(x-10,y,116,34,c,17)
svg('l1g-cloud',C(200,95,55,'#e9d98a')+cloud(70,120,'#a8b0ba')+cloud(200,105,'#8f98a3')+cloud(135,150,'#bcc3cb')+land,'#c5ccd4')
# 8: hediyeler
bow=lambda x,y:P(f'M{x} {y} q-34 -30 -36 -4 q4 20 36 4 q34 -30 36 -4 q-4 20 -36 4 M{x} {y} l-16 30 M{x} {y} l16 30','#d9452b',7)
spiral='M'+' L'.join(f'{200+(4+t*4.6)*math.cos(t):.1f} {135+(4+t*4.6)*math.sin(t):.1f}' for t in [i*0.2 for i in range(90)])
svg('l1h-fossil',BENCH+P('M70 150 Q80 40 210 35 Q330 45 335 145 Q320 225 190 228 Q85 220 70 150Z','#8d7a63',4,'#c2ae91')+P(spiral,'#6f5338',7)+''.join(P(f'M{200+(4+t*4.6)*math.cos(t):.0f} {135+(4+t*4.6)*math.sin(t):.0f} L{200+(4+(t-6.28)*4.6)*math.cos(t):.0f} {135+(4+(t-6.28)*4.6)*math.sin(t):.0f}','#8d6e4c',3) for t in [7+i*0.55 for i in range(20)])+bow(330,45),'#f3ebdd')
stars=[(95,80),(140,60),(175,100),(225,85),(250,130),(300,110),(310,170),(120,170),(170,150)]
svg('l1h-map',R(50,25,300,210,'#8d6e4c',6)+R(64,39,272,182,'#1d2b4a')+P('M95 80 L140 60 L175 100 L225 85 M175 100 L170 150 L120 170 M250 130 L300 110 L310 170','#9fc4f0',3)+''.join(C(x,y,6,'#ffe27a') for x,y in stars)+''.join(C(x,y,2,'#fff') for x,y in ((90,130),(210,190),(280,60),(200,50),(320,200),(150,200)))+bow(350,28),'#f3ebdd')
leaf=lambda a,l,c:f'<g transform="translate(200,160) rotate({a})">'+E(0,-l/2,20,l/2,c)+P(f'M0 0 V{-l+10}','#2f6a34',3)+'</g>'
svg('l1h-plant',BENCH+''.join(leaf(a,l,c) for a,l,c in ((-70,100,'#4f9a4a'),(70,100,'#4f9a4a'),(-36,128,'#5aa856'),(36,128,'#5aa856'),(0,140,'#3f8a45')))+P('M145 155 H255 L240 228 H160Z',f='#c96f4a')+R(138,150,124,18,'#a95a3a',5)+bow(200,188),'#f3ebdd')
# Konuşma: gece tek başına / gündüz birlikte
def flaskS(x,y,c):return P(f'M{x-5} {y-30} h10 v12 l12 18 q2 5 -4 5 h-26 q-6 0 -4 -5 l12 -18z','#cfe3ea',3,c)
svg('s-1',R(0,205,400,55,'#2c3444')+R(250,20,125,85,'#0f1730',4,'stroke="#8a94a0" stroke-width="6"')+C(345,48,14,'#f2f2c4')+C(275,45,2,'#fff')+C(305,78,2,'#fff')
 +R(28,48,120,8,'#6b7785')+flaskS(50,48,'#5dbb63')+flaskS(90,48,'#e5649a')+flaskS(128,48,'#5cc3e0')+P('M108 60 L250 165 H40Z',f='#ffe9a030')
 +person(215,92,1.25,skin='b',hair='bun',hc='#2a1c12',top='#f4f4f4',arms='left',smile=False)
 +R(20,170,360,14,'#8a94a0',3)+R(35,184,12,70,'#5b6472')+R(352,184,12,70,'#5b6472')+P('M70 170 h60 M100 170 v-30 q0 -44 36 -54','#3b3f45',8)+P('M122 74 l36 6 l-12 24z',f='#ffd34d')
 +flaskS(300,170,'#5cc3e0')+flaskS(340,170,'#f2b134')+R(150,160,46,10,'#fff',2),'#46526b')
tree=lambda x,y:R(x-6,y,12,150-y,'#6f5338')+C(x,y-8,30,'#4f9a4a')+C(x-18,y+8,20,'#5cab55')+C(x+18,y+8,20,'#5cab55')
jar=lambda x,y:R(x-9,y-14,18,28,'#dff3fb',4,'stroke="#55707c" stroke-width="2"')+R(x-7,y,14,12,'#7fb78a')+R(x-10,y-19,20,7,'#2f6690',2)
svg('s-2',R(0,140,400,120,'#8fc46a')+C(350,40,24,'#ffd34d')+tree(40,85)+tree(105,100)+tree(300,95)
 +P('M0 215 Q100 190 200 215 T400 205 V260 H0z',f='#5cc3e0')+P('M30 238 q14 -8 28 0 t28 0 M250 232 q14 -8 28 0 t28 0','#fff',4)
 +person(95,100,.95,skin='a',hair='cap',hc='#d9452b',top='#f2b134',legs='#3b4a63',arms='right')+jar(135,160)
 +person(195,90,1,skin='d',hair='short',hc='#1f1610',top='#7d4fa0',legs='#333',arms='hold')+R(177,152,36,44,'#fff',3,'stroke="#8d6e4c" stroke-width="4"')+P('M184 165 h22 M184 175 h22 M184 185 h14','#6b7785',3)
 +person(300,104,.95,skin='c',hair='long',hc='#3a2a1d',top='#2f8f5b',legs='#3b4a63',arms='left')+P('M262 158 L245 225','#8d5a3b',6)+E(244,226,15,6,'none','stroke="#8d5a3b" stroke-width="4"'),'#cfe9f6')
