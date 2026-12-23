#!/usr/bin/env python3
"""C1 Sınav 3 çizimleri → ../../img/pet/xc13-*.svg"""
import os,math
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','img','pet')
SK={'a':'#f0c9a0','b':'#e0ac7e','c':'#c98b5e','d':'#8d5a3b'}
def head(hair,hc,skin,smile=True):
    h={'short':f'<path d="M-17 18 q17 -26 34 0 q-4 -14 -17 -14 q-13 0 -17 14z" fill="{hc}"/>',
       'long':f'<path d="M-19 26 q-2 -30 19 -30 q21 0 19 30 q-6 -18 -19 -18 q-13 0 -19 18z" fill="{hc}"/><path d="M-19 24 q-4 22 2 32 M19 24 q4 22 -2 32" stroke="{hc}" stroke-width="7" fill="none"/>',
       'bun':f'<circle cx="0" cy="-2" r="8" fill="{hc}"/><path d="M-17 20 q17 -28 34 0 q-4 -14 -17 -14 q-13 0 -17 14z" fill="{hc}"/>',
       'bald':f'<path d="M-17 22 q-2 -6 0 -10 M17 22 q2 -6 0 -10" stroke="{hc}" stroke-width="5" fill="none"/>',
       'curly':''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{hc}"/>' for x,y in [(-13,10),(-5,4),(5,4),(13,10),(-16,18),(16,18)]),
       'helmet':f'<path d="M-20 18 q0 -24 20 -24 q20 0 20 24z" fill="{hc}"/><rect x="-23" y="15" width="46" height="5" rx="2" fill="{hc}"/>',
       'hood':f'<path d="M-21 34 q-4 -38 21 -38 q25 0 21 38 q-4 -26 -21 -26 q-17 0 -21 26z" fill="{hc}"/>',
       'cap':f'<path d="M-17 16 q17 -24 34 0z" fill="{hc}"/><rect x="0" y="12" width="24" height="5" rx="2" fill="{hc}"/>'}[hair]
    face=f'<circle cx="0" cy="22" r="17" fill="{skin}"/>'
    eyes='<circle cx="-6" cy="21" r="2" fill="#222"/><circle cx="6" cy="21" r="2" fill="#222"/>'
    mouth='<path d="M-6 29 q6 5 12 0" stroke="#7a3e2b" stroke-width="2" fill="none"/>' if smile else '<path d="M-5 30 h10" stroke="#7a3e2b" stroke-width="2"/>'
    return face+h+eyes+mouth
def person(x,y,s=1,skin='b',hair='short',hc='#3a2a1d',top='#4a7bd1',legs=None,arms='down',apron=False,smile=True,extra=''):
    sk=SK.get(skin,skin)
    body=f'<path d="M-24 92 q0 -46 24 -46 q24 0 24 46z" fill="{top}"/>'
    if apron:body+='<path d="M-12 52 h24 v42 h-24z" fill="#fff"/>'
    A={'down':'M-21 60 l-8 30|M21 60 l8 30','forward':'M-21 60 l-6 30|M21 60 l6 30','up':'M-21 58 l-14 -26|M21 58 l14 -26',
       'right':'M-21 60 l-6 30|M21 58 l26 14','left':'M-21 58 l-26 14|M21 60 l6 30','hold':'M-21 60 l10 24|M21 60 l-10 24'}[arms].split('|')
    arm=''.join(f'<path d="{a}" stroke="{sk}" stroke-width="8" stroke-linecap="round"/>' for a in A)
    lg=f'<rect x="-18" y="90" width="14" height="44" rx="5" fill="{legs}"/><rect x="4" y="90" width="14" height="44" rx="5" fill="{legs}"/><rect x="-21" y="128" width="18" height="8" rx="3" fill="#333"/><rect x="3" y="128" width="18" height="8" rx="3" fill="#333"/>' if legs else ''
    return f'<g transform="translate({x},{y}) scale({s})">{lg}{body}{arm}{head(hair,hc,sk,smile)}{extra}</g>'

def svg(n,s,bg='#f6efe4'):open(os.path.join(OUT,'xc13-'+n+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{s}</svg>\n')
R=lambda x,y,w,h,c,rx=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
E=lambda x,y,a,b,c,e='':f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>'
P=lambda d,s='none',w=0,f='none':f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round"/>'
FL=lambda c='#c9a77c':R(0,205,400,55,c)
GOLD,WOOD,DARK='#d4a93a','#8d5a3b','#333'

# 1a muzayededen alinan sey
svg('l1a-clock',FL()+R(90,196,220,16,WOOD,4)+P('M130 196 V100 Q200 20 270 100 V196 Z',WOOD,4,'#a8693f')+C(200,120,54,'#fffaf0',f'stroke="{GOLD}" stroke-width="8"')
 +''.join(C(200+44*math.sin(i*math.pi/6),120-44*math.cos(i*math.pi/6),3,DARK) for i in range(12))+P('M200 120 L200 84 M200 120 L226 132',DARK,6)+C(200,120,6,DARK)+R(150,182,100,8,GOLD,3))
svg('l1a-mirror',FL()+E(200,116,82,104,GOLD)+E(200,116,62,84,'#bfe3f5')+P('M168 86 L206 50 M174 128 L232 70','#fff',10)+''.join(C(200+72*math.sin(i*math.pi/6),116-94*math.cos(i*math.pi/6),6,'#f2d675') for i in range(12)))
svg('l1a-chair',FL()+P('M95 212 Q200 256 310 212',WOOD,12)+P('M140 40 L156 168 M230 168 L232 224 M156 168 L140 224 M140 40 L196 36 L210 160',WOOD,11)+P('M156 80 L200 76 M158 112 L204 108',WOOD,8)+R(150,156,110,18,'#a8693f',6)+P('M168 122 H262 V156',WOOD,10)+R(162,142,82,16,'#b5443a',7))

# 1b koro nerede calisacak
def singers(y=170):
    return ''.join(person(x,y,.6,skin=k,hair=h,top=t) for x,k,h,t in ((150,'a','long','#7d4fa0'),(200,'c','short','#2f6fd1'),(250,'b','bun','#d9452b')))
svg('l1b-station',FL('#9aa3ad')+R(20,40,360,165,'#c0654a')+P('M10 46 L200 8 L390 46 Z',DARK,3,'#6f4a3a')+''.join(P(f'M{x} 205 V120 q32 -40 64 0 V205 Z',f='#3b4a63') for x in (40,168,296))
 +C(200,62,22,'#fffaf0',f'stroke="{DARK}" stroke-width="4"')+P('M200 62 V48 M200 62 H211',DARK,4)+singers(148)+R(0,214,400,8,'#e8c547')+P('M0 236 H400 M0 252 H400','#555',5)+''.join(R(x,232,8,24,WOOD) for x in range(10,400,34)),'#cfe9f6')
svg('l1b-gym',R(0,0,400,205,'#e8ddc8')+FL('#d9a066')+P('M0 232 H400 M200 205 V260','#fff',4)+''.join(R(20,y,70,6,WOOD) for y in range(40,200,22))+R(20,34,7,172,WOOD)+R(83,34,7,172,WOOD)
 +R(280,30,90,62,'#fff',3,f'stroke="{DARK}" stroke-width="4"')+R(308,52,34,26,'none',0,'stroke="#d9452b" stroke-width="4"')+E(325,94,20,5,'none','stroke="#e8743b" stroke-width="5"')+P('M310 96 l7 24 h16 l7 -24 M325 96 v24','#999',2)+singers(145)+C(340,226,20,'#e8743b')+P('M320 226 H360 M340 206 V246',DARK,2))
svg('l1b-church',FL('#7dba62')+R(110,100,200,106,'#d8d2c4')+P('M100 104 L210 40 L320 104 Z',f='#8a3b1c')+R(60,66,60,140,'#cfc8b8')+P('M52 70 L90 10 L128 70 Z',f='#8a3b1c')+P('M90 10 V0 M82 4 H98','#555',4)
 +''.join(P(f'M{x} 168 V132 q14 -24 28 0 V168 Z',f='#4a6fa5') for x in (140,252))+C(210,96,14,'#e5649a')+P('M190 206 V160 q20 -28 40 0 V206 Z',f='#5a3a28')+singers(196).replace('translate(200,','translate(350,').replace('translate(150,','translate(30,').replace('translate(250,','translate(314,'),'#cfe9f6')

# 1c calgi
svg('l1c-trumpet',P('M70 118 H290','#d4a93a',16)+P('M286 118 Q330 112 360 70 V170 Q330 128 286 122 Z',GOLD,4,'#e8c547')+P('M110 122 V160 Q110 178 132 178 H236 Q258 178 258 160 V122',GOLD,12)+''.join(R(x,82,18,66,'#e8c547',4,f'stroke="#a8842a" stroke-width="3"')+P(f'M{x+9} 82 V66','#a8842a',6)+C(x+9,62,8,'#fff') for x in (150,180,210))+P('M70 106 V130','#a8842a',12),'#e6ecf5')
svg('l1c-drums',FL()+P('M80 128 V220 M320 128 V220 M80 190 L60 222 M80 190 L100 222 M320 190 L300 222 M320 190 L340 222','#777',5)+E(80,100,52,9,GOLD)+E(320,90,52,9,GOLD)+P('M80 100 V130 M320 90 V130','#777',4)
 +C(200,168,62,'#d9452b')+C(200,168,48,'#fffaf0')+''.join(R(x,y,66,36,'#d9452b',8)+E(x+33,y,33,9,'#fffaf0','stroke="#777" stroke-width="3"') for x,y in ((118,80),(216,80)))+P('M120 30 L170 74 M280 30 L232 74',WOOD,7),'#e6ecf5')
svg('l1c-violin','<g transform="translate(190,132) rotate(35)">'+P('M0 -20 C40 -22 46 14 24 30 C40 40 56 100 0 104 C-56 100 -40 40 -24 30 C-46 14 -40 -22 0 -20 Z','#6f3d1f',4,'#b5651d')+R(-7,-108,14,150,'#2b1c12',3)+C(0,-116,13,'#8d4a22')+P('M-12 -104 H12 M-12 -92 H12','#2b1c12',5)+P('M-18 46 q-8 14 0 28 M18 46 q8 14 0 28','#2b1c12',4)+R(-14,62,28,6,'#e8c99a')+P('M-3 -104 V88 M3 -104 V88','#f3e9d2',1.5)+'</g>'+P('M250 40 L366 196',WOOD,6)+P('M242 48 L356 202','#eee',3),'#e6ecf5')

# 1d heykel
plinth=FL('#c9ced4')+R(130,190,140,42,'#8a8f98',4)+R(120,184,160,12,'#a9aeb6',3)
svg('l1d-spiral',plinth+P('M'+' L'.join(f'{200+(8+t*5.2)*math.cos(t):.1f} {104+(8+t*5.2)*math.sin(t):.1f}' for t in [i/8 for i in range(0,101)]),'#6b7f93',13)+P('M200 176 V186','#6b7f93',14),'#cfe9f6')
svg('l1d-horse',plinth+E(196,124,60,32,'#8c5a2b')+P('M232 116 L258 56 L282 62 L262 134 Z',f='#8c5a2b')+P('M254 52 L300 80 Q304 96 288 96 L256 80 Z',f='#8c5a2b')+P('M260 56 L262 32 L274 54',f='#8c5a2b')+P('M254 54 Q232 80 230 114','#5a3818',9)
 +P('M152 140 L146 186 M178 148 L182 186 M220 148 L216 186 M244 138 L254 186','#8c5a2b',13)+P('M140 116 Q106 132 112 172','#5a3818',11)+C(276,70,3,DARK),'#cfe9f6')
svg('l1d-hand',plinth+P('M168 186 V140 L130 112 Q122 98 138 96 L170 118 V44 Q180 30 190 44 V104 H194 V24 Q204 10 214 24 V104 H218 V34 Q228 20 238 34 V108 H242 V58 Q252 46 260 58 V140 Q256 166 240 186 Z','#a8694a',4,'#d9a074'),'#cfe9f6')

# 1e tablodaki sorun
def pic(x=80,y=36,w=240,h=176):
    return R(x,y,w,h,GOLD,4)+R(x+18,y+18,w-36,h-36,'#bfe3f5')+C(x+w-58,y+50,16,'#ffd34d')+P(f'M{x+18} {y+h-58} Q{x+90} {y+70} {x+150} {y+h-60} T{x+w-18} {y+h-70} V{y+h-18} H{x+18} Z',f='#6fae6a')
svg('l1e-stain',pic()+P('M80 212 V118 Q96 108 104 128 Q122 120 128 142 Q152 132 156 158 Q184 152 180 176 Q206 180 200 212 Z','#7a4a1d',5,'rgba(150,100,40,0.55)')+P('M92 212 V150 Q112 146 116 166 Q142 160 144 184 Q166 184 164 212','#7a4a1d',3)+''.join(P(f'M{x} {y} q-8 14 0 18 q8 -4 0 -18 Z','#3f7fb0',2,'#7fc4e8') for x,y in ((40,120),(46,164),(224,216))))
svg('l1e-frame',pic()+P('M222 30 L246 56 L232 70 L262 92','#f6efe4',16)+P('M222 34 L246 56 L232 70 L260 90','#3a2a1d',5)+P('M300 228 l34 -10 l8 16 l-30 10 Z','#a8842a',2,GOLD))
svg('l1e-torn',pic()+P('M150 60 L196 112 L176 122 L230 184 L196 134 L218 124 Z','#fff',5,'#2b1c12'))

# 1f ulasim
road=R(0,200,400,60,'#8a8f98')+P('M10 236 H390','#fff',4,)
svg('l1f-tram',road+P('M0 218 H400 M0 230 H400','#555',4)+P('M10 26 H390','#555',3)+P('M180 70 L210 26 L240 70','#555',5)+R(50,70,300,130,'#d9452b',18)+''.join(R(x,88,46,52,'#bfe3f5',6) for x in (66,122,228,284))+R(178,88,42,104,'#7fb7d8',4)+P('M199 88 V192','#555',3)+R(50,158,300,10,'#fff')+C(110,204,18,DARK)+C(290,204,18,DARK),'#e3eef5')
W=lambda x,y:C(x,y,48,'none',f'stroke="{DARK}" stroke-width="8"')+P(f'M{x-44} {y} H{x+44} M{x} {y-44} V{y+44}','#aaa',2)
svg('l1f-bike',road+W(120,170)+W(284,170)+P('M120 170 L166 100 H244 L204 170 Z M244 100 L284 170 M166 100 L204 170 M244 100 L236 72 H262 M166 100 L160 80 M144 78 H180','#2f6fd1',8)+C(204,170,12,DARK),'#e3eef5')
svg('l1f-taxi',road+P('M40 190 V148 Q44 132 70 130 L112 126 L140 82 H262 L300 128 L350 136 Q364 140 362 160 V190 Z','#b58a10',4,'#ffd023')+P('M146 92 H196 V126 H124 Z M208 92 H256 L284 126 H208 Z',f='#bfe3f5')+R(174,58,56,24,DARK,4)+C(188,70,6,'#ffd023')+C(202,70,6,'#fff')+C(216,70,6,'#ffd023')+''.join(R(60+i*24,152,12,12,DARK) for i in range(12))+C(108,192,28,DARK)+C(108,192,11,'#aaa')+C(296,192,28,DARK)+C(296,192,11,'#aaa'),'#e3eef5')

# 1g saat
def clock(n,h,m):
    a=math.radians((h%12+m/60)*30);b=math.radians(m*6)
    svg('l1g-'+n,C(200,130,112,'#fff','stroke="#2f4a6b" stroke-width="10"')+''.join(P(f'M{200+92*math.sin(i*math.pi/6):.1f} {130-92*math.cos(i*math.pi/6):.1f} L{200+102*math.sin(i*math.pi/6):.1f} {130-102*math.cos(i*math.pi/6):.1f}',DARK,8 if i%3==0 else 4) for i in range(12))
     +''.join(f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="24" font-weight="bold" text-anchor="middle" fill="#333">{t}</text>' for t,x,y in (('12',200,62),('3',272,139),('6',200,212),('9',128,139)))
     +P(f'M200 130 L{200+52*math.sin(a):.1f} {130-52*math.cos(a):.1f}',DARK,12)+P(f'M200 130 L{200+82*math.sin(b):.1f} {130-82*math.cos(b):.1f}','#d9452b',7)+C(200,130,9,DARK),'#e6ecf5')
clock('1400',2,0);clock('1530',3,30);clock('1645',4,45)

# 1h odul alan fotograf
def photo(n,inner,sky='#cfe0ea'):
    svg('l1h-'+n,R(50,20,300,220,'#fff',4,'stroke="#bbb" stroke-width="3"')+R(66,36,268,188,sky)+inner,'#6b5a4a')
photo('fisher',R(66,160,268,64,'#6f9fc0')+R(66,172,160,52,WOOD)+person(146,88,1.0,skin='c',hair='cap',hc='#2f4a6b',top='#e8a23a',arms='right')
 +''.join(P(f'M{176+i*16} 150 L{216+i*16} 214','#444',2)+P(f'M{300-i*16} 150 L{220-i*16} 214','#444',2) for i in range(6))+P('M172 150 Q230 138 306 152','#444',4))
photo('tree',P('M66 224 Q200 170 334 224 Z',f='#8fa79a')+P('M200 204 V110 M200 150 L156 108 M200 134 L246 90 M200 112 L180 70 M200 112 L218 64','#4a3a2a',12)+''.join(C(x,y,r,'#5f7f63') for x,y,r in ((152,98,30),(186,66,32),(226,62,30),(252,90,28),(204,96,34)))+''.join(R(x,y,w,12,'#fff',6,'opacity="0.75"') for x,y,w in ((74,90,120),(210,128,116),(80,164,160),(190,188,130))),'#dde3e6')
photo('bridge',R(66,170,268,54,'#4a8fc0')+R(66,82,268,16,WOOD)+P('M74 66 H326','#6f5338',5)+''.join(P(f'M{x} 66 V84','#6f5338',5) for x in range(80,330,40))+R(90,98,16,90,'#8a8f98')+R(294,98,16,90,'#8a8f98')
 +''.join(f'<g transform="translate({x},{y}) rotate({r})">'+C(0,-18,11,'#e0ac7e')+P('M0 -6 V20','%s'%c,14)+P('M0 -2 L-18 -20 M0 -2 L18 -20 M0 20 L-13 40 M0 20 L15 36','#e0ac7e',6)+'</g>' for x,y,r,c in ((164,130,-20,'#d9452b'),(236,148,25,'#2f8f5b')))+P('M120 190 q10 -14 20 0 M260 192 q10 -16 20 0','#fff',4))

# konusma
def phone(x,y):return R(x,y,26,40,'#222',4)+R(x+3,y+4,20,30,'#9fd3f0')
paint=R(110,22,180,120,GOLD,4)+R(122,34,156,96,'#2b3a5a')+C(248,58,14,'#ffd34d')+P('M122 100 Q160 70 196 100 T278 92 V130 H122 Z',f='#3f7f8f')+P('M150 130 L162 70 L172 130 Z',f='#1f2a20')
vis=''.join(person(x,y,s,skin=k,hair=h,hc=hc,top=t,arms='up')+phone(x-13,y-38) for x,y,s,k,h,hc,t in ((52,142,1,'a','short','#3a2a1d','#2f6fd1'),(130,160,1,'d','curly','#1f1610','#d9452b'),(208,150,1,'b','long','#7a4a24','#5dbb63'),(286,162,1,'c','bun','#1f1610','#7d4fa0'),(356,144,1,'a','bald','#777','#e8a23a')))
svg('s-1',R(0,0,400,260,'#8f3f46')+paint+P('M60 150 H340',GOLD,5)+P('M60 150 V180 M340 150 V180',GOLD,6)+vis,'#8f3f46')
wall=R(0,20,400,190,'#e8e4da')+''.join(P(f'M0 {y} H400','#cfc8b8',2) for y in range(44,200,24))+P('M20 180 Q90 40 180 130 T320 90 L320 180 Z',f='#5cc3e0')+C(286,66,30,'#ffd34d')+P('M40 180 Q80 110 130 180 Z',f='#5dbb63')+C(130,86,20,'#e5649a')+C(154,104,14,'#f28c38')
def brush(x,y,c):return P(f'M{x} {y} l14 -16','#8d5a3b',6)+C(x+17,y-20,8,c)
svg('s-2',wall+R(0,210,400,50,'#9aa3ad')+person(70,104,1,skin='b',hair='short',top='#d9452b',legs='#3b4a63',arms='right')+brush(102,172-6,'#5dbb63')
 +person(176,140,.72,skin='a',hair='long',hc='#b5651d',top='#f2b134',legs='#4a5568',arms='up')+brush(194,153,'#e5649a')
 +person(258,96,1.05,skin='d',hair='bun',hc='#1f1610',top='#2f8f5b',legs='#333',arms='right')+brush(292,160,'#5cc3e0')
 +person(350,106,1,skin='a',hair='bald',hc='#999',top='#7d4fa0',legs='#3b4a63',arms='left')+brush(314,168,'#f28c38')
 +''.join(R(x,232,26,24,'#fff',3,'stroke="#777" stroke-width="2"')+E(x+13,232,13,5,c) for x,c in ((120,'#d9452b'),(208,'#2f6fd1'),(304,'#ffd34d'))),'#cfe9f6')
