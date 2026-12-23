#!/usr/bin/env python3
"""B2 Sınav 3 çizimleri (L1 ve konuşma). Çıktı: ../../img/pet/xb23-*.svg"""
import os,math
# person/head/table gen_svg.py'den kopyalandı (import edilirse img/sx dosyalarını yeniden yazar)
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
def table(x,y,w,c='#8d6e4c'):return f'<rect x="{x}" y="{y}" width="{w}" height="14" rx="3" fill="{c}"/><rect x="{x+10}" y="{y+14}" width="10" height="{250-y}" fill="#6f5338"/><rect x="{x+w-20}" y="{y+14}" width="10" height="{250-y}" fill="#6f5338"/>'
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','img','pet')
def svg(n,s,bg='#f6efe4'):open(os.path.join(OUT,'xb23-'+n+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{s}</svg>\n')
R=lambda x,y,w,h,c,rx=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
E=lambda x,y,a,b,c,e='':f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>'
P=lambda d,s='none',w=0,f='none':f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round"/>'
G=lambda s,t:f'<g transform="{t}">{s}</g>'
WOOD='#8d6e4c';BR='#c99a3b';DK='#3a2a1d'
# 1 attic finds
svg('l1a-compass',C(200,40,16,'none',f'stroke="{BR}" stroke-width="8"')+C(200,145,95,BR)+C(200,145,78,'#fdfaf2')+''.join(P(f'M{200+66*math.cos(a*math.pi/4):.0f} {145+66*math.sin(a*math.pi/4):.0f} L{200+76*math.cos(a*math.pi/4):.0f} {145+76*math.sin(a*math.pi/4):.0f}',DK,4) for a in range(8))+P('M235 95 L212 152 L188 138 Z',f='#d9452b')+P('M165 195 L212 152 L188 138 Z',f='#4a5568')+C(200,145,7,DK))
svg('l1a-telescope',G(R(60,95,130,56,'#7a4a24',6)+R(186,101,90,44,'#8d5a3b',5)+R(272,107,70,32,'#a06a45',4)+''.join(R(x,y,12,h,BR,3) for x,y,h in ((55,90,66),(182,97,52),(268,103,40),(336,104,38))),'rotate(-18 200 125)')+P('M180 155 L130 240 M180 155 L180 242 M180 155 L235 240','#555',8))
svg('l1a-map',P('M50 50 L150 30 L250 55 L350 35 V210 L250 232 L150 207 L50 228 Z',WOOD,4,'#efdcae')+P('M150 30 V207 M250 55 V232','#c9ad75',3)+P('M80 90 q30 -30 55 0 q30 10 5 40 q-40 25 -60 -5 z',f='#a9c08a')+P('M270 130 q30 -30 55 5 q0 40 -35 40 q-30 -10 -20 -45z',f='#a9c08a')+P('M110 120 q60 80 100 30 t85 0','#b5432b',5,'none').replace('fill="none"','fill="none" stroke-dasharray="10 9"')+P('M283 135 l24 26 M307 135 l-24 26','#b5432b',9))
# 2 museum objects
svg('l1b-necklace',R(60,30,280,200,'#3f4a6b',10)+P('M110 60 Q120 200 200 200 Q280 200 290 60','#ddd',3)+''.join(C(f'{x:.0f}',f'{y:.0f}',11,'#3f8fe0','stroke="#bfe0ff" stroke-width="3"') for x,y in [(((1-t)**3*110+3*(1-t)**2*t*120+3*(1-t)*t*t*165+t**3*200),((1-t)**3*60+3*(1-t)**2*t*153+3*(1-t)*t*t*200+t**3*200)) for t in [i/7 for i in range(8)]]+[(((1-t)**3*200+3*(1-t)**2*t*235+3*(1-t)*t*t*280+t**3*290),((1-t)**3*200+3*(1-t)**2*t*200+3*(1-t)*t*t*153+t**3*60)) for t in [i/7 for i in range(1,8)]])+C(200,214,16,'#f2c94c'))
svg('l1b-helmet',P('M110 165 Q105 50 200 48 Q295 50 290 165 L262 215 L240 215 L240 150 L212 140 L212 195 L188 195 L188 140 L160 150 L160 215 L138 215 Z','#5f6b70',5,'#9aa7ad')+P('M110 130 Q200 108 290 130','#c99a3b',10)+P('M200 48 Q215 10 275 25 Q235 30 232 55','#b5432b',4,'#d9452b'))
svg('l1b-pot',R(60,218,280,14,WOOD,3)+P('M170 50 H230 L222 80 Q295 105 285 160 Q275 215 230 218 H170 Q125 215 115 160 Q105 105 178 80 Z','#8d4a2b',5,'#c9713f')+P('M172 78 Q105 60 122 125 M228 78 Q295 60 278 125','#8d4a2b',10)+P('M122 145 H278','#5f2f1b',7)+P('M130 172 l18 -14 l18 14 l18 -14 l18 14 l18 -14 l18 14 l18 -14 l18 14','#f3d9a4',5))
# 3 transport
water=R(0,185,400,75,'#4aa3d0')+P('M20 215 q18 -10 36 0 t36 0 M230 240 q18 -10 36 0 t36 0','#fff',4)
svg('l1c-boat',water+person(150,82,.9,skin='a',hair='short',top='#e8743b')+person(235,82,.9,skin='c',hair='long',top='#5fb38a')+P('M70 160 H330 L290 205 H110 Z','#6f4326',4,'#b5713f')+P('M195 165 L120 232',DK,6),'#cfe9f6')
wheel=lambda x,y:C(x,y,44,'none','stroke="#222" stroke-width="7"')+P(f'M{x-42} {y} H{x+42} M{x} {y-42} V{y+42}','#aaa',2)
svg('l1c-bike',R(0,220,400,40,'#b8a888')+wheel(120,175)+wheel(285,175)+P('M120 175 L170 105 H255 L205 175 Z M255 105 L285 175 M255 105 L248 80 H272 M170 105 L162 85 M148 82 H180','#2f6fd1',8)+C(205,175,12,DK),'#cfe9f6')
def walker(x,c,h):return G(C(0,30,20,'#e0ac7e')+P('M-20 28 q4 -28 24 -26 q18 2 16 20z',f=h)+P('M0 52 L4 118',c,26)+P('M4 115 L-28 165 L-40 195 M4 115 L32 160 L30 198','#3b4a63',13)+P('M0 65 L-30 105 M2 65 L34 95','#e0ac7e',9)+R(-34,55,22,46,'#b5432b',8),f'translate({x},28)')
svg('l1c-walk',R(0,225,400,35,'#7dba62')+P('M0 245 H400','#c9a77c',18)+walker(140,'#2f8f5b',DK)+walker(270,'#7d4fa0','#b5651d'),'#cfe9f6')
# 4 weather at dig
dig=R(0,185,400,75,'#d9b77c')+R(110,200,180,40,'#a67c48',4)+P('M320 185 l18 -55','#6f5338',8)+P('M308 185 h26 l-4 24 h-18z',f='#777')
tent=lambda t:P(t,'#8d8d8d',3,'#eee')
svg('l1d-wind',dig+''.join(P(f'M{x} {y} h{w} q22 0 14 -18','#6b7f95',7) for x,y,w in ((20,50,150),(60,95,190),(30,140,110)))+''.join(C(x,y,4,'#b98a4b') for x,y in [(150+i*17,185-(i*13)%55) for i in range(13)])+P('M320 40 l40 14 l-18 26 z',f='#d9452b')+P('M320 40 q-20 40 5 70','#555',3),'#dfe9ef')
cloud=C(130,55,34,'#8a94a0')+C(175,42,44,'#8a94a0')+C(225,55,34,'#8a94a0')+R(105,55,145,34,'#8a94a0',17)
svg('l1d-rain',dig+G(cloud,'translate(25,0)')+''.join(P(f'M{x} {y} l-10 24','#3b82c4',5) for x in range(60,360,38) for y in (105,150))+E(200,218,70,9,'#6fa8d0'),'#c3ced8')
svg('l1d-heat',C(200,70,48,'#ffb02e')+''.join(P(f'M{200+60*math.cos(a*math.pi/6):.0f} {70+60*math.sin(a*math.pi/6):.0f} L{200+78*math.cos(a*math.pi/6):.0f} {70+78*math.sin(a*math.pi/6):.0f}','#f2801e',7) for a in range(12))+dig+person(80,95,.95,skin='a',hair='short',top='#d9452b',smile=False,extra=P('M22 14 q-10 14 0 16 q10 -2 0 -16z',f='#3b9be0')+P('M-28 22 q-8 12 0 14 q8 -2 0 -14z',f='#3b9be0')),'#ffe1b0')
# 5 where the letter was
env=lambda x,y,a=0:G(R(-42,-28,84,56,'#fffdf5',3,'stroke="#8d6e4c" stroke-width="3"')+P('M-42 -28 L0 6 L42 -28','#8d6e4c',3)+C(0,6,8,'#b5432b'),f'translate({x},{y}) rotate({a})')
svg('l1e-book',P('M40 90 Q120 60 200 95 Q280 60 360 90 V220 Q280 195 200 228 Q120 195 40 220 Z','#2f5f8a',8,'#fdf6e3')+P('M200 95 V228','#c9ad75',4)+''.join(P(f'M62 {y} q55 -14 115 4 M223 {y+4} q55 -18 115 -4','#b8ac90',4) for y in range(115,200,20))+env(245,85,16))
svg('l1e-floor',''.join(R(0,y,400,36,'#b98247',0,'stroke="#7a4a24" stroke-width="3"') for y in range(40,260,36))+R(80,112,240,108,'#2b1d12')+G(R(-130,-18,260,36,'#c9965a',2,'stroke="#7a4a24" stroke-width="3"')+C(-112,0,4,'#444')+C(112,0,4,'#444'),'translate(215,75) rotate(-14)')+env(190,170,-8),'#d9b77c')
svg('l1e-coat',P('M196 22 q14 -16 22 0 q0 10 -16 14 V48','#666',5)+P('M200 48 L130 75 L80 190 L118 202 L142 140 L135 248 H265 L258 140 L282 202 L320 190 L270 75 Z','#27405f',5,'#3f628c')+P('M200 48 L170 72 L200 125 L230 72 Z','#27405f',4,'#f6efe4')+P('M200 125 V248','#27405f',4)+''.join(C(212,y,6,BR) for y in (145,180,215))+env(166,176,-20)+R(137,182,60,42,'#35547a',3,'stroke="#27405f" stroke-width="4"'))
# 6 clocks
def clock(n,h,m):
    hand=lambda ang,L,w:P(f'M200 130 L{200+L*math.sin(math.radians(ang)):.1f} {130-L*math.cos(math.radians(ang)):.1f}','#222',w)
    svg('l1f-'+n,C(200,130,108,'#fff','stroke="#6f4326" stroke-width="12"')+''.join(P(f'M{200+86*math.sin(a*math.pi/6):.1f} {130-86*math.cos(a*math.pi/6):.1f} L{200+97*math.sin(a*math.pi/6):.1f} {130-97*math.cos(a*math.pi/6):.1f}','#222',7 if a%3==0 else 3) for a in range(12))+hand((h%12)*30+m*.5,52,11)+hand(m*6,82,6)+C(200,130,8,'#d9452b'))
clock('1115',11,15);clock('1000',10,0);clock('1030',10,30)
# 7 old photograph
def photo(n,s):svg('l1g-'+n,R(22,14,356,232,'#fffdf5',4,'stroke="#b9ab8c" stroke-width="3"')+R(38,30,324,200,'#e8d8b4')+s,'#8d7a62')
S1='#5a4330';S2='#8a6d4c';S3='#c9ad80'
def rider(x,y,leg):return P(f'M{x} {y} L{x+18} {y-52}',S2,26)+C(x+24,y-76,17,S3,f'stroke="{S1}" stroke-width="3"')+P(f'M{x+6} {y-80} q10 -24 34 -8 q-18 -2 -26 18z',f=S1)+P(f'M{x+16} {y-48} L{x+58} {y-28}',S3,9)+P(leg,S1,12)
w=lambda x:C(x,185,36,'none',f'stroke="{S1}" stroke-width="11"')+C(x,185,8,S1)
photo('motorbike',R(38,218,324,12,S3)+w(105)+w(290)+P('M105 185 L150 145 H250 L290 185 M150 145 L190 190 H235 L250 145 M250 145 L262 100 L245 92',S1,11)+E(215,143,42,17,S2)+rider(170,132,'M170 132 L225 152 L215 195'))
photo('horse',R(38,214,324,16,S3)+E(195,148,85,40,S1)+P('M255 140 L292 78',S1,34)+E(308,76,34,18,S1,'transform="rotate(25 308 76)"')+P('M286 62 l2 -22 l12 18',S1,7)+P('M140 165 L128 215 M170 178 L175 215 M230 175 L225 215 M260 162 L280 210',S1,13)+P('M112 140 q-40 10 -40 55',S1,13)+rider(170,112,'M172 110 L212 132 L200 175'))
photo('rowing',R(38,170,324,60,S2)+rider(180,158,'M180 158 L230 162 L260 180')+P('M85 160 H320 L285 205 H125 Z',S1,4,S1)+P('M240 130 L110 222',S3,8)+E(108,224,24,9,S3,'transform="rotate(-35 108 224)"')+P('M50 215 q16 -10 32 0 t32 0 M260 218 q16 -10 32 0 t32 0','#f3e9cf',4))
# 8 cave items
def glove(x,flip=1):return G(R(-38,40,76,40,'#8a4b1c',8)+R(-42,-20,84,70,'#d98032',20)+''.join(R(-42+i*22,-80+(0 if i in(1,2) else 16),19,80,'#d98032',9,'stroke="#8a4b1c" stroke-width="3"') for i in range(4))+P('M38 25 L66 -15','#d98032',22),f'translate({x},140) scale({flip},1)')
svg('l1h-gloves',glove(120,-1)+glove(280))
svg('l1h-torch',P('M255 86 L385 40 V222 L255 176 Z',f='#ffe680')+R(60,108,140,46,'#3f628c',10)+P('M195 108 L255 82 V180 L195 154 Z','#27405f',4,'#4a7bd1')+R(100,96,34,14,'#d9452b',5),'#4a4a5a')
svg('l1h-notebook',R(115,25,170,215,'#2f8f5b',10)+R(130,25,10,215,'#1f6b42')+R(165,60,90,40,'#fffdf5',4)+P('M178 75 h62 M178 88 h44','#888',4)+R(250,25,12,215,DK)+P('M310 60 L340 200','#f2b134',18)+P('M340 200 l4 22 l-14 -16z',f=DK))
# speaking: museum
case=lambda x,s:R(x,168,80,60,WOOD,3)+R(x+4,92,72,76,'#d6ecf8',3,'fill-opacity=".65" stroke="#7a8899" stroke-width="3"')+s
pot=lambda x:P(f'M{x+28} 122 h24 l-4 10 q22 10 16 24 q-6 12 -16 12 h-16 q-10 0 -16 -12 q-6 -14 16 -24z',f='#c9713f')
svg('s-1',R(0,0,400,205,'#e9e2d4')+R(0,205,400,55,'#b7a58a')+R(30,20,70,50,'#8fb7a0',0,f'stroke="{BR}" stroke-width="7"')+R(160,20,80,50,'#d9b77c',0,f'stroke="{BR}" stroke-width="7"')
 +case(10,pot(10))+case(100,P('M115 130 q25 45 50 0','#f2c94c',5)+C(140,153,8,'#3f8fe0'))
 +person(225,100,1,skin='c',hair='bun',hc='#1f1610',top='#7d4fa0',legs='#333',arms='left')+person(300,108,.95,skin='a',hair='short',top='#2f6fd1',legs='#3b4a63')+person(360,102,1,skin='d',hair='long',hc='#1f1610',top='#e8743b',legs='#4a5568'),'#e9e2d4')
# speaking: dig
def kneel(x,flip,top,hair,skin):return G(P('M0 0 L-6 46 L-46 50','#3b4a63',18)+P('M0 0 L22 -46',top,30)+C(32,-70,18,skin)+P('M14 -76 q10 -26 36 -10 q-16 -2 -28 14z',f=hair)+C(40,-70,2.5,'#222')+P('M22 -42 L56 -6',skin,9)+P('M56 -6 L70 8','#6f5338',6)+P('M70 8 l10 4 l-6 8z',f='#888'),f'translate({x},175) scale({flip},1)')
svg('s-2',C(350,42,22,'#ffd34d')+R(0,110,400,150,'#d9b77c')+P('M60 185 H340 L370 250 H30 Z','#8d6e4c',4,'#b08653')+P('M40 150 H360 M40 150 v25 M140 150 v-8 M260 150 v-8 M360 150 v25','#fff',3)
 +kneel(95,1,'#2f8f5b',DK,'#e0ac7e')+kneel(305,-1,'#d9452b','#7a4a24','#c98b5e')+P('M175 228 q-5 -30 25 -32 q30 2 25 32z','#7a3a1d',3,'#c9713f')+P('M182 212 h36 M200 196 l-6 16 l8 16','#7a3a1d',3)+E(248,235,16,8,'#e8dcc0')+R(12,210,34,28,'#4a7bd1',4),'#cfe9f6')
