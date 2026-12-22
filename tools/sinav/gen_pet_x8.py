#!/usr/bin/env python3
"""B1 Sınav 8 · Listening Part 1 resimli şıklar ve Speaking Part 2/3 çizimleri. Çıktı: ../../img/pet/s8-{l1,p2,p3}*.svg
Kullanım: python3 gen_pet_x8.py"""
import os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,'s8-'+name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def rect(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def circ(x,y,r,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d,stroke='none',w=0,fill='none'):return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def text(x,y,s,size,c='#222'):return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-weight="bold" font-size="{size}" text-anchor="middle" fill="{c}">{s}</text>'
FLOOR=rect(0,200,400,60,'#d8c3a5');GROUND=rect(0,200,400,60,'#8fc46a');ROAD=rect(0,200,400,60,'#777')+path('M20 232 h40 M110 232 h40 M200 232 h40 M290 232 h40','#fff',5)
def wheel(x,y,r=17):return circ(x,y,r,'#222')+circ(x,y,r//3,'#bbb')
def bus(x,y):return rect(x,y,200,90,'#f2b134',14)+''.join(rect(x+14+i*45,y+14,34,32,'#bfe3f7',4) for i in range(4))+rect(x+10,y+56,180,7,'#c0392b')+wheel(x+45,y+92,18)+wheel(x+155,y+92,18)
def phone(x,y,w,h,inner):return rect(x,y,w,h,'#2b2f36',18)+rect(x+8,y+18,w-16,h-40,'#fff',5)+circ(x+w/2,y+h-11,6,'#888')+inner
# ---- l1a: şehir uygulaması ----
svg('l1a-parking',ROAD+rect(60,45,110,110,'#2f6fd1',14)+text(115,130,'P',90,'#fff')+rect(108,155,14,48,'#555')+rect(205,140,150,48,'#c0392b',14)+path('M232 140 l18 -36 h62 l22 36 Z','#c0392b',4,'#c0392b')+rect(258,112,44,26,'#bfe3f7',3)+wheel(238,190,20)+wheel(322,190,20))
svg('l1a-bus',ROAD+bus(40,88)+rect(300,60,8,142,'#555')+circ(304,55,30,'#fff','stroke="#2f6fd1" stroke-width="7"')+path('M304 55 v-18 M304 55 h14','#222',5))
svg('l1a-bench',GROUND+rect(80,95,240,16,'#a86b3c',4)+rect(80,120,120,16,'#a86b3c',4)+path('M208 128 L320 162','#a86b3c',16)+rect(70,152,260,18,'#8d5a3b',4)+path('M95 100 V215 M305 100 V215','#444',10)+path('M205 130 l14 16 l-12 6','#222',4)+path('M330 30 L372 100 H288 Z','#c0392b',7,'#fff')+text(330,90,'!',44,'#c0392b'),'#cfe9f6')
# ---- l1b: ödeme ----
coins=''.join(circ(x,y,24,'#f2c94c','stroke="#b8860b" stroke-width="5"') for x,y in ((250,170),(300,185),(278,140)))
svg('l1b-cash',FLOOR+rect(60,70,170,90,'#8fc9a0',8,'stroke="#3e7d55" stroke-width="5"')+circ(145,115,28,'#d9f0df')+text(145,127,'£',36,'#3e7d55')+coins)
svg('l1b-card',FLOOR+rect(80,60,240,150,'#2f6690',18)+rect(80,90,240,30,'#1c3d5a')+rect(108,140,50,36,'#f2c94c',6)+path('M180 180 h110','#fff',8))
svg('l1b-phone',FLOOR+phone(140,25,120,210,rect(170,80,60,40,'#2f6690',6)+rect(170,90,60,8,'#1c3d5a'))+path('M285 90 q18 25 0 50 M305 75 q30 40 0 80','#2f6fd1',7))
# ---- l1c: takas ----
svg('l1c-boots',FLOOR+''.join(path(f'M{x} 60 h55 v90 q50 5 55 35 v22 h-110 Z','#5a3a22',5,'#8d5a3b')+rect(x,200,112,12,'#333',4) for x in (70,225)))
svg('l1c-coat',FLOOR+path('M165 40 L120 70 L80 165 L115 178 L140 120 V225 H260 V120 L285 178 L320 165 L280 70 L235 40 L200 70 Z','#1f3f63',5,'#3a6ea5')+path('M200 70 V225','#1f3f63',5)+''.join(circ(215,y,6,'#f2c94c') for y in (100,135,170)))
svg('l1c-bag',FLOOR+path('M160 75 q0 -50 40 -50 q40 0 40 50','#333',10)+rect(110,65,180,160,'#d9452b',34)+rect(135,140,130,65,'#b0341f',14)+path('M150 160 h100','#f2c94c',6))
# ---- l1d: sakatlık (bacak / el ve ağrı işareti) ----
def hurt(x,y):return circ(x,y,30,'none','stroke="#e23b3b" stroke-width="7"')+path(f'M{x+34} {y-28} l20 -14 M{x+42} {y} h26 M{x+34} {y+28} l20 14','#e23b3b',7)
leg=path('M150 0 L215 120 L200 215','#e0ac7e',42)+path('M200 215 H270','#e0ac7e',34)
svg('l1d-ankle',FLOOR+leg+hurt(200,205))
svg('l1d-knee',FLOOR+leg+hurt(215,118))
svg('l1d-wrist',path('M20 215 L190 150','#e0ac7e',52)+circ(235,132,42,'#e0ac7e')+''.join(path(f'M250 {y} L325 {y-28}','#e0ac7e',18) for y in (112,135,158))+path('M225 105 L235 45','#e0ac7e',20)+hurt(188,150),'#f3ebdd')
# ---- l1e: toplanan para ----
for n in (180,200,215):
    svg(f'l1e-{n}',FLOOR+rect(150,25,100,22,'#8a5a48',5)+rect(105,45,190,180,'#d6ecf8',30,'stroke="#7fa9c4" stroke-width="6"')+''.join(circ(x,y,15,'#f2c94c','stroke="#b8860b" stroke-width="3"') for x,y in ((140,200),(172,205),(205,198),(238,206),(265,196),(155,175),(222,174)))+rect(130,75,140,70,'#fff',8)+text(200,124,f'£{n}',44))
# ---- l1f: elektrikli bisikletlerin yeri ----
def bike(x,y):return circ(x,y,24,'none','stroke="#222" stroke-width="5"')+circ(x+70,y,24,'none','stroke="#222" stroke-width="5"')+path(f'M{x} {y} L{x+22} {y-32} H{x+55} L{x+36} {y} Z M{x+55} {y-32} L{x+70} {y} M{x+55} {y-32} l-5 -18 h14 M{x+22} {y-32} l-4 -10 h-10','#2f8f5b',5)+path(f'M{x+38} {y-62} l-9 16 h10 l-6 16 l17 -22 h-10 l7 -10 Z',fill='#f2b134')
books=''.join(rect(130+i*24,70,18,46,c,2) for i,c in enumerate(('#c0392b','#2f6fd1','#3e9962','#f2b134','#7d4fa0','#e8743b')))
svg('l1f-library',rect(0,215,400,45,'#bbb')+rect(70,50,260,165,'#d9c7a8')+path('M55 52 L200 8 L345 52 Z',fill='#8a5a48')+books+path('M122 118 h156','#6f5338',7)+rect(175,140,50,75,'#6f4a3a')+bike(65,215)+bike(245,215),'#cfe9f6')
svg('l1f-station',rect(0,215,400,45,'#bbb')+rect(20,60,190,155,'#c9806a')+rect(10,48,210,16,'#8a5a48')+circ(115,95,24,'#fff','stroke="#333" stroke-width="4"')+path('M115 95 v-14 M115 95 h11','#222',4)+rect(45,135,44,80,'#bfe3f7')+rect(130,135,44,80,'#bfe3f7')+rect(232,100,160,75,'#c0392b',16)+''.join(rect(x,115,36,28,'#bfe3f7',4) for x in (244,290,336))+path('M225 190 H400','#444',6)+bike(250,222),'#cfe9f6')
tree=lambda x,y:rect(x-7,y,14,60,'#6f5338')+circ(x,y-8,36,'#4f9a4a')
svg('l1f-park',GROUND+tree(60,140)+tree(340,140)+circ(200,45,22,'#ffd34d')+path('M0 240 Q200 200 400 240','#d8c3a5',22)+bike(120,200)+bike(215,200),'#cfe9f6')
# ---- l1g: hediye ----
svg('l1g-soup',FLOOR+path('M95 130 H305 Q295 215 200 215 Q105 215 95 130 Z','#27457d',4,'#4a7bd1')+f'<ellipse cx="200" cy="130" rx="105" ry="20" fill="#e8743b" stroke="#27457d" stroke-width="4"/>'+path('M160 100 q-12 -18 0 -36 M200 96 q-12 -18 0 -36 M240 100 q-12 -18 0 -36','#aaa',6)+path('M285 130 L355 80','#999',10),'#f3ebdd')
mag=lambda a,c:f'<g transform="rotate({a} 200 135)">'+rect(135,45,130,180,c,6)+rect(148,58,104,30,'#fff',3)+circ(200,135,30,'#f2c94c')+path('M155 185 h90 M155 202 h65','#fff',7)+'</g>'
svg('l1g-magazines',FLOOR+mag(-14,'#3e9962')+mag(9,'#c0392b'))
svg('l1g-plant',FLOOR+''.join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="44" fill="#4f9a4a" transform="rotate({a} {x} {y})"/>' for x,y,a in ((165,100,-38),(235,100,38),(200,75,0)))+path('M140 140 H260 L240 220 H160 Z','#8a4a2a',5,'#c96f45'),'#f3ebdd')
# ---- l1h: biriktirme ----
svg('l1h-tent',GROUND+circ(330,45,22,'#ffd34d')+path('M60 215 L200 55 L340 215 Z','#a8481c',5,'#e8743b')+path('M160 215 L200 100 L240 215 Z',fill='#5a2a12'),'#cfe9f6')
svg('l1h-camera',FLOOR+rect(155,55,80,32,'#333',6)+rect(80,75,240,130,'#444',16)+circ(200,140,52,'#222')+circ(200,140,30,'#4a7bd1')+circ(186,127,9,'#bfe3f7')+rect(272,90,30,20,'#f2c94c',3))
skate=lambda x:path(f'M{x} 55 h55 v75 q55 5 62 45 H{x} Z','#27457d',5,'#4a7bd1')+path(f'M{x+10} 80 h35 M{x+10} 105 h35','#fff',5)+''.join(wheel(x+d,200,17) for d in (18,58,98))
svg('l1h-skates',FLOOR+skate(55)+skate(230))
# ---- Konuşma Part 2: iki yardım sahnesi ----
bag=lambda x,y:path(f'M{x+8} {y} q12 -26 24 0','#555',4)+rect(x,y,40,44,'#c98b4a',4)+circ(x+12,y,8,'#5dbb63')+circ(x+28,y,8,'#e23b3b')
houses=''.join(rect(x,70,90,130,c)+path(f'M{x-6} 72 L{x+45} 30 L{x+96} 72 Z',fill='#8a5a48')+rect(x+18,95,24,28,'#bfe3f7',3)+rect(x+56,150,22,50,'#6f4a3a') for x,c in ((20,'#e3c29b'),(150,'#c9806a'),(285,'#cfd6de')))
svg('p2-bags',houses+rect(0,200,400,60,'#bbb')+person(135,92,skin='b',hair='short',top='#4a7bd1',legs='#3b4a63',arms='down')+bag(88,180)+bag(145,180)+person(275,100,s=.95,skin='a',hair='bun',hc='#e8e8e8',top='#7d4fa0',legs='#555',arms='left'),'#cfe9f6')
box=lambda x:rect(x,118,90,48,'#b98a55',3)+path(f'M{x} 118 l-12 -16 M{x+90} 118 l12 -16','#8d6236',6)+path(f'M{x+14} 112 h62','#d9452b',10)+path(f'M{x+20} 102 h50','#3e9962',10)
svg('p2-boxes',FLOOR+win(30,20,90,60)+win(280,20,90,60)+person(110,66,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='forward')+person(290,66,skin='d',hair='curly',hc='#1f1610',top='#5fb38a',arms='forward')+table(30,166,340)+box(65)+box(245)+path('M175 160 h50','#4a7bd1',12)+path('M180 148 h40','#f2b134',10),'#f3ebdd')
# ---- Konuşma Part 3: yalnız yaşayan yaşlılar için fikirler ----
svg('p3-screen',ROAD+rect(40,55,200,12,'#555')+path('M50 67 V200 M230 67 V200','#555',8)+rect(75,80,130,70,'#222',6)+''.join(path(f'M88 {y} h60 M172 {y} h20','#ffd34d',6) for y in (98,116,134))+person(305,90,skin='a',hair='short',hc='#cfcfcf',top='#3e9962',legs='#3b4a63'))
svg('p3-lesson',FLOOR+win(150,20,100,66)+person(125,66,skin='b',hair='long',hc='#7a4a24',top='#e8743b',arms='right')+person(280,66,skin='a',hair='bald',hc='#ddd',top='#4a7bd1',arms='left')+table(50,152,300)+rect(184,112,34,58,'#2b2f36',7)+rect(189,120,24,40,'#9fd3f0',3),'#f3ebdd')
veg=''.join(circ(x+d,188-(d%2)*6,11,'#4f9a4a') for x in (45,265) for d in (10,27,45,62,80))+circ(70,182,6,'#e23b3b')+circ(320,184,6,'#f28c38')
svg('p3-garden',rect(0,30,110,170,'#c9806a')+rect(290,50,110,150,'#cfd6de')+''.join(rect(x,y,26,30,'#bfe3f7',3) for x,y in ((18,55),(62,55),(18,105),(62,105),(310,75),(355,75),(310,125),(355,125)))+GROUND+person(150,96,skin='d',hair='cap',hc='#2f6690',top='#5fb38a',legs='#3b4a63')+person(250,96,skin='a',hair='bun',hc='#ddd',top='#7d4fa0',legs='#555')+rect(40,195,100,26,'#8d5a3b',4)+rect(260,195,100,26,'#8d5a3b',4)+veg,'#cfe9f6')
pin=lambda x,y:path(f'M{x} {y} q-18 -22 -18 -34 a18 18 0 0 1 36 0 q0 12 -18 34 Z',fill='#e23b3b')+rect(x-8,y-42,16,12,'#fff')+path(f'M{x-11} {y-41} L{x} {y-50} L{x+11} {y-41} Z',fill='#fff')
svg('p3-app',FLOOR+rect(125,8,150,244,'#2b2f36',22)+rect(135,28,130,198,'#e4f0d8',5)+path('M135 90 H265 M135 165 H265 M180 28 V226','#fff',12)+pin(160,80)+pin(228,135)+pin(165,215)+circ(200,239,7,'#888'))
flags=path('M0 20 Q200 70 400 20','#555',3)+''.join(path(f'M{x} {y} h24 l-12 22 Z',fill=c) for x,y,c in ((35,28,'#e23b3b'),(95,39,'#f2c94c'),(155,44,'#4a7bd1'),(220,44,'#5dbb63'),(285,39,'#e5649a'),(345,29,'#f28c38')))
svg('p3-party',rect(0,200,400,60,'#999')+flags+person(70,84,skin='a',hair='short',hc='#ddd',top='#3e9962',arms='forward')+person(155,84,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='forward')+person(245,84,skin='d',hair='curly',hc='#1f1610',top='#4a7bd1',arms='forward')+person(330,84,skin='b',hair='bun',hc='#7a4a24',top='#e8743b',arms='forward')+table(20,168,360,'#f4f1e8')+''.join(f'<ellipse cx="{x}" cy="166" rx="22" ry="6" fill="#d9452b"/>' for x in (70,155,245,330)),'#cfe9f6')
print('s8 img tamam')
