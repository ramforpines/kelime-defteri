#!/usr/bin/env python3
"""PET Listening Part 1 resimli şıklar (l1a, l1c, l1d, l1e, l1f, l1g). Çıktı: ../../img/pet/l1*.svg
Kullanım: python3 gen_pet_l1_a.py"""
import os, math
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
FLOOR='<rect x="0" y="200" width="400" height="60" fill="#d8c3a5"/>'
# ---- l1a: fiyat etiketleri (aynı kalıp, aynı renk) ----
def tag(name,txt):
    svg(name,FLOOR+'<g transform="rotate(-6 200 120)"><path d="M90 70 h170 l50 50 l-50 50 h-170 a14 14 0 0 1 -14 -14 v-72 a14 14 0 0 1 14 -14z" fill="#f2c94c" stroke="#b8902a" stroke-width="5"/>'
     '<circle cx="282" cy="120" r="9" fill="#eaf1f5" stroke="#b8902a" stroke-width="4"/><path d="M291 120 C330 90 350 60 360 40" stroke="#555" stroke-width="3" fill="none"/>'
     f'<text x="170" y="136" font-family="Arial,Helvetica,sans-serif" font-weight="bold" font-size="56" text-anchor="middle" fill="#222">{txt}</text></g>')
tag('l1a-1250','£12.50');tag('l1a-920','£9.20');tag('l1a-950','£9.50')
# ---- l1c: saat yüzleri ----
def clock(name,h,m):
    cx,cy=200,125
    s='<circle cx="200" cy="125" r="100" fill="#fff" stroke="#333" stroke-width="8"/>'
    for i in range(12):
        a=math.radians(i*30);r1,r2=(80,92) if i%3 else (76,92)
        s+=f'<line x1="{cx+r1*math.sin(a):.1f}" y1="{cy-r1*math.cos(a):.1f}" x2="{cx+r2*math.sin(a):.1f}" y2="{cy-r2*math.cos(a):.1f}" stroke="#333" stroke-width="{5 if i%3==0 else 3}"/>'
    ha=math.radians((h%12)*30+m*0.5);ma=math.radians(m*6)
    s+=f'<line x1="{cx}" y1="{cy}" x2="{cx+52*math.sin(ha):.1f}" y2="{cy-52*math.cos(ha):.1f}" stroke="#222" stroke-width="9" stroke-linecap="round"/>'
    s+=f'<line x1="{cx}" y1="{cy}" x2="{cx+78*math.sin(ma):.1f}" y2="{cy-78*math.cos(ma):.1f}" stroke="#c0392b" stroke-width="5" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="7" fill="#222"/>'
    svg(name,s+'<rect x="150" y="232" width="100" height="8" rx="4" fill="#bbb"/>')
clock('l1c-1015',10,15);clock('l1c-1030',10,30);clock('l1c-1045',10,45)
# ---- l1d: hava ----
def cloud(x,y,c,s=1):
    return f'<g transform="translate({x},{y}) scale({s})" fill="{c}"><ellipse cx="0" cy="0" rx="60" ry="30"/><circle cx="-25" cy="-18" r="28"/><circle cx="22" cy="-26" r="34"/></g>'
sun='<circle cx="200" cy="120" r="48" fill="#ffd34d"/>'+''.join(f'<line x1="{200+66*math.cos(math.radians(i*30)):.1f}" y1="{120+66*math.sin(math.radians(i*30)):.1f}" x2="{200+92*math.cos(math.radians(i*30)):.1f}" y2="{120+92*math.sin(math.radians(i*30)):.1f}" stroke="#ffd34d" stroke-width="9" stroke-linecap="round"/>' for i in range(12))
svg('l1d-sunny',sun+'<rect x="0" y="215" width="400" height="45" fill="#8fc46a"/>','#bfe3f7')
rain=cloud(200,100,'#7f8c99',1.4)+''.join(f'<line x1="{x}" y1="{y}" x2="{x-10}" y2="{y+26}" stroke="#2f7fc1" stroke-width="6" stroke-linecap="round"/>' for x,y in [(130,160),(170,175),(210,160),(250,175),(290,160),(150,200),(230,200),(270,200)])
svg('l1d-rainy',rain+'<rect x="0" y="235" width="400" height="25" fill="#8fc46a"/>','#bfc9d2')
wind=''.join(f'<path d="{d}" stroke="#4a6a85" stroke-width="8" fill="none" stroke-linecap="round"/>' for d in ['M50 90 H250 a28 28 0 1 0 -28 -28','M30 135 H320 a32 32 0 1 1 -32 32','M70 180 H200 a24 24 0 1 1 -24 24'])+cloud(330,50,'#fff',.5)
svg('l1d-windy',wind+'<rect x="0" y="235" width="400" height="25" fill="#8fc46a"/>','#dbe9f1')
# ---- l1e: yerler ----
cafe=FLOOR+'<rect x="80" y="80" width="240" height="125" fill="#e9c9a0"/><path d="M70 80 h260 l-14 -40 h-232z" fill="#c0392b"/>'+''.join(f'<path d="M{70+i*43.3:.0f} 80 l{3 if i<3 else -3} -40" stroke="#fff" stroke-width="0"/>' for i in range(0))+''.join(f'<rect x="{82+i*52}" y="40" width="26" height="40" fill="#fff" opacity=".8"/>' for i in range(5))+'<rect x="104" y="110" width="80" height="60" fill="#bfe3f7" stroke="#8d6e4c" stroke-width="5"/><rect x="216" y="110" width="60" height="95" fill="#8d6e4c"/><circle cx="266" cy="160" r="4" fill="#f2c94c"/><path d="M130 130 h28 v14 a14 14 0 0 1 -28 0z M158 134 h8 v8 h-8" fill="#fff" stroke="#555" stroke-width="3"/>'
svg('l1e-cafe',cafe,'#dbe9f1')
station=FLOOR+'<rect x="60" y="90" width="200" height="115" fill="#b9553f"/><path d="M50 90 h220 l-20 -30 h-180z" fill="#6b4a3a"/><circle cx="160" cy="105" r="0" fill="#fff"/><rect x="95" y="120" width="40" height="85" fill="#7d4a3a"/><rect x="190" y="120" width="50" height="40" fill="#bfe3f7" stroke="#6b4a3a" stroke-width="4"/>'+'<g transform="translate(160,62)"><circle r="20" fill="#fff" stroke="#333" stroke-width="4"/><path d="M0 0 V-13 M0 0 L9 4" stroke="#333" stroke-width="3" stroke-linecap="round"/></g>'+'<rect x="260" y="150" width="140" height="40" fill="#3a6ea5"/><rect x="270" y="158" width="26" height="16" fill="#bfe3f7"/><rect x="306" y="158" width="26" height="16" fill="#bfe3f7"/><rect x="342" y="158" width="26" height="16" fill="#bfe3f7"/><circle cx="290" cy="194" r="9" fill="#333"/><circle cx="360" cy="194" r="9" fill="#333"/><rect x="0" y="203" width="400" height="6" fill="#777"/>'
svg('l1e-station',station,'#dbe9f1')
def tree(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})"><rect x="-7" y="0" width="14" height="60" fill="#6f5338"/><circle cx="0" cy="-10" r="42" fill="#4f9a4a"/><circle cx="-28" cy="10" r="26" fill="#5aae55"/><circle cx="28" cy="10" r="26" fill="#5aae55"/></g>'
park='<rect x="0" y="150" width="400" height="110" fill="#8fc46a"/><circle cx="340" cy="45" r="20" fill="#ffd34d"/>'+tree(90,80)+tree(320,100,.8)+'<path d="M180 260 q20 -60 50 -110" stroke="#e9d8b4" stroke-width="30" fill="none"/><g transform="translate(170,185)"><rect x="0" y="0" width="110" height="10" fill="#8d5a3b"/><rect x="0" y="-26" width="110" height="8" fill="#8d5a3b"/><rect x="6" y="10" width="8" height="26" fill="#6f5338"/><rect x="96" y="10" width="8" height="26" fill="#6f5338"/></g>'
svg('l1e-park',park,'#cfe9f6')
# ---- l1f: yapılacaklar ----
paper='<rect x="0" y="200" width="400" height="60" fill="#d8c3a5"/>'
write=paper+'<rect x="100" y="45" width="190" height="150" rx="6" fill="#fff" stroke="#bbb" stroke-width="3"/>'+''.join(f'<path d="M122 {80+i*26} h{146 if i<3 else 90}" stroke="#4a6a85" stroke-width="5" stroke-linecap="round"/>' for i in range(4))+'<g transform="rotate(35 300 150)"><rect x="290" y="80" width="18" height="120" fill="#f2c94c"/><path d="M290 200 h18 l-9 24z" fill="#e8c9a0"/><path d="M296 216 h6 l-3 8z" fill="#333"/><rect x="290" y="72" width="18" height="12" fill="#e5649a"/></g>'
svg('l1f-write',write)
def photo(x,y,w,h,r,sky,hill): return f'<g transform="rotate({r} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="#bbb" stroke-width="2"/><rect x="{x+8}" y="{y+8}" width="{w-16}" height="{h-26}" fill="{sky}"/><circle cx="{x+w-30}" cy="{y+28}" r="10" fill="#ffd34d"/><path d="M{x+8} {y+h-18} l{(w-16)*.35:.0f} -34 l{(w-16)*.3:.0f} 22 l{(w-16)*.35:.0f} -26 v38z" fill="{hill}"/></g>'
svg('l1f-photos',paper+photo(60,60,140,110,-8,'#9fd3f0','#4f9a4a')+photo(200,80,140,110,7,'#f6c7a0','#7a6aa5'))
printer=paper+'<rect x="110" y="100" width="190" height="80" rx="10" fill="#9aa3ad"/><rect x="130" y="60" width="150" height="45" fill="#fff" stroke="#bbb" stroke-width="3"/><path d="M142 78 h90 M142 92 h60" stroke="#4a6a85" stroke-width="4" stroke-linecap="round"/><rect x="125" y="135" width="160" height="14" fill="#555"/><rect x="140" y="148" width="130" height="70" fill="#fff" stroke="#bbb" stroke-width="3"/><path d="M155 168 h100 M155 184 h70 M155 200 h90" stroke="#4a6a85" stroke-width="4" stroke-linecap="round"/><circle cx="278" cy="118" r="6" fill="#4fbf6a"/>'
svg('l1f-print',printer)
# ---- l1g: enstrümanlar ----
BG='#eaf1f5'
guitar=FLOOR+'<g transform="rotate(30 200 130)"><rect x="193" y="10" width="14" height="110" fill="#6f5338"/><rect x="188" y="0" width="24" height="26" rx="4" fill="#4a3526"/><ellipse cx="200" cy="170" rx="46" ry="40" fill="#c98b5e"/><ellipse cx="200" cy="120" rx="32" ry="28" fill="#c98b5e"/><circle cx="200" cy="150" r="14" fill="#3a2a1c"/><rect x="180" y="190" width="40" height="8" fill="#6f5338"/>'+''.join(f'<line x1="{x}" y1="26" x2="{x}" y2="190" stroke="#eee" stroke-width="1.5"/>' for x in (194,198,202,206))+'</g>'
svg('l1g-guitar',guitar)
keys=''.join(f'<rect x="{70+i*40}" y="90" width="40" height="110" fill="#fff" stroke="#333" stroke-width="3"/>' for i in range(7))+''.join(f'<rect x="{70+i*40+28}" y="90" width="24" height="68" fill="#222"/>' for i in (0,1,3,4,5))
svg('l1g-piano','<rect x="55" y="60" width="290" height="40" rx="6" fill="#4a3526"/>'+keys+'<rect x="55" y="198" width="290" height="14" fill="#4a3526"/>')
violin=FLOOR+'<g transform="rotate(-35 200 130)"><rect x="194" y="0" width="12" height="110" fill="#3a2a1c"/><path d="M194 0 q-12 -2 -6 14 M206 0 q12 -2 6 14" stroke="#3a2a1c" stroke-width="6" fill="none"/><path d="M200 90 c-40 -10 -52 20 -30 40 c-22 20 -4 62 30 62 c34 0 52 -42 30 -62 c22 -20 10 -50 -30 -40z" fill="#b5651d"/><path d="M186 120 q-6 8 0 16 M214 120 q6 8 0 16" stroke="#3a2a1c" stroke-width="4" fill="none"/><rect x="186" y="170" width="28" height="6" fill="#3a2a1c"/>'+''.join(f'<line x1="{x}" y1="14" x2="{x}" y2="176" stroke="#eee" stroke-width="1.2"/>' for x in (197,200,203))+'</g><line x1="60" y1="190" x2="340" y2="70" stroke="#6f4a2a" stroke-width="4"/>'
svg('l1g-violin',violin)
