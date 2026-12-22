#!/usr/bin/env python3
"""PET Sınav 5 · Listening Part 1 resimli şıklar. Çıktı: ../../img/pet/s5-*.svg
Kullanım: python3 gen_pet_x5.py"""
import os, math
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'s5-'+name+'.svg'),'w',encoding='utf8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
FLOOR='<rect x="0" y="200" width="400" height="60" fill="#d8c3a5"/>'
def rect(x,y,w,h,c,r=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d,c='none',s=None,w=4):
    st=f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ''
    return f'<path d="{d}" fill="{c}"{st}/>'

# ---- l1a: alışveriş ----
boot=path('M0 0 h60 v90 q55 5 62 40 v18 h-122z','#8d5a3b')+rect(0,142,122,16,'#3a2a1c',4)+rect(-3,-6,66,18,'#6f4429',4)+''.join(path(f'M38 {30+i*20} h20','none','#f2c94c',4) for i in range(4))
svg('l1a-boots',FLOOR+f'<g transform="translate(85,52)">{boot}</g><g transform="translate(205,68)">{boot}</g>')
svg('l1a-jacket',path('M150 45 L105 70 L70 180 L112 192 L135 120 V220 H265 V120 L288 192 L330 180 L295 70 L250 45 L200 70z','#2f6690')
    +path('M150 45 L200 70 L250 45 L225 34 H175z','#24506f')+path('M200 70 V220','none','#cfd8e0',5)+rect(150,165,34,8,'#24506f',3)+rect(216,165,34,8,'#24506f',3))
svg('l1a-backpack',FLOOR+path('M165 62 q35 -50 70 0','none','#7a2e22',12)+rect(120,55,160,180,'#c0392b',48)+rect(145,140,110,75,'#a93226',18)
    +path('M160 158 H240','none','#f2c94c',5)+path('M140 105 q60 -28 120 0','none','#f2c94c',5)+rect(104,120,20,80,'#7a2e22',10)+rect(276,120,20,80,'#7a2e22',10))
# ---- l1b: akşam yemeği ----
TABLE=rect(0,180,400,80,'#c9a77c')
steam=''.join(path(f'M{x} 85 q-14 -18 0 -34 q14 -16 0 -32','none','#9aa7b0',5) for x in (165,200,235))
svg('l1b-soup',TABLE+steam+path('M95 115 H305 Q295 215 200 215 Q105 215 95 115z','#4a7bd1')+f'<ellipse cx="200" cy="115" rx="105" ry="20" fill="#e8873a"/>'
    +''.join(circ(x,y,6,c) for x,y,c in [(165,112,'#f6c453'),(200,120,'#4f9a4a'),(232,110,'#f6c453'),(250,118,'#4f9a4a')])
    +path('M300 108 L360 55','none','#8a939c',9)+f'<ellipse cx="300" cy="112" rx="18" ry="9" fill="#8a939c"/>')
svg('l1b-pizza',circ(200,130,108,'#d99a4e')+circ(200,130,90,'#f4cf63')+''.join(circ(x,y,14,'#c0392b') for x,y in [(165,95),(232,88),(250,150),(195,180),(145,150),(202,130)])
    +''.join(circ(x,y,5,'#3f7d3a') for x,y in [(190,70),(140,115),(228,125),(170,160),(232,178),(268,115)])
    +''.join(path(f'M200 130 L{200+108*math.cos(math.radians(a)):.0f} {130+108*math.sin(math.radians(a)):.0f}','none','#b97b34',3) for a in range(15,375,60)),'#f3ebdd')
svg('l1b-salad',TABLE+''.join(circ(x,y,r,c) for x,y,r,c in [(140,108,32,'#5aae55'),(185,92,36,'#7cc36a'),(232,96,34,'#4f9a4a'),(268,112,28,'#7cc36a')])
    +''.join(circ(x,y,14,'#e23b3b') for x,y in [(160,100),(245,105),(208,112)])+''.join(circ(x,y,15,'#cfe8a8','stroke="#4f9a4a" stroke-width="4"') for x,y in [(185,75),(128,112)])
    +path('M90 118 H310 Q295 215 200 215 Q105 215 90 118z','#fff','#b8c4cc',4))
# ---- l1c: ödeme ----
coin=lambda x,y,t:circ(x,y,30,'#f2c94c','stroke="#b8902a" stroke-width="5"')+f'<text x="{x}" y="{y+10}" font-family="Arial,sans-serif" font-size="28" font-weight="bold" text-anchor="middle" fill="#6b4f12">{t}</text>'
svg('l1c-cash',FLOOR+rect(75,55,220,110,'#9fcf9a',8,'stroke="#3f7d4f" stroke-width="5" transform="rotate(-8 185 110)"')
    +rect(105,80,220,110,'#b9dfb4',8,'stroke="#3f7d4f" stroke-width="5"')+circ(215,135,32,'#e5f3e2','stroke="#3f7d4f" stroke-width="4"')
    +'<text x="215" y="147" font-family="Arial,sans-serif" font-size="36" font-weight="bold" text-anchor="middle" fill="#2f5f3c">£</text>'+coin(95,200,'£1')+coin(150,212,'£1'))
svg('l1c-card',rect(80,55,240,150,'#2f6690',16)+rect(80,82,240,30,'#1d3f5c')+rect(105,130,48,36,'#f2c94c',6)+path('M105 148 h48 M129 130 v36','none','#b8902a',2)
    +''.join(rect(105+i*52,178,40,10,'#e6eef5',3) for i in range(4))+''.join(path(f'M{262+i*13} {132-i*6} q12 {16+i*6} 0 {32+i*12}','none','#fff',4) for i in range(3)))
svg('l1c-phone',rect(140,20,120,225,'#2b2f36',20)+rect(150,42,100,180,'#fff',6)+circ(200,32,4,'#777')+rect(165,70,70,46,'#2f6690',6)+rect(165,82,70,9,'#1d3f5c')
    +''.join(path(f'M{188+i*11} {150-i*7} q14 {18+i*7} 0 {36+i*14}','none','#2f9e62',5) for i in range(3))+circ(172,168,6,'#2f9e62'))
# ---- l1d: uyumadan önce (yatak + yapılan iş) ----
def bed(extra):
    return (rect(0,215,400,45,'#3b3560')+circ(345,45,22,'#f6e7a1')+circ(355,38,20,'#2b2147')
      +rect(40,95,26,125,'#8d6e4c',6)+rect(60,170,300,45,'#e9e4f5',8)+rect(72,142,70,32,'#fff',14)
      +circ(120,122,28,'#e0ac7e')+path('M92 120 q4 -40 36 -30 q22 6 20 26 q-30 -14 -56 4z','#2a1d14')+path('M112 126 h8 M132 126 h8','none','#2a1d14',3)
      +path('M110 150 Q160 135 200 165 H360 V215 H110z','#7d6bb0')+extra)
NIGHT='#2b2147'
svg('l1d-series',bed(rect(225,60,120,78,'#111',6)+rect(232,67,106,64,'#56ccf2')+path('M272 82 L302 99 L272 116z','#fff')+path('M225 140 L155 125 M225 75 L155 112','none','#56ccf2',2)),NIGHT)
svg('l1d-read',bed(path('M175 92 Q210 74 240 96 Q270 74 305 92 V150 Q270 134 240 154 Q210 134 175 150z','#fff','#c0392b',6)+path('M240 96 V154','none','#c0392b',4)
    +''.join(path(f'M188 {104+i*13} q20 -8 38 2 M254 {106+i*13} q20 -10 38 -2','none','#8a939c',3) for i in range(3))),NIGHT)
svg('l1d-music',bed(path('M88 122 Q90 70 122 82 Q150 82 150 122','none','#e5649a',8)+rect(80,110,16,30,'#e5649a',7)+rect(142,110,16,30,'#e5649a',7)
    +''.join(f'<text x="{x}" y="{y}" font-size="{s}" fill="#f2c94c" font-family="sans-serif">{t}</text>' for x,y,s,t in [(190,100,46,'♪'),(235,75,56,'♫'),(290,115,40,'♪')])),NIGHT)
# ---- l1e: çalışma yeri ----
def laptop(x,y):return rect(x,y,84,54,'#444',5)+rect(x+6,y+6,72,42,'#bfe3f7')+rect(x-10,y+54,104,8,'#8a939c',3)
def worker(x,c):return circ(x,92,26,'#c68642')+path(f'M{x-28} 90 q2 -40 30 -34 q26 0 26 30 q-28 -18 -56 4z','#1f1610')+path(f'M{x-38} 180 V140 q0 -20 38 -20 q38 0 38 20 v40z',c)
TB=rect(40,170,320,12,'#8d6e4c',4)+rect(60,182,12,70,'#6f5338')+rect(328,182,12,70,'#6f5338')
cup=lambda x,y:rect(x,y,30,30,'#fff',5,'stroke="#555" stroke-width="3"')+path(f'M{x+30} {y+7} q16 2 0 16','none','#555',3)+path(f'M{x+8} {y-6} q-6 -10 0 -18 M{x+20} {y-6} q-6 -10 0 -18','none','#999',3)
awning=''.join(rect(i*50,0,50,42,'#c0392b' if i%2==0 else '#fff') for i in range(8))+''.join(circ(25+i*50,42,25,'#c0392b' if i%2==0 else '#fff') for i in range(8))
svg('l1e-cafe',awning+worker(150,'#2f9e62')+TB+laptop(180,108)+cup(295,140)+rect(300,80,70,50,'#3a2a1c',4)+'<text x="335" y="113" font-size="22" fill="#fff" text-anchor="middle" font-family="sans-serif">CAFÉ</text>','#f6efe4')
svg('l1e-office',''.join(rect(250+i*42,30+j*42,34,34,'#bfe3f7',2,'stroke="#6b7785" stroke-width="3"') for i in range(3) for j in range(2))
    +rect(25,40,85,130,'#8a939c',4)+''.join(rect(33,50+i*40,69,32,'#aab3bc',3)+rect(55,62+i*40,25,6,'#555',2) for i in range(3))+worker(185,'#3b4a63')+TB+laptop(215,108)+rect(316,130,26,40,'#4a7bd1',3),'#dde4ea')
svg('l1e-home',rect(20,45,85,190,'#fff',8,'stroke="#aab3bc" stroke-width="4"')+path('M20 115 H105 M90 75 v25 M90 130 v35','none','#8a939c',5)
    +path('M255 58 L315 20 L375 58','none','#b9553f',10)+rect(270,55,90,62,'#bfe3f7',2,'stroke="#8d6e4c" stroke-width="5"')+path('M315 55 v62 M270 86 h90','none','#8d6e4c',4)
    +worker(185,'#e8743b')+TB+laptop(215,108)+path('M335 170 q-22 -40 0 -46 q22 6 0 46','#4f9a4a')+rect(322,158,28,14,'#b9553f',3),'#f3ebdd')
# ---- l1f: film türleri (sinema ekranı) ----
def screen(name,sky,inner):
    seats=''.join(circ(45+i*62,246,28,'#7d2b2b') for i in range(6))
    svg('l1f-'+name,rect(35,20,330,180,sky,4,'stroke="#eee" stroke-width="6"')+inner+seats,'#1c1a24')
screen('space','#14183a',''.join(circ(x,y,3,'#fff') for x,y in [(70,50),(120,160),(160,45),(300,170),(340,60),(250,40),(90,110)])
    +circ(300,100,34,'#e8873a')+f'<ellipse cx="300" cy="100" rx="56" ry="12" fill="none" stroke="#f2c94c" stroke-width="5"/>'
    +'<g transform="rotate(40 170 110)">'+path('M170 50 Q200 80 195 150 H145 Q140 80 170 50z','#eef2f6')+circ(170,95,13,'#56ccf2')+path('M145 125 L125 165 L148 150z M195 125 L215 165 L192 150z','#c0392b')+path('M155 152 L170 190 L185 152z','#f2c94c')+'</g>')
screen('horror','#241f33',circ(305,65,26,'#f6e7a1')+path('M80 200 V110 L110 70 L140 110 V90 L170 50 L200 90 V200z','#0d0b12')+rect(100,130,18,24,'#f2c94c')+rect(160,110,18,24,'#f2c94c')
    +path('M240 185 V135 a32 32 0 0 1 64 0 V185 l-11 -12 -11 12 -10 -12 -11 12 -10 -12z','#eef2f6')+circ(260,132,6,'#241f33')+circ(284,132,6,'#241f33')+f'<ellipse cx="272" cy="155" rx="7" ry="11" fill="#241f33"/>'
    +path('M230 60 q12 -14 22 0 q10 -14 22 0 q-12 0 -22 14 q-10 -14 -22 -14z','#0d0b12'))
screen('comedy','#f6c453',circ(200,110,72,'#ffe27a','stroke="#6b4f12" stroke-width="5"')+path('M165 92 q12 -16 24 0 M212 92 q12 -16 24 0','none','#3a2a1c',6)
    +path('M155 122 H245 Q238 168 200 168 Q162 168 155 122z','#7d2b2b')+rect(166,122,68,11,'#fff')
    +''.join(f'<text x="{x}" y="{y}" font-size="30" font-weight="bold" fill="#c0392b" font-family="Arial,sans-serif" transform="rotate({r} {x} {y})">HA!</text>' for x,y,r in [(55,75,-15),(295,70,15),(60,165,10),(290,170,-10)]))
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
clock('l1g-815',8,15);clock('l1g-825',8,25);clock('l1g-840',8,40)
print('pet s5 img tamam')

# ---- Konuşma: Part 2 iki "fotoğraf" + Part 3 seçenek panosu ----
# gen_svg.py'deki person/table/win/laptop yardımcıları; dosyanın çizim kısmı çalıştırılmaz (img/sx'e yazmasın)
G={'__file__':os.path.join(HERE,'gen_svg.py')}
exec(open(G['__file__'],encoding='utf8').read().split('# 1 B1')[0],G)
person,table,win,notebook=G['person'],G['table'],G['win'],G['laptop']
def scene(name,inner,bg):svg(name[3:],inner,bg)
FL=rect(0,190,400,70,'#c9a77c')
scene('s5-s2-office',FL+win(20,20,100,70)+win(280,20,100,70)+rect(165,30,70,45,'#fff',3,'stroke="#8a939c" stroke-width="3"')+path('M175 65 l15 -18 l14 8 l20 -22','none','#2f9e62',4)
    +person(120,62,skin='a',hair='short',top='#4a7bd1',arms='right')+person(280,62,skin='d',hair='long',hc='#1f1610',top='#e5649a',arms='left')
    +table(50,155,300)+notebook(95,120)+notebook(260,120)+cup(190,125),'#dde4ea')
scene('s5-s2-home',FL+win(30,30,110,80)+rect(300,50,70,8,'#8d6e4c')+rect(308,26,10,24,'#c0392b')+rect(320,22,10,28,'#2f6690')+rect(332,30,10,20,'#2f9e62')
    +person(180,62,skin='b',hair='curly',top='#f2b134',arms='forward')+table(70,155,270)+notebook(158,120)+cup(112,125)
    +f'<ellipse cx="295" cy="142" rx="34" ry="15" fill="#8a7a6a"/>'+circ(268,140,14,'#8a7a6a')+path('M258 130 l3 -12 l9 8z M271 126 l10 -9 l1 14z','#8a7a6a')+path('M262 141 h6 M272 141 h6','none','#333',2),'#f3ebdd')
scene('s5-s3-cooking',FL+win(150,20,100,60)+person(130,62,skin='a',hair='bun',top='#5fb38a',apron=True,arms='forward')+person(270,62,skin='d',hair='short',top='#4a7bd1',apron=True,arms='forward')
    +table(40,155,320)+path('M170 130 H232 Q228 156 201 156 Q174 156 170 130z','#9aa3ad')+circ(100,146,9,'#e23b3b')+circ(122,148,8,'#e8873a')+circ(290,147,10,'#4f9a4a'),'#f3ebdd')
scene('s5-s3-sport',rect(0,190,400,70,'#c96f4a')+rect(300,40,8,160,'#555')+rect(268,35,60,42,'#fff',3,'stroke="#c0392b" stroke-width="4"')+path('M270 82 h40 l-8 26 h-24z','none','#e8743b',4)
    +person(90,66,skin='c',hair='short',top='#e23b3b',legs='#2f3e46',arms='up')+person(200,62,skin='b',hair='long',top='#4a7bd1',legs='#2f3e46',arms='up')+circ(245,48,18,'#e8873a','stroke="#7a3e1b" stroke-width="3"'),'#cfe9f6')
scene('s5-s3-quiet',FL+rect(110,100,180,110,'#8e5ea2',30)+rect(100,140,40,75,'#7d4f90',14)+rect(260,140,40,75,'#7d4f90',14)
    +person(200,66,skin='a',hair='long',hc='#7a4a24',top='#56ccf2',legs='#3b4a63',arms='hold',smile=True)+rect(350,80,7,125,'#555')+path('M333 82 h40 l-9 -28 h-22z','#f2c94c')
    +rect(40,165,36,40,'#b9553f',4)+path('M58 165 q-30 -20 -20 -55 q22 18 20 55 q0 -40 24 -52 q10 30 -24 52z','#4f9a4a')+'<text x="255" y="70" font-size="30" fill="#7d4f90" font-family="sans-serif">z z</text>','#e9e4f5')
scene('s5-s3-books',FL+rect(20,20,110,80,'#8d6e4c',4)+''.join(rect(28+i*16,30+(i%3)*4,11,60-(i%3)*4,c) for i,c in enumerate(['#c0392b','#2f6690','#2f9e62','#f2c94c','#8e5ea2','#e8743b']))
    +person(100,62,skin='b',hair='short',top='#2f9e62',arms='forward')+person(200,62,skin='c',hair='long',top='#e5649a',arms='hold')+person(300,62,skin='a',hair='bun',top='#4a7bd1',arms='forward')
    +table(40,155,320)+''.join(path(f'M{x} 140 q14 -8 28 0 q14 -8 28 0 v14 q-14 -8 -28 0 q-14 -8 -28 0z','#fff','#2f6690',3) for x in (70,172,272)),'#f6efe4')
scene('s5-s3-nophone',FL+person(90,62,skin='d',hair='curly',top='#f2b134',arms='forward')+person(310,62,skin='a',hair='long',top='#5fb38a',arms='forward')+table(30,155,340)
    +''.join(f'<ellipse cx="{x}" cy="150" rx="32" ry="7" fill="#fff" stroke="#bbb"/>'+rect(x-14,138,28,10,'#e8b465',4) for x in (90,310))
    +rect(165,122,70,33,'#8d6e4c',4)+''.join(rect(172+i*20,108,16,30,'#2b2f36',3) for i in range(3))+rect(165,132,70,23,'#a5825f',3),'#eaf1f5')
# ---- l1h: yemek kitabının fiyatı ----
def cookbook(price):
    return (rect(95,30,150,200,'#3e7a55',10)+rect(110,30,8,200,'#2c5a3f')+path('M145 125 h70 q-5 40 -35 40 t-35 -40z','#fff')+path('M165 110 q-8 -12 0 -24 M192 110 q-8 -12 0 -24','none','#fff',5)
        +rect(225,150,130,70,'#fff',10,'stroke="#c0392b" stroke-width="6"')+f'<text x="290" y="200" font-size="42" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#222">{price}</text>')
for _n,_p in (('6','£6'),('8','£8'),('12','£12')):svg('l1h-'+_n,cookbook(_p))
print('pet s5 konuşma img tamam')
