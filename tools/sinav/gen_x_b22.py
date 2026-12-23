#!/usr/bin/env python3
"""B2 Sınav 2 çizimleri: ../../img/pet/xb22-*.svg (yazısız; rakamlar çizgiyle)"""
import os,math
H_=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(H_,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
# gen_svg.py'deki yardımcılar (kopya; import dosya yazdığı için kullanılmıyor)
SK={'a':'#f0c9a0','b':'#e0ac7e','c':'#c98b5e','d':'#8d5a3b'}
def head(hair,hc,skin,smile=True):
    h={'short':f'<path d="M-17 18 q17 -26 34 0 q-4 -14 -17 -14 q-13 0 -17 14z" fill="{hc}"/>',
       'long':f'<path d="M-19 26 q-2 -30 19 -30 q21 0 19 30 q-6 -18 -19 -18 q-13 0 -19 18z" fill="{hc}"/><path d="M-19 24 q-4 22 2 32 M19 24 q4 22 -2 32" stroke="{hc}" stroke-width="7" fill="none"/>',
       'bun':f'<circle cx="0" cy="-2" r="8" fill="{hc}"/><path d="M-17 20 q17 -28 34 0 q-4 -14 -17 -14 q-13 0 -17 14z" fill="{hc}"/>',
       'bald':f'<path d="M-17 22 q-2 -6 0 -10 M17 22 q2 -6 0 -10" stroke="{hc}" stroke-width="5" fill="none"/>'}[hair]
    face=f'<circle cx="0" cy="22" r="17" fill="{skin}"/>'
    eyes='<circle cx="-6" cy="21" r="2" fill="#222"/><circle cx="6" cy="21" r="2" fill="#222"/>'
    mouth='<path d="M-6 29 q6 5 12 0" stroke="#7a3e2b" stroke-width="2" fill="none"/>' if smile else '<path d="M-5 30 h10" stroke="#7a3e2b" stroke-width="2"/>'
    return face+h+eyes+mouth
def person(x,y,s=1,skin='b',hair='short',hc='#3a2a1d',top='#4a7bd1',legs=None,arms='down',smile=True,extra=''):
    sk=SK.get(skin,skin)
    body=f'<path d="M-24 92 q0 -46 24 -46 q24 0 24 46z" fill="{top}"/>'
    A={'down':'M-21 60 l-8 30|M21 60 l8 30','forward':'M-21 60 l-6 30|M21 60 l6 30','up':'M-21 58 l-14 -26|M21 58 l14 -26',
       'right':'M-21 60 l-6 30|M21 58 l26 14','left':'M-21 58 l-26 14|M21 60 l6 30','hold':'M-21 60 l10 24|M21 60 l-10 24'}[arms].split('|')
    arm=''.join(f'<path d="{a}" stroke="{sk}" stroke-width="8" stroke-linecap="round"/>' for a in A)
    lg=f'<rect x="-18" y="90" width="14" height="44" rx="5" fill="{legs}"/><rect x="4" y="90" width="14" height="44" rx="5" fill="{legs}"/><rect x="-21" y="128" width="18" height="8" rx="3" fill="#333"/><rect x="3" y="128" width="18" height="8" rx="3" fill="#333"/>' if legs else ''
    return f'<g transform="translate({x},{y}) scale({s})">{lg}{body}{arm}{head(hair,hc,sk,smile)}{extra}</g>'
def svg(n,s,bg='#f6efe4'):
    open(os.path.join(OUT,'xb22-'+n+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{s}</svg>\n')
R=lambda x,y,w,h,c,rx=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
E=lambda x,y,a,b,c,e='':f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>'
P=lambda d,s='none',w=0,f='none':f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round"/>'
FL=lambda c='#c9a77c',y=210:R(0,y,400,260-y,c)
WALLET=lambda x,y,s=1:f'<g transform="translate({x},{y}) scale({s})">'+R(0,0,60,40,'#7a4a24',6)+R(34,12,26,16,'#5f3818',4)+C(42,20,3,'#f2c94c')+'</g>'
SHELF=lambda x,y,w,rows:''.join(''.join(R(x+i*13,y+r*48+(i*5%3)*3,10,38-(i*5%3)*3,('#d9452b','#2f6fd1','#f2c94c','#5dbb63','#7d4fa0')[(i+r)%5],1) for i in range(int(w/13)))+R(x-4,y+r*48+38,w+6,7,'#6f5338') for r in range(rows))

# 1 cüzdan: posta / polis / kütüphane
svg('l1a-post',FL('#bfb6a6')+R(230,60,90,160,'#d9342b',40)+R(248,100,54,10,'#4a1410',4)+R(252,135,46,34,'#fff',3)+person(120,70,1.1,legs='#3b4a63',arms='right')
 +R(160,120,66,46,'#e8c98a',3)+P('M160 122 l33 24 l33 -24','#8d6e4c',3)+R(205,126,14,12,'#2f6fd1'),'#cfe9f6')
svg('l1a-police',R(0,0,400,210,'#dbe4ee')+FL('#9aa3ad')+P('M280 30 l36 12 v30 q0 34 -36 52 q-36 -18 -36 -52 v-30z','#1f3a68',4,'#2f5597')+P('M280 52 l7 15 16 2 -12 11 3 16 -14 -8 -14 8 3 -16 -12 -11 16 -2z',f='#f2c94c')
 +person(280,100,1,'c',top='#1f3a68',arms='left',extra=R(-18,-2,36,11,'#1f3a68',3)+C(0,4,3,'#f2c94c'))+person(95,85,1.05,arms='right')+R(30,170,340,60,'#5a6b85',4)+R(30,164,340,12,'#3f4d63',3)+WALLET(162,130,.9))
svg('l1a-library',R(0,0,400,210,'#efe6d6')+FL()+SHELF(20,20,120,3)+SHELF(260,20,120,3)+person(200,72,1.05,'a','bun','#6b4a2b','#5fb38a')+R(80,160,240,70,'#8d6e4c',4)+R(72,152,256,14,'#6f5338',3)
 +R(98,136,46,10,'#2f6fd1')+R(102,126,42,10,'#d9452b')+R(96,146,52,8,'#5dbb63')+WALLET(215,120,.8))
# 2 sakinleşmek: köpek / müzik / kek
dog=lambda x,y:E(x,y,44,24,'#b9803f')+''.join(R(x+d,y+12,9,30,'#b9803f',4) for d in (-34,-16,14,30))+C(x+46,y-20,19,'#b9803f')+E(x+36,y-24,7,17,'#7a4a24')+C(x+52,y-24,3,'#222')+C(x+64,y-16,5,'#222')+P(f'M{x-42} {y-8} q-22 -8 -18 -26','#b9803f',9)
tree=lambda x:R(x-7,90,14,120,'#6f5338')+C(x,78,36,'#4f9a4a')+C(x-22,94,24,'#5cab55')+C(x+22,94,24,'#5cab55')
svg('l1b-dog',FL('#8fc46a',185)+tree(55)+tree(350)+C(300,35,20,'#ffd34d')+person(130,68,1.05,'b','long','#3a2a1d','#e5649a',legs='#3b4a63',arms='right')+P('M180 142 Q215 150 262 186','#d9342b',4)+dog(255,192),'#cfe9f6')
note=lambda x,y:C(x,y,8,'#7d4fa0')+P(f'M{x+7} {y} v-30 q10 4 14 14','#7d4fa0',4)
svg('l1b-music',FL('#b9a58c')+R(70,120,260,90,'#8a7fb5',24)+R(55,160,290,56,'#746aa0',18)+person(200,62,1.15,'b','long','#3a2a1d','#e5649a',arms='hold',extra=P('M-21 22 q0 -36 21 -36 q21 0 21 36','#222',6)+R(-27,14,11,20,'#222',5)+R(16,14,11,20,'#222',5))+note(75,80)+note(110,50)+note(300,60)+note(335,95),'#e9e4f1')
svg('l1b-bake',FL()+R(285,60,95,150,'#cfd6de',8)+R(297,100,71,60,'#3b3f45',5)+R(303,108,59,42,'#f2994a',3)+C(305,78,6,'#555')+C(332,78,6,'#555')+C(359,78,6,'#555')
 +person(140,58,1.15,'b','long','#3a2a1d','#e5649a',arms='forward',extra=R(-13,54,26,38,'#fff',3))+R(20,168,255,14,'#8d6e4c',3)+R(40,182,10,60,'#6f5338')+R(245,182,10,60,'#6f5338')
 +P('M95 138 h80 q-4 32 -40 32 q-36 0 -40 -32z','#999',2,'#e8eef2')+P('M140 140 l34 -44','#8a94a0',5)+E(45,160,14,10,'#fff3d0','stroke="#c9a77c" stroke-width="2"')+E(70,162,13,9,'#fff3d0','stroke="#c9a77c" stroke-width="2"')+R(200,130,34,38,'#fff',4,'stroke="#bbb"')+R(205,120,24,12,'#f2c94c'),'#fbeee6')
# 3 hediye: ağaç / çiçek / çikolata
lem=lambda x,y:E(x,y,9,12,'#f5d327')
svg('l1c-tree',FL('#d8c3a5')+R(194,120,12,70,'#6f5338')+C(200,85,55,'#3f8a4b')+C(160,108,32,'#4f9a4a')+C(240,108,32,'#4f9a4a')+''.join(lem(x,y) for x,y in [(172,75),(215,60),(238,100),(190,105),(155,112),(210,125)])+P('M155 185 h90 l-12 52 h-66z','#8d5a3b',3,'#c9693f')+R(148,176,104,14,'#b55a33',4),'#eaf3ee')
fl=lambda x,y,c:''.join(C(x+dx,y+dy,11,c) for dx,dy in [(0,-13),(12,-4),(8,11),(-8,11),(-12,-4)])+C(x,y,8,'#f2c94c')
svg('l1c-flowers',P('M140 75 L190 200 M200 55 L200 200 M262 80 L212 200 M168 115 L195 200 M236 118 L206 200','#3f8a4b',6)+P('M135 135 L200 240 L265 135 q-65 40 -130 0z','#c98fb0',3,'#f3c6da')+P('M175 196 q25 14 50 0','#d9342b',8)+fl(140,75,'#d9452b')+fl(200,55,'#e5649a')+fl(262,80,'#7d4fa0')+fl(168,112,'#fff')+fl(236,115,'#d9452b'),'#eaf3ee')
svg('l1c-choc',R(70,60,260,160,'#8e2f43',12)+R(84,74,232,132,'#f3e2c4',6)+''.join((C(x,y,23,c) if (i+j)%2 else R(x-22,y-20,44,40,c,8))+P(f'M{x-12} {y-4} q12 -10 24 2','#f3e2c4',3) for i,x in enumerate((116,172,228,284)) for j,(y,c) in enumerate(((106,'#5f3818'),(172,'#8a5a32'))))
 +P('M200 60 q-50 -45 -55 -10 q10 18 55 10 q45 8 55 -10 q-5 -35 -55 10z','#c99a2e',3,'#f2c94c'),'#f6e6ea')
# 4 tanışma: yemek kursu / ofis / tren
apron=lambda:R(-13,54,26,38,'#fff',3)
hat=C(-9,-4,10,'#fff')+C(9,-4,10,'#fff')+C(0,-9,11,'#fff')+R(-15,-2,30,12,'#fff')
svg('l1d-cook',FL()+R(150,20,100,70,'#bfe3f5',4)+person(120,68,1.1,legs=None,arms='right',extra=apron()+hat)+person(280,68,1.1,'c','long','#1f1610','#e5649a',arms='left',extra=apron()+hat)
 +R(20,165,360,14,'#8d6e4c',3)+R(20,179,360,60,'#b98a5c')+R(172,132,56,34,'#8a94a0',6)+R(160,136,14,6,'#555')+R(226,136,14,6,'#555')+P('M185 122 q-8 -10 0 -20 M203 122 q-8 -10 0 -20','#bbb',4)+C(70,155,11,'#d9452b')+C(92,157,10,'#5dbb63')+P('M305 162 l40 -8','#f28c38',10),'#fbeee6')
lap=lambda x,y:R(x,y,56,36,'#3b3f45',3)+R(x+4,y+4,48,28,'#9fd3f0')+R(x-6,y+36,68,6,'#555')
svg('l1d-office',FL('#cfd6de')+R(30,20,90,60,'#d6ecf8',4)+R(280,20,90,60,'#d6ecf8',4)+R(170,28,60,40,'#fff',3)+P('M180 58 l14 -12 l10 6 l16 -18','#d9452b',4)
 +person(110,70,1.05,arms='right',extra=P('M-4 46 l4 30 l4 -30z',f='#d9342b'))+person(290,70,1.05,'c','long','#1f1610','#7a8899',arms='left')+R(20,160,360,14,'#b9c2cc',3)+R(40,174,10,70,'#8a94a0')+R(350,174,10,70,'#8a94a0')+lap(60,118)+lap(284,118)+R(190,138,16,22,'#fff',2,'stroke="#999"'),'#eef1f4')
seat=lambda x:R(x,100,80,140,'#2f6690',16)
svg('l1d-train',R(0,0,400,260,'#e3e8ec')+''.join(R(x,25,150,105,'#bfe3f5',14,'stroke="#8a94a0" stroke-width="7"')+P(f'M{x+5} 105 q35 -38 70 -8 q35 -28 70 0 v28 h-140z',f='#8fc46a') for x in (30,220))+seat(70)+seat(250)+person(110,90,1.1,arms='right')+person(290,90,1.1,'c','long','#1f1610','#e5649a',arms='left')+FL('#9aa3ad',220))
# 5 varış saati (kol yönleri hesaplanır)
def clock(h,m):
    s=C(200,130,108,'#fff','stroke="#2b3a4a" stroke-width="10"')
    for i in range(12):
        a=math.radians(i*30);s+=P(f'M{200+84*math.sin(a):.1f} {130-84*math.cos(a):.1f} L{200+95*math.sin(a):.1f} {130-95*math.cos(a):.1f}','#2b3a4a',8 if i%3==0 else 4)
    for ang,L,w in (((h%12+m/60)*30,52,12),(m*6,82,7)):
        a=math.radians(ang);s+=P(f'M200 130 L{200+L*math.sin(a):.1f} {130-L*math.cos(a):.1f}','#222',w)
    return s+C(200,130,9,'#d9342b')
for n,h,m in (('730',7,30),('700',7,0),('800',8,0)):svg('l1e-'+n,clock(h,m),'#e9eef2')
# 6 alışkanlık: yatakta telefon / kahve / tırnak
svg('l1f-phone',R(40,110,22,130,'#6f5338',4)+R(55,175,320,45,'#fff',8)+R(70,155,80,34,'#e9eef2',14)+person(125,90,1.0,hair='short',top='#7a8899',arms='forward',smile=False)+R(100,170,275,56,'#4a6fa5',16)
 +R(148,128,30,50,'#222',5)+R(152,133,22,38,'#bfe9ff')+P('M180 140 l22 -10 M182 155 h24','#fff3a0',4)+C(330,50,22,'#f2f2c4')+C(341,43,20,'#1d2b4a')+C(260,40,3,'#fff')+C(200,70,3,'#fff')+C(100,35,3,'#fff'),'#1d2b4a')
svg('l1f-coffee',R(0,190,400,70,'#8d6e4c')+P('M255 110 q55 0 45 40 q-8 28 -55 24','#2f6690',16)+P('M130 90 h140 l-10 100 q-60 24 -120 0z','#1f4a68',3,'#2f6690')+E(200,90,70,14,'#5f3818','stroke="#1f4a68" stroke-width="5"')+P('M170 70 q-16 -18 0 -36 M200 66 q-16 -20 0 -44 M230 70 q-16 -18 0 -36','#a99',7)+E(80,205,15,10,'#5f3818')+E(110,218,15,10,'#5f3818')+E(325,208,15,10,'#5f3818')+P('M70 205 q10 -6 20 0 M100 218 q10 -6 20 0 M315 208 q10 -6 20 0','#c9a77c',2),'#fbeee6')
svg('l1f-nails',person(200,30,2.3,'a',top='#5fb38a',arms='down',smile=False)+R(176,92,48,20,'#f0c9a0')
 +P('M262 250 L235 140','#e8b98c',34)+E(228,122,30,26,'#f0c9a0','stroke="#c98b5e" stroke-width="3"')+''.join(P(f'M{x} {y} L{x2} {y2}','#c98b5e',17)+P(f'M{x} {y} L{x2} {y2}','#f0c9a0',13) for x,y,x2,y2 in [(215,112,200,95),(228,108,220,98),(240,112,240,96)])
 +E(200,96,5,7,'#fbe3e0'),'#eaf3ee')
# 7 yer: kafe / kütüphane / mutfak
tbl=R(80,170,240,12,'#8d6e4c',3)+R(192,182,16,60,'#6f5338')
cup=lambda x,y:P(f'M{x} {y} h28 l-3 24 h-22z','#999',2,'#fff')+P(f'M{x+28} {y+5} q14 4 -2 12','#999',3)+P(f'M{x+10} {y-6} q-6 -8 0 -16','#aaa',3)
svg('l1g-cafe',FL('#c9a77c',215)+R(0,0,400,30,'#8e2f43')+''.join(P(f'M{x} 30 q25 24 50 0',f='#b0445a') for x in range(0,400,50))
 +R(280,90,100,125,'#8d5a3b')+R(292,98,46,40,'#cfd6de',5)+R(300,120,30,18,'#555')+person(355,75,.85,'d','bun','#1f1610','#f2b134')+person(60,115,.8,'a','short','#6b4a2b','#5fb38a',arms='forward')+person(190,68,1.1,'b','long','#3a2a1d','#e5649a',arms='forward')+tbl+lap(160,124)+cup(252,146),'#f6e6d4')
svg('l1g-lib',FL('#b9a58c',215)+SHELF(15,40,104,4)+SHELF(285,40,104,4)+person(200,68,1.1,'b','long','#3a2a1d','#e5649a',arms='forward')+tbl+R(150,152,50,18,'#fff',2,'stroke="#999"')+R(200,152,50,18,'#fff',2,'stroke="#999"')+R(262,160,44,10,'#2f6fd1')+R(268,150,38,10,'#d9452b')+R(94,120,8,50,'#555')+P('M74 122 h50 l-10 -22 h-30z',f='#2f8f5b'),'#efe6d6')
svg('l1g-kitchen',FL()+''.join(R(x,20,66,60,'#d9a066',4,'stroke="#8d5a3b" stroke-width="3"')+C(x+55,52,4,'#8d5a3b') for x in (110,180,250))+R(322,40,68,200,'#e9eef2',8,'stroke="#8a94a0" stroke-width="3"')+P('M322 110 h68 M334 75 v22 M334 125 v35','#8a94a0',4)
 +R(10,120,90,120,'#cfd6de',5)+E(40,120,20,5,'#333')+E(78,120,18,5,'#333')+R(24,96,34,24,'#d9452b',4)+person(200,68,1.1,'b','long','#3a2a1d','#e5649a',arms='forward')+tbl+lap(172,124)+C(120,160,10,'#d9452b')+C(140,162,9,'#f2c94c'),'#fbf3e0')
# 8 armağan: kupa / yemek / sinema bileti
svg('l1h-mug',R(0,200,400,60,'#c9a77c')+P('M248 110 q62 -2 52 40 q-8 30 -54 28','#d9452b',18)+P('M130 80 h120 v110 q0 22 -22 22 h-76 q-22 0 -22 -22z','#a12f22',3,'#d9452b')+P('M190 120 q-28 -26 -38 0 q-6 22 38 48 q44 -26 38 -48 q-10 -26 -38 0z',f='#fff')+P('M70 60 l12 12 M330 55 l-12 12 M60 130 h18 M340 110 h-18','#f2b134',6),'#eaf3ee')
svg('l1h-meal',R(0,0,400,260,'#5a2f3d')+E(200,190,185,62,'#fff')+E(200,170,78,36,'#e9eef2','stroke="#b9c2cc" stroke-width="3"')+E(182,164,30,16,'#a9612f')+C(226,162,11,'#5dbb63')+C(218,180,10,'#5dbb63')+C(244,176,9,'#f28c38')
 +P('M88 140 v62 M76 140 v20 q12 10 24 0 v-20','#8a94a0',5)+P('M305 202 v-62 q18 14 0 36','#8a94a0',6)+P('M110 45 h46 q0 40 -23 40 q-23 0 -23 -40z M133 85 v36 M118 122 h30','#e9eef2',4)+P('M114 58 h38 q-4 22 -19 22 q-15 0 -19 -22z',f='#b0223c')+R(268,90,12,45,'#fff')+E(274,78,7,13,'#f2b134'))
tk=lambda x,y,a,c:f'<g transform="translate({x},{y}) rotate({a})">'+P('M0 0 h190 v30 a14 14 0 0 0 0 28 v30 h-190 v-30 a14 14 0 0 0 0 -28z','#8d5a3b',3,c)+P('M140 6 v76','#8d5a3b',3).replace('fill="none"','fill="none" stroke-dasharray="6 6"')+P('M70 22 l7 15 16 2 -12 11 3 16 -14 -8 -14 8 3 -16 -12 -11 16 -2z',f='#d9452b')+'</g>'
clap=R(285,165,90,62,'#222',4)+''.join(P(f'M{x} 150 h15 l-9 15 h-15z',f='#fff' if i%2 else '#222') for i,x in enumerate(range(294,384,15)))
svg('l1h-cinema',tk(80,55,-12,'#f7d774')+tk(105,120,8,'#f2b134')+clap+''.join(C(x,y,13,'#fff8dc','stroke="#d9b45a" stroke-width="2"') for x,y in [(40,200),(62,188),(84,204),(55,215),(72,220)])+P('M30 215 h66 l-8 40 h-50z','#8e2f43',3,'#d9452b'),'#2b3a4a')
# Konuşma 1: komşular yaşlı adamın torbalarını taşıyor
bag=lambda x,y:P(f'M{x+8} {y} q10 -20 20 0','#8d5a3b',4)+R(x,y,36,40,'#d9a066',4)+C(x+10,y-3,7,'#d9452b')+P(f'M{x+24} {y} l6 -18','#4f9a4a',6)
svg('s-1',FL('#c9b79a')+R(225,40,140,170,'#c9693f')+P('M215 45 L295 0 L375 45z',f='#8e2f43')+R(268,95,60,115,'#5f3818',3)+C(316,155,4,'#f2c94c')+R(238,70,26,34,'#bfe3f5')+tree(30)
 +person(105,76,1.05,'a','bald','#ccc','#7a8899',legs='#555',arms='down',extra=P('M-30 90 v46','#6f5338',5))+person(180,74,1.05,'c','long','#1f1610','#5fb38a',legs='#3b4a63',arms='down')+bag(135,170)+bag(200,170)
 +person(292,76,1.02,'b','short','#3a2a1d','#4a7bd1',legs='#3b4a63',arms='left'),'#cfe9f6')
# Konuşma 2: otobüste herkes telefonda, yaşlı kadın ayakta
ph=R(-9,66,18,28,'#222',3)+R(-6,69,12,20,'#bfe9ff')
sit=lambda x,sk,hr,hc,top:R(x-34,88,68,128,'#2f6690',14)+person(x,98,1,sk,hr,hc,top,arms='hold',smile=False,extra=ph)+R(x-26,188,52,20,'#3b4a63',8)+R(x-22,206,16,32,'#3b4a63')+R(x+6,206,16,32,'#3b4a63')
svg('s-2',R(0,0,400,26,'#c2ccd4')+''.join(R(x,36,112,70,'#bfe3f5',10,'stroke="#8a94a0" stroke-width="5"') for x in (10,140,270))+P('M0 32 H400','#f2b134',7)+FL('#9aa3ad',225)
 +sit(52,'b','short','#3a2a1d','#e8743b')+sit(130,'d','long','#1f1610','#7d4fa0')+sit(350,'c','short','#1f1610','#2f8f5b')
 +P('M262 30 V232','#f2b134',8)+person(225,90,1.05,'a','bun','#d5d5d5','#8e2f43',legs='#555',arms='right',smile=False),'#e3e8ec')
