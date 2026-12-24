#!/usr/bin/env python3
"""Konuşma Part 2 alıştırma ve sınav çizimleri. Çıktı: ../../img/pet/sp-*.svg (pazar ve süpermarket, 23.12.2026 sınavında çıkan görev)"""
import os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, head, table
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','img','pet')
def svg(n,s,bg):
    if os.path.exists(os.path.join(OUT,n+'.jpg')):return  # gerçek fotoğraf varsa çizimi üretme
    open(os.path.join(OUT,n+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{s}</svg>\n')
R=lambda x,y,w,h,c,rx=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
P=lambda d,s='none',w=0,f='none':f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round"/>'
def heap(x,y,c,n=5,r=9):   # kasada sebze yığını
    return ''.join(C(x+i*r*1.9,y,r,c) for i in range(n))+''.join(C(x+r+i*r*1.9,y-r*1.4,r,c) for i in range(n-1))
crate=lambda x:R(x,168,84,30,'#b98247',3)+P(f'M{x+4} 178 h76 M{x+4} 188 h76','#8d5a3b',3)
carrot=lambda x,y:P(f'M{x} {y} l7 -26 l7 26 Z','#d9701f',2,'#f28c38')+P(f'M{x+7} {y-26} l-6 -11 M{x+7} {y-26} v-13 M{x+7} {y-26} l6 -11','#4f9a4a',4)
aw=''.join(P(f'M{x} 30 h36 v26 q-18 16 -36 0 Z',f=c) for x,c in zip(range(128,380,36),['#4f9a4a','#fff']*4))
veg=crate(132)+heap(142,160,'#d9452b')+crate(220)+''.join(carrot(225+i*14,170) for i in range(5))+crate(308)+heap(318,160,'#5dbb63')
svg('sp-market',C(45,42,20,'#ffd34d')+P('M60 95 q14 -16 28 0 M20 110 q14 -16 28 0','#fff',6)+R(0,205,400,55,'#c9b79a')
 +R(132,50,8,160,'#8d5a3b')+R(372,50,8,160,'#8d5a3b')+aw+person(262,72,1.05,skin='d',hair='short',hc='#1f1610',top='#f2b134',arms='forward')
 +veg+R(128,196,268,30,'#8d5a3b',3)
 +person(78,78,1.05,skin='a',hair='long',hc='#7a4a24',top='#7d4fa0',legs='#3b4a63',arms='right')
 +P('M22 178 q18 -34 36 0','#8d5a3b',5)+R(14,178,52,34,'#d9a066',6)+C(28,176,8,'#d9452b')+C(44,174,8,'#5dbb63')+P('M54 178 l6 -22','#4f9a4a',6),'#cfe9f6')
shelf=''
for r,y in enumerate((38,84,130)):
    for i in range(13):
        c=('#d9452b','#2f6fd1','#f2c94c','#5dbb63','#7d4fa0','#fff')[(i*2+r)%6];h=26 if (i+r)%3 else 32
        shelf+=R(14+i*29,y+34-h,20,h,c,3)
    shelf+=R(6,y+34,388,7,'#8a94a0')
wire='#6b7785'
cart=P('M196 128 h22 l20 66 h108 l16 -56 H224',wire,6)+P('M246 138 l10 54 M276 138 l4 54 M306 138 l-2 54 M334 138 l-10 54 M230 164 h124',wire,3)+P('M238 194 l-4 18 h112',wire,6)+C(248,226,9,'#333')+C(336,226,9,'#333')
goods=R(240,102,26,56,'#f2c94c',3)+R(270,112,30,48,'#d9452b',3)+R(304,98,20,60,'#fff',5,'stroke="#999" stroke-width="2"')+R(308,90,12,10,'#2f6fd1')+C(342,134,13,'#5dbb63')
svg('sp-super',R(0,0,400,205,'#e9eef2')+R(0,0,400,18,'#d5dde4')+shelf+R(0,205,400,55,'#dfe4e8')+P('M0 232 H400 M90 205 L60 260 M310 205 L340 260','#c5cdd4',3)
 +person(150,74,1.1,skin='b',hair='short',hc='#3a2a1d',top='#2f8f5b',legs='#3b4a63',arms='right')+goods+cart,'#e9eef2')
FL=lambda c='#d8c3a5':R(0,205,400,55,c)
E=lambda x,y,a,b,c,e='':f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>'
H=lambda x,y,s,hair='short',hc='#3a2a1d',sk='#e0ac7e':f'<g transform="translate({x},{y-22*s:.1f}) scale({s})">{head(hair,hc,sk)}</g>'
tree=lambda x,y,r=34:R(x-6,y,12,205-y,'#6f5338')+C(x,y-6,r,'#4f9a4a')+C(x-r*.6,y+8,r*.7,'#5cab55')+C(x+r*.6,y+8,r*.7,'#5cab55')
pine=lambda x,y,h:R(x-5,y,10,14,'#6f5338')+''.join(P(f'M{x-h*.32+i*4} {y-i*h*.24} L{x} {y-h*.5-i*h*.24} L{x+h*.32-i*4} {y-i*h*.24} Z',f=c) for i,c in enumerate(('#2f6b45','#377a50','#3f8a5b')))
# --- işe / okula gidiş
svg('sp-metro',R(0,0,400,205,'#e3e8ec')+R(0,0,400,26,'#c2ccd4')+''.join(R(x,48,104,78,'#2b3a4a',10)+P(f'M{x+14} 112 l30 -48 M{x+50} 112 l30 -48','#4b5f73',5) for x in (18,148,278))+R(0,140,400,8,'#e8743b')+P('M10 34 H390','#8a94a0',7)
 +''.join(P(f'M{x} 36 v16','#8a94a0',4)+C(x,60,9,'none','stroke="#555" stroke-width="5"') for x in (80,200,320))+FL('#9aa3ad')
 +person(48,84,1,skin='c',hair='long',hc='#1f1610',top='#7d4fa0',legs='#333')+person(108,76,1.08,skin='a',hair='short',top='#27457d',legs='#222',arms='up')+person(170,86,.98,skin='b',hair='bun',hc='#7a4a24',top='#d9452b',legs='#3b4a63',arms='hold')
 +person(232,74,1.1,skin='d',hair='short',hc='#1f1610',top='#2f8f5b',legs='#333',arms='up')+person(294,84,1,skin='a',hair='curly',hc='#b5651d',top='#f2b134',legs='#4a5568',arms='hold')+person(352,78,1.06,skin='b',hair='short',top='#6b7785',legs='#222'),'#e3e8ec')
W=lambda x,y:C(x,y,34,'none','stroke="#222" stroke-width="6"')+P(f'M{x-32} {y} H{x+32} M{x} {y-32} V{y+32}','#aaa',2)
svg('sp-cycle',C(348,42,20,'#ffd34d')+''.join(R(x,y,w,205-y,c)+''.join(R(x+8+i*18,y+10+j*24,10,13,'#eef6fb') for i in range(int((w-8)//18)) for j in range(int((180-y)//24))) for x,y,w,c in ((0,70,62,'#a9b8c6'),(66,96,56,'#bcc8d3'),(300,84,66,'#b1bfcc')))
 +tree(150,120,26)+tree(275,125,24)+R(0,205,400,55,'#6fae6a')+R(0,214,400,38,'#c0563f')+P('M10 233 h34 M84 233 h34 M158 233 h34 M232 233 h34 M306 233 h34','#fff',4)
 +W(150,190)+W(258,190)+P('M150 190 L184 142 H234 L206 190 Z M234 142 L258 190 M234 142 l-6 -22 h20 M184 142 l-5 -14 M168 128 h22','#2f6fd1',6)
 +P('M206 188 L214 156 L188 126','#3b4a63',15)+P('M190 126 L202 78','#e8743b',28)+P('M206 84 L238 118','#e0ac7e',9)+H(208,46,.95,'long','#7a4a24')+P('M186 34 q22 -24 44 0','#2f8f5b',9),'#cfe9f6')
# --- tatil
svg('sp-tent',P('M0 205 L90 70 L170 170 L250 50 L400 205 Z',f='#9db3bf')+P('M228 84 L250 50 L276 80 L262 92 L250 80 L240 94 Z',f='#fff')+R(0,190,400,70,'#7dba62')+pine(30,196,120)+pine(372,196,135)+pine(330,190,95)
 +P('M60 226 L130 116 L200 226 Z',f='#e8743b')+P('M130 116 L112 226 H150 Z',f='#8a3b1c')+P('M60 226 H200','#b5541f',5)
 +person(232,112,.85,skin='a',hair='long',hc='#7a4a24',top='#5fb38a',legs='#3b4a63',arms='right')+person(338,112,.85,skin='c',hair='short',hc='#1f1610',top='#2f6fd1',legs='#333',arms='left')
 +P('M264 236 l44 -10 M264 226 l44 10','#6f5338',8)+P('M286 226 q-22 -14 -4 -40 q2 14 12 10 q-2 -14 6 -22 q20 34 0 52 Z',f='#f28c38')+P('M286 226 q-8 -10 2 -22 q12 10 4 22 Z',f='#ffd34d'),'#cfe9f6')
svg('sp-pool',C(350,40,20,'#ffd34d')+R(30,30,190,150,'#f4e7d0')+''.join(R(44+i*44,44+j*44,30,28,'#7fb7d8',3)+R(42+i*44,72+j*44,34,6,'#c98b4a') for i in range(4) for j in range(3))+R(80,14,90,20,'#2f6fd1',4)+''.join(P(f'M{92+i*17} 24 l3 0','#ffd34d',6) for i in range(5))
 +R(0,172,400,88,'#ead9b8')+P('M10 206 H390 L400 260 H0 Z',f='#5cc3e0')+P('M40 224 q14 -8 28 0 t28 0 M150 242 q14 -8 28 0 t28 0 M280 226 q14 -8 28 0 t28 0','#fff',4)
 +P('M340 176 V84','#8d5a3b',6)+P('M282 92 Q340 40 398 92 Z',f='#d9452b')+P('M320 92 Q340 52 360 92 Z',f='#fff')
 +P('M238 166 L330 166 L366 136','#8d5a3b',9)+P('M250 166 v18 M326 166 v18','#8d5a3b',6)+P('M250 156 H300','#e0ac7e',13)+P('M296 154 L334 134','#2f8f5b',26)+H(350,112,.8,'short','#3a2a1d')+P('M338 110 h9 M353 110 h9 M346 110 h8','#222',6)+R(268,132,30,20,'#fff',2,'stroke="#999" stroke-width="2"')+P('M322 140 L292 146','#e0ac7e',7),'#cfe9f6')
# --- müzik
svg('sp-concert',P('M80 0 L30 170 H150 Z M200 0 L140 170 H260 Z M320 0 L250 170 H370 Z',f='#5a4a9a')+R(0,0,400,14,'#111')+''.join(C(x,14,11,c) for x,c in ((80,'#ffd34d'),(200,'#e5649a'),(320,'#5cc3e0')))+R(40,160,320,30,'#4a3a2a')+R(44,92,44,68,'#222',4)+C(66,112,12,'#666')+C(66,140,15,'#666')+R(312,92,44,68,'#222',4)+C(334,112,12,'#666')+C(334,140,15,'#666')
 +person(170,52,.82,skin='c',hair='long',hc='#1f1610',top='#e5649a',legs='#eee',arms='right')+P('M200 160 V104 M190 160 h20','#ccc',4)+C(200,100,6,'#eee')
 +person(258,52,.82,skin='a',hair='short',top='#f4f4f4',legs='#555',arms='hold')+'<g transform="translate(258,112) rotate(-24)">'+E(-14,0,17,14,'#c96f20')+E(4,0,12,10,'#c96f20')+R(12,-4,48,7,'#6f4a3a')+'</g>'
 +''.join(P(f'M{x-14} 250 l-8 -46 M{x+14} 250 l8 -46',s,8)+C(x,218,17,h)+P(f'M{x-24} 262 q0 -26 24 -26 q24 0 24 26 Z',f=t) for x,s,h,t in ((30,'#e0ac7e','#3a2a1d','#2f6fd1'),(98,'#f0c9a4','#b5651d','#d9452b'),(166,'#8d5a3b','#1f1610','#5dbb63'),(234,'#e0ac7e','#7a4a24','#f2b134'),(302,'#f0c9a4','#3a2a1d','#7d4fa0'),(370,'#c68642','#1f1610','#5cc3e0'))),'#2a2350')
svg('sp-headphones',R(40,24,96,80,'#bfe3f7',4,'stroke="#fff" stroke-width="8"')+P('M88 24 V104','#fff',5)+R(290,40,70,50,'#fff',3,'stroke="#c98b4a" stroke-width="6"')+P('M300 80 l16 -22 l12 14 l10 -10 l14 18 Z',f='#5fb38a')+FL()
 +R(70,110,260,80,'#4a7f9a',22)+R(52,130,44,80,'#3b6a83',14)+R(304,130,44,80,'#3b6a83',14)+R(84,170,232,36,'#5b93b0',10)+R(80,206,14,20,'#6f5338')+R(306,206,14,20,'#6f5338')
 +P('M186 176 L250 186 L252 230 M176 178 L226 194 L226 232','#3b4a63',17)+P('M150 184 q0 -58 34 -58 q34 0 34 58 Z',f='#e5649a')+P('M158 146 L166 172 L196 170','#e0ac7e',9)+R(190,154,20,32,'#222',4)+R(193,158,14,24,'#9fd3f0')
 +H(184,98,1.1,'long','#7a4a24')+P('M158 96 q0 -34 26 -34 q26 0 26 34','#222',7)+R(150,90,13,24,'#d9452b',6)+R(205,90,13,24,'#d9452b',6)+P('M250 84 v-24 l18 -5 v24','#555',4)+C(245,85,6,'#555')+C(263,80,6,'#555'),'#f6efe4')
# --- boş zaman
svg('sp-football',C(40,38,18,'#ffd34d')+tree(72,120,30)+tree(20,130,24)+R(0,186,400,74,'#7dba62')+P('M282 200 V96 H392 V200','#fff',7)+P('M296 98 V198 M312 98 V198 M328 98 V198 M344 98 V198 M360 98 V198 M376 98 V198 M284 114 H390 M284 132 H390 M284 150 H390 M284 168 H390 M284 186 H390','#e6eef2',1.5)
 +person(336,112,.8,skin='b',hair='short',top='#f2b134',legs='#222',arms='up')+person(60,122,.82,skin='d',hair='short',hc='#1f1610',top='#2f6fd1',legs='#fff',arms='up')
 +person(134,116,.9,skin='a',hair='short',hc='#b5651d',top='#d9452b',legs=None,arms='right')+P('M126 198 L122 236 M144 198 L176 224','#f0c9a4',12)+P('M116 240 h12 M176 228 l12 4','#222',10)
 +C(214,226,13,'#fff','stroke="#222" stroke-width="3"')+P('M214 219 l7 5 l-3 8 h-8 l-3 -8 Z',f='#222')+person(232,118,.8,skin='c',hair='bun',hc='#1f1610',top='#2f6fd1',legs='#fff',arms='left'),'#cfe9f6')
svg('sp-game',R(14,20,70,90,'#2b3a5a',4,'stroke="#fff" stroke-width="7"')+C(62,44,9,'#fff6c9')+R(230,48,150,96,'#222',6)+R(238,56,134,80,'#7fc4e8')+R(238,112,134,24,'#5dbb63')+R(262,92,26,20,'#c98b4a')+R(320,82,34,8,'#c98b4a')+C(298,102,8,'#d9452b')+C(337,72,6,'#ffd34d')+R(210,160,184,48,'#8d6e4c',4)+R(280,144,50,16,'#333')+R(222,170,40,12,'#222',3)+FL()
 +C(110,206,58,'#7d4fa0')+E(110,240,74,22,'#6a4189')+P('M100 200 L160 196 L166 238 M112 212 L142 216 L142 242','#3b4a63',16)+P('M76 204 q0 -54 32 -54 q32 0 32 54 Z',f='#2f8f5b')+P('M88 168 L108 190 M128 166 L128 188','#e0ac7e',9)+R(98,182,42,17,'#222',8)+C(108,190,3,'#d9452b')+C(130,190,3,'#5dbb63')+H(108,122,1.05,'short','#3a2a1d'),'#d9d3e6')
# --- yemek
svg('sp-street',R(0,0,400,120,'#3b4a6b')+''.join(R(x,y,w,205-y,'#2b3752')+''.join(R(x+8+i*20,y+12+j*26,11,14,'#ffd98a') for i in range(int((w-8)//20)) for j in range(3)) for x,y,w in ((0,40,70),(76,64,60),(330,36,70)))+P('M0 26 Q100 60 200 26 T400 26','#222',2)+''.join(C(x,y,6,'#ffd34d') for x,y in ((40,37),(90,43),(140,38),(250,16),(310,14),(360,18)))+FL('#8a8f98')
 +R(178,60,7,110,'#8d5a3b')+R(345,60,7,110,'#8d5a3b')+''.join(P(f'M{170+i*32} 42 h32 v24 q-16 14 -32 0 Z',f=c) for i,c in enumerate(('#d9452b','#fff')*3))+person(300,70,.95,skin='c',hair='cap',hc='#d9452b',top='#fff',arms='hold')
 +R(174,142,186,66,'#f2b134',6)+R(174,142,186,10,'#c98b4a')+C(205,216,18,'#222')+C(205,216,7,'#aaa')+C(328,216,18,'#222')+C(328,216,7,'#aaa')+R(196,126,50,16,'#555',3)+''.join(P(f'M{204+i*12} 126 v-10','#b5541f',7) for i in range(4))+P('M208 106 q-6 -8 0 -16 M226 106 q-6 -8 0 -16','#eee',3)
 +person(118,76,1,skin='a',hair='short',hc='#7a4a24',top='#4a7bd1',legs='#333',arms='right')+P('M146 134 l22 -5','#e8c07a',14)+P('M147 132 l20 -5','#b5541f',5)+person(52,82,.96,skin='b',hair='long',hc='#1f1610',top='#5dbb63',legs='#3b4a63',arms='right')+P('M80 138 l18 -4','#e8c07a',12),'#3b4a6b')
plate=lambda x,y,c:E(x,y,22,7,'#fff','stroke="#bbb" stroke-width="2"')+E(x,y-2,12,4,c)
svg('sp-dinner',R(150,18,100,60,'#bfe3f7',4,'stroke="#fff" stroke-width="7"')+P('M200 0 V30','#555',4)+P('M172 48 Q200 14 228 48 Z',f='#f2c94c')+FL()+person(70,74,1.05,skin='a',hair='short',top='#27457d',arms='forward')+person(156,72,1.05,skin='b',hair='long',hc='#7a4a24',top='#d9452b',arms='forward')+person(242,94,.85,skin='a',hair='bun',hc='#7a4a24',top='#f2b134',arms='forward')+person(326,74,1.05,skin='a',hair='bald',hc='#bbb',top='#7a9b6e',arms='forward')
 +R(24,166,352,20,'#c0392b',4)+R(24,180,352,34,'#d9584a')+R(44,214,14,40,'#6f5338')+R(342,214,14,40,'#6f5338')+plate(72,166,'#5dbb63')+plate(156,166,'#5dbb63')+plate(242,166,'#5dbb63')+plate(326,166,'#5dbb63')+E(200,158,30,12,'#8a94a0')+E(200,152,24,8,'#e8743b')+P('M192 138 q-6 -8 0 -16 M208 138 q-6 -8 0 -16','#aaa',3)+''.join(R(x,146,12,18,'#bfe3f7',2) for x in (108,280)),'#f3e3c8')
# --- okuma
books=''.join(R(10+i*19,20+r*58,14,44 if (i+r)%3 else 38,('#d9452b','#2f6fd1','#f2c94c','#5dbb63','#7d4fa0','#8d5a3b')[(i*5+r)%6],1) for r in range(3) for i in range(20))+''.join(R(0,64+r*58,400,8,'#8d6e4c') for r in range(3))
svg('sp-library',R(0,0,400,205,'#b08d62')+books+FL('#c9b79a')+person(200,58,1.2,skin='b',hair='long',hc='#3a2a1d',top='#5fb38a',arms='hold')+table(80,176,240)+P('M200 176 Q172 160 144 168 V136 Q172 128 200 144 Q228 128 256 136 V168 Q228 160 200 176 Z','#8a2f22',4,'#fffdf5')+P('M200 144 V174','#8a2f22',3)+P('M154 144 q20 -6 38 6 M154 154 q20 -6 38 6 M208 150 q20 -12 38 -6 M208 160 q20 -12 38 -6','#aaa',2)+R(286,148,34,9,'#2f6fd1')+R(284,157,38,9,'#d9452b')+R(288,166,32,10,'#f2c94c'),'#b08d62')
svg('sp-tablet',R(0,0,400,205,'#e9dcc6')+R(20,24,150,110,'#bfe3f7',4,'stroke="#8d5a3b" stroke-width="7"')+P('M95 24 V134','#8d5a3b',5)+C(130,56,12,'#ffd34d')+R(262,30,112,64,'#2f4f3f',4)+P('M276 48 h50 M276 62 h66 M276 76 h40','#fff',4)+C(352,52,9,'none','stroke="#fff" stroke-width="3"')+FL()
 +person(172,62,1.2,skin='d',hair='short',hc='#1f1610',top='#e8743b',arms='right')+table(90,178,250)+R(172,120,82,58,'#2b2f36',6)+R(178,126,70,44,'#fff',2)+P('M184 134 h34 M184 142 h56 M184 150 h52 M184 158 h56','#999',2.5)+R(224,130,18,10,'#4a7bd1')+R(284,154,28,24,'#fff',5)+P('M312 160 q14 5 0 13','#fff',5)+P('M292 146 q-5 -7 0 -14 M304 146 q-5 -7 0 -14','#999',3)+E(118,176,20,5,'#fff')+P('M106 172 q12 -18 24 0 Z',f='#c98b4a'),'#e9dcc6')
# --- A2 sınavı: deniz ve kar
svg('sp-beach',C(340,42,24,'#ffd34d')+R(0,110,400,70,'#4bb3d8')+P('M20 130 q12 -8 24 0 t24 0 M180 142 q12 -8 24 0 t24 0 M300 126 q12 -8 24 0 t24 0','#fff',4)+P('M236 126 L236 70 L270 118 Z',f='#fff')+P('M214 126 H282 L270 138 H226 Z',f='#d9452b')+R(0,168,400,92,'#f0d79a')
 +P('M74 214 V88','#8d5a3b',6)+P('M14 96 Q74 34 134 96 Z',f='#2f8f5b')+P('M52 96 Q74 44 96 96 Z',f='#fff')+R(40,224,84,16,'#e5649a',4)+person(170,108,.85,skin='a',hair='long',hc='#b5651d',top='#7d4fa0',legs='#f0c9a4',arms='right')+person(278,122,.72,skin='a',hair='short',hc='#b5651d',top='#2f6fd1',legs='#f0c9a4',arms='left')
 +P('M200 236 h58 v-26 h-10 v8 h-10 v-8 h-18 v8 h-10 v-8 h-10 Z',f='#d3ad62')+P('M229 210 v-20 l14 6 l-14 6','#d9452b',3,'#d9452b')+R(320,214,24,24,'#d9452b',3)+P('M320 214 q12 -18 24 0','#555',3),'#cfe9f6')
snow=''.join(C((i*53)%400,(i*37)%170,3,'#fff') for i in range(34))
svg('sp-snow',P('M0 190 L110 40 L190 140 L280 30 L400 170 V200 H0 Z',f='#8fa6b8')+P('M84 76 L110 40 L136 72 L122 84 L110 72 L98 88 Z M250 68 L280 30 L312 64 L296 78 L280 62 L264 80 Z',f='#fff')+R(0,176,400,84,'#f7fbfd')+pine(32,190,110)+pine(368,190,120)+snow
 +C(212,214,30,'#fff','stroke="#cdd9e2" stroke-width="3"')+C(212,168,22,'#fff','stroke="#cdd9e2" stroke-width="3"')+C(212,134,16,'#fff','stroke="#cdd9e2" stroke-width="3"')+C(206,131,2.5,'#222')+C(218,131,2.5,'#222')+P('M212 136 l15 4 l-15 3 Z',f='#e8743b')+R(196,112,32,7,'#222')+R(202,94,20,20,'#222')+P('M198 150 h28','#d9452b',7)+P('M190 166 l-22 -14 M234 166 l22 -14','#6f5338',4)
 +person(116,96,.98,skin='b',hair='cap',hc='#d9452b',top='#2f6fd1',legs='#27457d',arms='right')+person(306,104,.9,skin='a',hair='cap',hc='#f2b134',top='#5dbb63',legs='#3b4a63',arms='left')+P('M96 146 q20 9 40 0','#ffd34d',7)+P('M288 149 q18 8 36 0','#d9452b',7),'#c5dbe8')
