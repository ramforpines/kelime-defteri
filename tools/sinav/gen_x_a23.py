#!/usr/bin/env python3
"""A2 Sınav 3 (Eski zamanlar ve eşyalar) çizimleri. Çıktı: ../../img/pet/xa23-*.svg"""
import os, io, math, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','img','pet')
def svg(n,s,bg='#f6efe4'):open(os.path.join(OUT,'xa23-'+n+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{s}</svg>\n')
R=lambda x,y,w,h,c,rx=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
E=lambda x,y,a,b,c,e='':f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>'
P=lambda d,s='none',w=0,f='none':f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round"/>'
FL=lambda y=210,c='#c9a77c':R(0,y,400,260-y,c)
WOOD,DARK='#a9713f','#6f4a2a'
# 1 kamera, radyo, telefon
svg('l1a-camera',FL()+P('M104 100 Q60 30 130 62 M296 100 Q340 30 270 62',DARK,7)+R(90,80,220,140,'#3b3f45',16)+R(90,108,220,84,'#8d5a3b')+R(118,58,60,26,'#2b2f36',5)+R(250,66,30,16,'#c0c6cc',4)+C(200,148,52,'#c0c6cc')+C(200,148,38,'#22262b')+C(200,148,22,'#4a7bd1')+C(190,138,7,'#fff')+R(268,90,26,14,'#cfe9f6',2))
svg('l1a-radio',FL()+P('M290 78 L350 18','#555',5)+C(350,18,5,'#555')+R(70,76,260,144,WOOD,22)+R(92,98,130,100,'#e8d9b5',10)+''.join(P(f'M{x} 108 V188',DARK,5) for x in range(108,212,18))+R(240,100,70,34,'#fff6d8',4)+P('M276 104 V130','#d9452b',3)+C(258,172,17,'#2b2f36')+C(296,172,17,'#2b2f36'))
svg('l1a-phone',FL()+P('M90 218 L120 130 Q200 104 280 130 L310 218 Z',f='#2b2f36')+C(200,170,40,'#e9e4d8')+''.join(C(200+28*math.cos(a*math.pi/5),170+28*math.sin(a*math.pi/5),6,'#2b2f36') for a in range(1,10))+C(200,170,10,'#c0392b')+R(168,108,14,20,'#2b2f36')+R(218,108,14,20,'#2b2f36')+P('M100 96 Q200 40 300 96','#2b2f36',24)+R(74,82,52,36,'#2b2f36',14)+R(274,82,52,36,'#2b2f36',14)+P('M90 118 q-40 30 0 50 q30 14 14 34','#555',5))
# 2 anahtar: çaydanlık, çekmece, bot
def key(x,y,s=1):return f'<g transform="translate({x},{y}) scale({s})">'+C(0,0,15,'none','stroke="#e0a800" stroke-width="9"')+P('M15 0 H66 M50 0 V16 M64 0 V20','#e0a800',9)+'</g>'
svg('l1b-teapot',FL()+P('M112 130 Q56 118 60 82','#3c7fb1',18)+P('M282 120 q62 6 40 56 q-12 24 -46 20','#3c7fb1',14)+P('M110 112 H290 Q306 214 200 216 Q94 214 110 112 Z',f='#4a93c9')+E(200,112,90,18,'#1f3f5c')+key(182,88,1.05)+E(300,52,52,12,'#4a93c9')+C(300,36,9,'#1f3f5c'))
svg('l1b-drawer',R(60,40,280,200,WOOD,8)+R(76,54,248,44,'#8a5a32',5)+C(200,76,8,'#e8d9b5')+R(76,186,248,44,'#8a5a32',5)+C(200,208,8,'#e8d9b5')+P('M76 108 H324 L356 160 H44 Z',DARK,4,'#e8d3a8')+key(150,134,1.4)+R(44,160,312,36,'#b98247',4)+C(200,178,9,'#e8d9b5'))
svg('l1b-boot',FL()+P('M130 50 H226 L232 140 Q238 160 296 168 Q326 176 322 214 H128 Z',DARK,5,'#8d5a3b')+E(178,50,48,14,'#3a2718')+'<g transform="translate(178,8) rotate(90)">'+key(0,0,1)+'</g>'+P('M130 50 Q178 78 226 50','#8d5a3b',16)+R(126,208,200,18,'#3a2718',6)+P('M224 92 l-30 10 M226 116 l-32 10 M230 140 l-32 8','#f2c94c',6))
# 3 saatler
def clock(h,m):
    s=C(200,126,104,'#fffdf7',f'stroke="{DARK}" stroke-width="14"')
    for i in range(12):
        a=i*math.pi/6;r=76 if i%3==0 else 84
        s+=P(f'M{200+r*math.sin(a):.1f} {126-r*math.cos(a):.1f} L{200+92*math.sin(a):.1f} {126-92*math.cos(a):.1f}','#333',6 if i%3==0 else 3)
    for ang,l,w in (((h%12+m/60)*30,46,11),(m*6,78,6)):
        a=math.radians(ang);s+=P(f'M200 126 L{200+l*math.sin(a):.1f} {126-l*math.cos(a):.1f}','#222',w)
    return s+C(200,126,8,'#d9452b')
for n,h,m in (('245',2,45),('215',2,15),('315',3,15)):svg('l1c-'+n,clock(h,m),'#e9dcc6')
# 4 lamba, ayna, vazo
svg('l1d-lamp',E(200,88,110,70,'#fff2b8')+table(70,208,260)+E(200,202,48,10,DARK)+P('M200 200 V110',DARK,12)+C(200,164,20,WOOD)+P('M160 44 H240 L272 124 H128 Z','#b5562f',4,'#e8743b'))
svg('l1d-mirror',FL(228)+E(200,116,84,108,'#d4a62a')+E(200,116,66,90,'#cfe9f6')+P('M162 92 L200 52 M164 126 L224 64','#fff',9)+C(200,14,10,'#d4a62a')+C(116,116,9,'#d4a62a')+C(284,116,9,'#d4a62a'),'#cdb9a0')
svg('l1d-vase',table(70,210,260)+P('M178 98 C178 130 130 140 140 175 Q150 212 200 212 Q250 212 260 175 C270 140 222 130 222 98 L232 82 H168 Z','#2f6690',4,'#4a93c9')+P('M148 166 q26 -16 52 0 t52 0','#fff',6)+''.join(P(f'M200 84 Q{(x+200)/2} 60 {x} {y}','#4f9a4a',5)+C(x,y,17,c)+C(x,y,6,'#f2c94c') for x,y,c in ((140,46,'#e5649a'),(200,28,'#d9452b'),(262,48,'#7d4fa0'))))
# 5 yürüme, bisiklet, at
sky=C(345,40,22,'#ffd34d')+R(0,196,400,64,'#9ccf6b')+R(0,206,400,26,'#d9c29a')
house=R(16,130,70,66,'#e8d3a8')+P('M8 132 L51 96 L94 132 Z',f='#b5562f')+R(40,160,22,36,DARK)
girl=lambda x,y,s,arms='down',legs=None:person(x,y,s,skin='a',hair='long',hc='#7a4a24',top='#e5649a',arms=arms,legs=legs)
bag=lambda x,y:R(x,y,26,34,'#8a2f22',6)
svg('l1e-walk',sky+house+bag(178,128)+girl(214,82,1.05,'right')+P('M208 176 L180 224 M222 176 L254 218','#3b4a63',17)+P('M180 224 h-14 M254 218 h16','#333',11),'#cfe9f6')
wheel=lambda x:C(x,194,36,'none','stroke="#222" stroke-width="7"')+C(x,194,5,'#222')+P(f'M{x-30} 194 H{x+30} M{x} 164 V224','#999',2)
svg('l1e-bike',sky+house+wheel(150)+wheel(290)+P('M150 194 L190 146 L218 194 Z M190 146 H266 L218 194 M266 146 L290 194 M266 146 L260 126 h20 M190 146 l-6 -14 h-14 h28','#c0392b',7)+girl(196,66,.95,'right')+P('M192 146 L228 162 L218 196','#3b4a63',14),'#cfe9f6')
horse=R(132,128,150,56,'#8d5a3b',28)+P('M262 140 L298 80 L320 92 L290 164 Z',f='#8d5a3b')+P('M290 74 L342 96 L332 114 L296 102 Z',f='#8d5a3b')+P('M294 78 l2 -22 l14 18 Z',f='#8d5a3b')+P('M296 74 L268 134','#3a2718',9)+C(312,90,3,'#111')+P('M134 140 q-34 8 -30 52','#3a2718',12)+P('M150 176 l-8 46 M176 178 l4 44 M244 178 l-4 44 M268 172 l12 48','#8d5a3b',13)
svg('l1e-horse',sky+horse+girl(200,62,.85,'right')+P('M200 134 L226 154 L220 186','#3b4a63',14),'#cfe9f6')
# 6 oyuncaklar
shelf=R(0,206,400,16,'#8d6e4c')+R(0,222,400,38,'#e2d2b4')
svg('l1f-horse',shelf+P('M92 180 Q200 236 308 180','#c0392b',13)+P('M150 196 L162 148 M250 196 L238 148',WOOD,15)+R(136,112,128,48,WOOD,22)+P('M240 122 L268 62 L292 74 L268 146 Z',f=WOOD)+P('M262 56 L316 80 L306 98 L268 86 Z',f=WOOD)+P('M266 60 l2 -22 l14 18 Z',f=WOOD)+P('M266 58 L240 118','#3a2718',9)+C(284,74,4,'#111')+P('M140 124 q-34 4 -30 42','#3a2718',12)+R(174,106,48,20,'#2f6fd1',6),'#f6efe4')
w=lambda x,r:C(x,206-r,r,'#2b2f36')+C(x,206-r,r*.35,'#f2c94c')
svg('l1f-train',shelf+R(68,116,84,66,'#2f6fd1',6)+R(90,130,40,28,'#cfe9f6',3)+R(58,104,104,16,DARK,4)+R(150,138,110,44,'#d9452b',20)+R(228,96,22,46,'#2b2f36')+R(220,88,38,12,'#2b2f36',3)+C(196,138,15,'#f2c94c')+P('M258 182 L292 182 L260 152 Z',f=DARK)+R(68,170,196,16,WOOD)+w(92,23)+w(150,18)+w(214,18)+R(292,150,70,36,'#5dbb63',5)+w(308,14)+w(348,14)+P('M262 176 H292','#333',5),'#f6efe4')
svg('l1f-boat',R(0,0,400,206,'#f6efe4')+shelf+P('M200 176 V34','#6f4a2a',9)+P('M208 40 L304 150 H208 Z','#c9b99a',3,'#fffdf5')+P('M192 58 L112 150 H192 Z',f='#d9452b')+P('M84 162 H316 L272 206 H128 Z',DARK,4,WOOD)+P('M100 182 H300','#f2c94c',7),'#f6efe4')
# 7 kırık bacaklı sandalye, masa, saat
def chips(x,y):return P(f'M{x} {y} l-16 -8 M{x+4} {y-10} l-6 -16 M{x+22} {y} l16 -8','#d9452b',5)
svg('l1g-chair',FL(222)+R(146,26,16,120,DARK)+R(236,26,16,120,DARK)+R(146,40,106,22,WOOD,4)+R(146,78,106,18,WOOD,4)+R(140,138,120,20,WOOD,4)+R(146,158,15,66,DARK)+P('M244 158 L244 184',DARK,15)+P('M262 214 L322 226',DARK,15)+chips(234,198))
svg('l1g-table',FL(222)+R(50,100,300,26,WOOD,5)+R(72,126,20,100,DARK)+R(308,126,20,100,DARK)+P('M82 126 H318',DARK,10)+E(200,96,44,7,'#fff','stroke="#bbb" stroke-width="3"')+R(262,70,26,28,'#4a93c9',4))
svg('l1g-clock',FL(228)+R(140,20,120,208,WOOD,10)+P('M132 24 Q200 -8 268 24 Z',f=DARK)+C(200,76,42,'#fffdf7',f'stroke="{DARK}" stroke-width="6"')+P('M200 76 V48 M200 76 L220 88','#222',6)+R(166,132,68,80,'#e8d3a8',6)+P('M200 138 L214 182',DARK,5)+C(216,190,15,'#d4a62a'))
# 8 fotoğraflar (aynı çift, farklı hava)
def photo(n,sky,ground,back,front=''):
    cp=person(172,88,.9,skin='a',hair='short',hc='#3a2a1d',top='#2f6fd1',legs='#3b4a63',arms='right')+person(228,92,.87,skin='b',hair='long',hc='#7a4a24',top='#d9452b',legs='#7d4fa0',arms='left')
    svg(n,R(36,14,328,232,'#fff',6,'stroke="#c9b99a" stroke-width="3"')+R(50,28,300,204,sky)+R(50,184,300,48,ground)+back+cp+front,'#8d6e4c')
drops=''.join(P(f'M{62+(i*47)%280} {36+(i*31)%160} l-6 16','#2f6fb1',3) for i in range(30))
photo('l1h-rain','#9aa7b5','#7d8a78',E(100,54,42,18,'#66717e')+E(300,50,44,18,'#66717e')+drops,P('M200 140 V66','#333',5)+P('M112 92 Q200 6 288 92 Z',f='#2f8f5b')+E(110,218,34,6,'#a9c9e0')+E(292,222,40,6,'#a9c9e0'))
photo('l1h-sun','#8fd0f2','#9ccf6b',C(300,70,32,'#ffd34d')+''.join(P(f'M{300+40*math.cos(a*math.pi/4):.0f} {70+40*math.sin(a*math.pi/4):.0f} L{300+52*math.cos(a*math.pi/4):.0f} {70+52*math.sin(a*math.pi/4):.0f}','#ffb300',5) for a in range(8))+''.join(C(x,y,7,'#e5649a')+C(x,y,3,'#ffd34d') for x,y in ((80,204),(112,218),(296,206),(322,220))))
photo('l1h-snow','#b9c8d8','#f7fbfd',''.join(C(60+(i*53)%280,36+(i*37)%150,4,'#fff') for i in range(36))+C(96,190,24,'#fff')+C(96,156,17,'#fff')+C(90,153,3,'#222')+C(102,153,3,'#222')+P('M96 160 l16 4 l-16 3 Z',f='#e8743b')+P('M300 200 L326 130 L352 200 Z',f='#2f6b4a'))
# konuşma: iki karşıt aile akşamı
def fam(x,top,hair,hc,skin,s=1,arms='forward'):return person(x,96 if s==1 else 108,s,skin=skin,hair=hair,hc=hc,top=top,arms=arms)
svg('s-1',FL(214,'#b98f62')+R(20,30,70,90,'#fff6d8',4,f'stroke="{DARK}" stroke-width="6"')+C(55,66,18,'#c98b5e')+fam(100,'#7d4fa0','bun','#999','a')+fam(180,'#e8743b','short','#3a2a1d','b',.85)+fam(255,'#2f6fd1','short','#1f1610','b')+table(60,178,240)+R(120,168,118,12,'#f2c94c',2)+''.join(R(128+i*20,170,12,8,('#d9452b','#2f6fd1')[i%2]) for i in range(5))+R(316,128,70,58,WOOD,10)+R(324,138,36,38,'#e8d9b5',4)+C(372,146,6,'#222')+C(372,166,6,'#222')+table(306,186,90)+E(200,20,34,14,'#ffd34d')+P('M200 0 V10','#555',3),'#ead9bb')
svg('s-2',FL(214,'#9aa3ad')+R(18,52,104,68,'#22262b',5)+R(24,58,92,56,'#6fc3f0')+P('M62 72 l22 14 l-22 14 Z',f='#fff')+R(62,120,16,10,'#444')+R(20,130,104,8,'#555')+R(30,150,250,70,'#7f8fa6',18)+R(30,196,250,30,'#6b7a90',10)+person(66,146,.85,skin='a',hair='bun',hc='#999',top='#7d4fa0',arms='forward')+person(196,100,1,skin='b',hair='short',hc='#3a2a1d',top='#e8743b',arms='hold')+R(186,158,20,34,'#22262b',4)+R(189,162,14,24,'#9fd3f0')+person(310,92,1,skin='b',hair='short',hc='#1f1610',top='#2f6fd1',arms='forward')+table(260,188,110,'#c3c9d1')+R(280,154,60,36,'#3b3f45',4)+R(285,159,50,26,'#9fd3f0')+R(272,188,76,6,'#555'),'#dde6ee')
