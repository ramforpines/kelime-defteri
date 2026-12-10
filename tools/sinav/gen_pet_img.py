#!/usr/bin/env python3
"""PET görselleri (pilot): dinleme P1 şıkları + konuşma P3 panosu. Çıktı: ../../img/pet/*.svg
gen_svg.py'deki person() yardımcısını kullanır. Kullanım: python3 gen_pet_img.py"""
import os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#f6efe4',vb='0 0 400 260'):
    open(os.path.join(OUT,name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
# ---- Dinleme Part 1: "What did the boy buy for his grandmother?" ----
svg('l1b-scarf','<rect x="0" y="190" width="400" height="70" fill="#d8c3a5"/>'
 '<g transform="rotate(-8 200 110)"><rect x="70" y="86" width="250" height="46" rx="8" fill="#c0392b"/>'
 +''.join(f'<rect x="{100+i*42}" y="86" width="14" height="46" fill="#f6efe4"/>' for i in range(5))
 +''.join(f'<path d="M{x} 132 v16" stroke="#c0392b" stroke-width="3"/>' for x in range(76,316,12))+'</g>'
 '<g transform="rotate(6 290 160)"><rect x="262" y="120" width="46" height="84" rx="8" fill="#c0392b"/><rect x="262" y="150" width="46" height="14" fill="#f6efe4"/>'
 +''.join(f'<path d="M{x} 204 v16" stroke="#c0392b" stroke-width="3"/>' for x in range(266,308,10))+'</g>',bg='#eaf1f5')
svg('l1b-book','<rect x="0" y="190" width="400" height="70" fill="#d8c3a5"/>'
 '<rect x="110" y="60" width="140" height="130" rx="6" fill="#2f7d4f"/><rect x="122" y="60" width="128" height="130" rx="4" fill="#3e9962"/><rect x="104" y="64" width="12" height="122" fill="#1f5c38"/>'
 '<circle cx="186" cy="110" r="22" fill="#f2c94c"/><path d="M186 94 q-8 14 0 28 q8 -14 0 -28z M170 110 q14 -8 28 0 q-14 8 -28 0z" fill="#e67e22"/>'
 '<path d="M150 150 h72 M150 166 h54" stroke="#e9f6ee" stroke-width="5" stroke-linecap="round"/>'
 '<rect x="250" y="70" width="60" height="118" rx="3" fill="#fff" stroke="#ddd" transform="rotate(8 280 130)" opacity=".0"/>',bg='#eaf1f5')
svg('l1b-flowers','<rect x="0" y="190" width="400" height="70" fill="#d8c3a5"/>'
 '<path d="M150 120 l100 0 l-18 82 h-64z" fill="#c9a77c"/><rect x="142" y="112" width="116" height="14" rx="4" fill="#b58b56"/>'
 +''.join(f'<path d="M{x} 112 q{d} -40 {d*2} -64" stroke="#3f8f4a" stroke-width="4" fill="none"/>' for x,d in [(170,-14),(200,0),(230,14)])
 +''.join(f'<g transform="translate({x},{y})">'+''.join(f'<circle cx="{dx}" cy="{dy}" r="11" fill="{c}"/>' for dx,dy in [(0,-13),(13,0),(0,13),(-13,0)])+'<circle r="8" fill="#f2c94c"/></g>' for x,y,c in [(144,48,'#e5649a'),(200,34,'#f28c38'),(258,50,'#e5649a'),(172,72,'#fff')]),bg='#eaf1f5')
# ---- Konuşma Part 3: "Mia works very hard. What could she do to relax?" ----
def rel(name,inner,bg): svg('s3-'+name,inner,bg)
rel('fishing','<rect x="0" y="120" width="400" height="140" fill="#5aa9d6"/><path d="M0 150 q50 -10 100 0 t100 0 t100 0 t100 0" stroke="#8fcbe8" stroke-width="4" fill="none"/><path d="M0 190 q50 -10 100 0 t100 0 t100 0 t100 0" stroke="#8fcbe8" stroke-width="4" fill="none"/>'
 '<circle cx="330" cy="50" r="22" fill="#ffd34d"/><rect x="0" y="118" width="190" height="14" fill="#8d6e4c"/><rect x="20" y="132" width="10" height="60" fill="#6f5338"/><rect x="150" y="132" width="10" height="60" fill="#6f5338"/>'
 +person(95,36,skin='b',hair='cap',hc='#2f6690',top='#e8743b',arms='right')+'<path d="M135 92 L290 40 M290 40 L290 160" stroke="#444" stroke-width="3" fill="none"/><ellipse cx="290" cy="170" rx="16" ry="8" fill="#f2994a"/><path d="M304 170 l12 -8 v16z" fill="#f2994a"/>','#cfe9f6')
rel('cooking','<rect x="0" y="170" width="400" height="90" fill="#c9a77c"/>'+win(150,20,100,60)+table(20,150,360)
 +person(150,52,skin='c',hair='long',hc='#1f1610',top='#e5649a',apron=True,arms='forward')+'<rect x="200" y="124" width="70" height="26" rx="4" fill="#9aa3ad"/><path d="M215 112 q-6 -14 0 -22 M235 112 q-6 -14 0 -22 M255 112 q-6 -14 0 -22" stroke="#bbb" stroke-width="4" fill="none"/><ellipse cx="90" cy="146" rx="34" ry="8" fill="#f3d9a4"/><circle cx="80" cy="140" r="7" fill="#e23b3b"/><circle cx="98" cy="141" r="7" fill="#5dbb63"/>','#f3ebdd')
rel('swimming','<rect x="0" y="0" width="400" height="90" fill="#dbeaf0"/><rect x="0" y="90" width="400" height="170" fill="#4fb3d9"/>'
 +''.join(f'<path d="M0 {y} q25 -8 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0" stroke="#bfe8f5" stroke-width="3" fill="none"/>' for y in (130,175,220))
 +'<rect x="0" y="152" width="400" height="5" fill="#fff"/>'+'<g transform="translate(180,138)"><circle cx="0" cy="0" r="16" fill="#e0ac7e"/><path d="M-16 -2 q16 -22 32 0z" fill="#e5649a"/><path d="M14 4 l34 -22 M-6 14 l-30 -8" stroke="#e0ac7e" stroke-width="9" stroke-linecap="round"/></g>'
 +'<path d="M215 112 q12 -8 24 0 M228 100 l4 -8" stroke="#fff" stroke-width="3" fill="none"/>','#dbeaf0')
rel('dog','<rect x="0" y="170" width="400" height="90" fill="#8fc46a"/><circle cx="340" cy="46" r="22" fill="#ffd34d"/><path d="M40 170 v-70 M20 120 q20 -50 40 0z" stroke="#6f5338" stroke-width="8" fill="#4f9a4a"/><circle cx="48" cy="92" r="30" fill="#4f9a4a"/><rect x="44" y="110" width="8" height="64" fill="#6f5338"/>'
 +person(170,56,skin='a',hair='long',hc='#7a4a24',top='#4a7bd1',legs='#3b4a63',arms='right')
 +'<path d="M221 126 q40 30 62 44" stroke="#c0392b" stroke-width="3" fill="none"/><g transform="translate(290,150)"><ellipse cx="0" cy="8" rx="30" ry="16" fill="#c98b5e"/><circle cx="30" cy="-4" r="13" fill="#c98b5e"/><path d="M36 -14 q10 8 4 18" fill="#8d5a3b" stroke="#8d5a3b" stroke-width="5"/><circle cx="34" cy="-6" r="2" fill="#222"/><circle cx="43" cy="0" r="3" fill="#222"/><rect x="-22" y="18" width="7" height="20" rx="3" fill="#c98b5e"/><rect x="14" y="18" width="7" height="20" rx="3" fill="#c98b5e"/><path d="M-30 4 q-14 -14 -8 -24" stroke="#c98b5e" stroke-width="6" fill="none" stroke-linecap="round"/></g>','#d9eefa')
rel('reading','<rect x="0" y="190" width="400" height="70" fill="#b99a74"/><rect x="60" y="110" width="250" height="90" rx="22" fill="#8e5ea2"/><rect x="50" y="96" width="46" height="104" rx="16" fill="#7d4f90"/><rect x="276" y="96" width="46" height="104" rx="16" fill="#7d4f90"/>'
 +person(190,30,skin='d',hair='curly',hc='#1f1610',top='#f2b134',arms='hold')+'<g transform="translate(168,124)"><rect width="44" height="30" rx="3" fill="#2f6690"/><rect x="20" width="4" height="30" fill="#fff" opacity=".5"/></g>'
 '<rect x="350" y="70" width="8" height="125" fill="#555"/><path d="M335 70 h38 l-8 -26 h-22z" fill="#f2c94c"/><circle cx="354" cy="78" r="30" fill="#f2c94c" opacity=".18"/>','#f3ebdd')
rel('painting','<rect x="0" y="190" width="400" height="70" fill="#c9a77c"/>'+win(290,24,90,64)
 +'<path d="M130 190 l30 -96 M230 190 l-30 -96 M180 190 l0 -80" stroke="#6f5338" stroke-width="7"/><rect x="110" y="40" width="140" height="100" rx="3" fill="#fff" stroke="#6f5338" stroke-width="6"/><path d="M116 120 l40 -40 l30 28 l24 -20 l36 32 v14h-130z" fill="#5fb38a"/><circle cx="210" cy="62" r="12" fill="#f2c94c"/>'
 +person(80,58,skin='a',hair='bun',hc='#7a4a24',top='#5fb38a',legs='#3b4a63',arms='right')+'<ellipse cx="42" cy="150" rx="22" ry="14" fill="#e9c99b"/><circle cx="34" cy="146" r="4" fill="#e23b3b"/><circle cx="46" cy="142" r="4" fill="#4a7bd1"/><circle cx="52" cy="152" r="4" fill="#f2c94c"/>','#f3ebdd')
rel('dancing','<rect width="400" height="260" fill="#2b2147"/><rect x="0" y="200" width="400" height="60" fill="#3d2f66"/><path d="M200 0 v34" stroke="#bbb" stroke-width="3"/><circle cx="200" cy="52" r="18" fill="#d9d9ef"/>'
 +''.join(f'<path d="M200 52 L{x} 200" stroke="{c}" stroke-width="14" opacity=".14"/>' for x,c in [(40,'#e5649a'),(120,'#56ccf2'),(290,'#f2c94c'),(370,'#6fcf97')])
 +person(130,70,skin='c',hair='long',hc='#1f1610',top='#e5649a',legs='#3b3b55',arms='up')+person(240,74,skin='b',hair='short',hc='#2a1d14',top='#56ccf2',legs='#3b3b55',arms='up')+'<text x="40" y="110" font-size="26" fill="#f2c94c" font-family="sans-serif">♪</text><text x="330" y="130" font-size="24" fill="#6fcf97" font-family="sans-serif">♫</text>','#2b2147')
print('pet img tamam')
