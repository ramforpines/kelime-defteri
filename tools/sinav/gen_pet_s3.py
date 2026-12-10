#!/usr/bin/env python3
"""B1 sınavları Speaking Part 3 resimli panoları (yazısız). Çıktı: ../../img/pet/s3-b1x-*.svg, s3-b1x2-*.svg
Kullanım: python3 gen_pet_s3.py"""
import os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#f6efe4'):
    open(os.path.join(OUT,name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def sun(x=340,y=44,r=22):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd34d"/>'
def grass(y=170,c='#8fc46a'):return f'<rect x="0" y="{y}" width="400" height="{260-y}" fill="{c}"/>'
def tree(x,y,s=1,c='#4f9a4a'):return f'<g transform="translate({x},{y}) scale({s})"><rect x="-5" y="0" width="10" height="46" fill="#6f5338"/><circle cx="0" cy="-8" r="28" fill="{c}"/><circle cx="-16" cy="8" r="18" fill="{c}"/><circle cx="16" cy="8" r="18" fill="{c}"/></g>'
def bench(x,y,w=90):return f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="2" fill="#8d6e4c"/><rect x="{x}" y="{y-22}" width="{w}" height="8" rx="2" fill="#8d6e4c"/><rect x="{x+6}" y="{y+8}" width="8" height="22" fill="#5a4330"/><rect x="{x+w-14}" y="{y+8}" width="8" height="22" fill="#5a4330"/><rect x="{x+6}" y="{y-22}" width="8" height="22" fill="#5a4330"/><rect x="{x+w-14}" y="{y-22}" width="8" height="22" fill="#5a4330"/>'
def cloud(x,y):return f'<g fill="#fff"><ellipse cx="{x}" cy="{y}" rx="30" ry="12"/><ellipse cx="{x+18}" cy="{y-8}" rx="18" ry="11"/></g>'

# ===== b1x: okul etkinlikleri =====
# sanat atölyesi: iki genç + şövale, boya paleti
svg('s3-b1x-art','<rect x="0" y="180" width="400" height="80" fill="#d9b98c"/>'+win(160,22,90,66)
 +'<g><rect x="40" y="70" width="100" height="78" fill="#fff" stroke="#8d6e4c" stroke-width="5"/><circle cx="75" cy="100" r="14" fill="#e5649a"/><path d="M60 140 l24 -30 l20 20 l14 -14 l12 24z" fill="#4f9a4a"/><circle cx="118" cy="92" r="8" fill="#ffd34d"/><path d="M60 148 L45 214 M120 148 L135 214 M90 148 V214" stroke="#6f5338" stroke-width="6"/></g>'
 +person(210,70,s=.9,skin='b',hair='short',top='#e8743b',legs='#3b4a63',arms='right')
 +person(300,76,s=.9,skin='a',hair='long',hc='#7a4a24',top='#5fb38a',legs='#3b4a63',arms='hold')
 +'<g transform="translate(330,170)"><path d="M0 8 q-6 -24 22 -26 q34 -2 36 22 q0 14 -16 10 q-10 -4 -8 8 q2 10 -14 8 q-20 -4 -20 -22z" fill="#d9a066"/><circle cx="14" cy="-2" r="6" fill="#d9452b"/><circle cx="30" cy="-8" r="6" fill="#4a7bd1"/><circle cx="46" cy="-2" r="6" fill="#f2c94c"/><circle cx="48" cy="14" r="6" fill="#5dbb63"/></g>','#f6efe4')
# spor turnuvası: iki takım, top, kale
svg('s3-b1x-sport',sun(60,40)+grass(150)+'<path d="M0 150 h400" stroke="#fff" stroke-width="4"/><circle cx="200" cy="205" r="28" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/>'
 +'<g stroke="#fff" stroke-width="5" fill="none"><path d="M300 150 v-60 h70 v60"/></g><path d="M304 94 h62 M304 110 h62 M304 126 h62 M318 94 v56 M334 94 v56 M350 94 v56" stroke="#fff" stroke-width="1.5" opacity=".7"/>'
 +person(60,92,s=.8,skin='b',hair='short',top='#d9452b',legs='#222',arms='up')+person(130,100,s=.8,skin='d',hair='curly',hc='#222',top='#d9452b',legs='#222',arms='right')
 +person(250,100,s=.8,skin='a',hair='short',hc='#c8862f',top='#2f6fd1',legs='#222',arms='left')
 +'<g transform="translate(190,212)"><circle r="14" fill="#fff" stroke="#333" stroke-width="2"/><path d="M0 -6 l6 4 l-2 7 h-8 l-2 -7z" fill="#333"/></g>','#cfe9f6')
# film gecesi: ekran/perde, koltuklar, patlamış mısır
svg('s3-b1x-film','<rect x="0" y="0" width="400" height="260" fill="#2b2540"/><rect x="70" y="24" width="260" height="124" rx="6" fill="#f4f1e8"/><rect x="78" y="32" width="244" height="108" fill="#5aa9d6"/><circle cx="130" cy="64" r="14" fill="#ffd34d"/><path d="M78 140 l70 -48 l50 30 l60 -40 l64 58z" fill="#4f9a4a"/>'
 '<rect x="40" y="18" width="30" height="140" fill="#a02f3d"/><rect x="330" y="18" width="30" height="140" fill="#a02f3d"/><rect x="0" y="208" width="400" height="52" fill="#3a2f55"/>'
 +person(110,128,s=.7,skin='b',hair='short',hc='#222',top='#e8743b',arms='down')+person(200,134,s=.7,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='down')+person(290,128,s=.7,skin='a',hair='bun',hc='#c8862f',top='#5fb38a',arms='down')
 +''.join(f'<g><rect x="{x}" y="192" width="70" height="46" rx="10" fill="#7a2230"/><rect x="{x+6}" y="182" width="58" height="14" rx="6" fill="#8e2a3a"/></g>' for x in (70,165,260))
 +'<g transform="translate(352,196)"><path d="M0 0 h30 l-5 42 h-20z" fill="#d9452b"/><path d="M5 0 l4 42 M15 0 v42 M25 0 l-4 42" stroke="#fff" stroke-width="3"/><circle cx="6" cy="-4" r="7" fill="#fff6c9"/><circle cx="16" cy="-8" r="7" fill="#fff6c9"/><circle cx="25" cy="-3" r="7" fill="#fff6c9"/></g>','#2b2540')
# park temizliği: çöp torbası, çöp, ağaç, gençler
svg('s3-b1x-park',sun(340,40)+cloud(90,44)+grass(150)+tree(60,66,1.1)+tree(350,82,.9)
 +person(150,70,s=.85,skin='b',hair='cap',hc='#2f6690',top='#e8743b',legs='#3b4a63',arms='hold')+person(250,76,s=.85,skin='c',hair='long',hc='#1f1610',top='#5fb38a',legs='#3b4a63',arms='right')
 +'<g transform="translate(205,168)"><path d="M0 0 q-22 6 -18 40 q18 10 36 0 q4 -34 -18 -40z" fill="#3a8f4a"/><path d="M-6 0 q6 -10 12 0" stroke="#2a6e37" stroke-width="4" fill="none"/></g>'
 '<rect x="296" y="186" width="14" height="8" rx="2" fill="#d9452b"/><ellipse cx="110" cy="214" rx="8" ry="5" fill="#fff" stroke="#bbb"/><rect x="330" y="208" width="12" height="16" rx="2" fill="#4a7bd1"/>','#cfe9f6')
# müzik yarışması: sahne, mikrofonlu genç, jüri masası
svg('s3-b1x-music','<rect x="0" y="0" width="400" height="260" fill="#3b2f5e"/><path d="M60 0 L20 150 h80z M340 0 L300 150 h80z" fill="#ffd34d" opacity=".25"/><rect x="0" y="190" width="400" height="70" fill="#7a5a3a"/><rect x="0" y="182" width="400" height="12" fill="#a07a4c"/>'
 +person(200,64,s=1,skin='b',hair='short',hc='#222',top='#e5649a',legs='#222',arms='up')
 +'<rect x="154" y="154" width="4" height="40" fill="#ccc"/><circle cx="156" cy="150" r="6" fill="#444"/><path d="M60 40 q-10 -14 0 -26 M72 46 q-10 -14 0 -26" stroke="#fff" stroke-width="3" fill="none"/>'
 '<g fill="#fff"><path d="M300 60 v34 a10 8 0 1 1 -6 -8 v-26z"/><path d="M80 90 v30 a9 7 0 1 1 -5 -7 v-23z"/></g>'
 '<rect x="260" y="200" width="120" height="14" rx="3" fill="#cfd6de"/><rect x="270" y="212" width="8" height="40" fill="#8a929a"/><rect x="362" y="212" width="8" height="40" fill="#8a929a"/>'
 '<g><rect x="280" y="176" width="22" height="22" rx="4" fill="#fff"/><rect x="320" y="176" width="22" height="22" rx="4" fill="#fff"/><rect x="284" y="180" width="14" height="14" fill="#5dbb63"/><rect x="324" y="180" width="14" height="14" fill="#5dbb63"/></g>','#3b2f5e')

# ===== b1x2: şehir merkezi fikirleri =====
# kaykay parkı: rampa + kaykaycı
svg('s3-b1x2-skate',sun(60,40)+cloud(220,50)+'<rect x="0" y="190" width="400" height="70" fill="#b8bcc2"/>'
 '<path d="M0 190 v-70 q0 70 70 70z" fill="#8a929a"/><path d="M400 190 v-90 q0 90 -90 90z" fill="#8a929a"/><rect x="150" y="170" width="100" height="20" fill="#a9aeb5"/><rect x="150" y="166" width="100" height="6" fill="#d9452b"/>'
 +person(200,34,s=.85,skin='b',hair='helmet',hc='#2f6fd1',top='#e8743b',legs='#3b4a63',arms='up')
 +'<g transform="translate(176,168)"><rect x="0" y="6" width="50" height="8" rx="4" fill="#5a4330"/><circle cx="8" cy="20" r="5" fill="#333"/><circle cx="42" cy="20" r="5" fill="#333"/></g>'
 +person(330,104,s=.55,skin='a',hair='cap',hc='#d9452b',top='#5fb38a',legs='#3b4a63',arms='down'),'#cfe9f6')
# ücretsiz internet: wifi simgesi + telefon/laptop ile oturan gençler
svg('s3-b1x2-wifi',sun(350,40)+grass(180,'#a8cf86')+'<g fill="none" stroke="#2f6fd1" stroke-width="12" stroke-linecap="round"><path d="M150 52 q50 -42 100 0"/><path d="M168 74 q32 -26 64 0"/></g><circle cx="200" cy="92" r="9" fill="#2f6fd1"/>'
 +bench(110,170,180)+person(160,104,s=.7,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='hold')+person(240,104,s=.7,skin='a',hair='short',hc='#c8862f',top='#4a7bd1',arms='hold')
 +'<rect x="152" y="140" width="18" height="28" rx="4" fill="#222"/><rect x="155" y="144" width="12" height="20" fill="#9fd3f0"/><rect x="226" y="146" width="40" height="22" rx="2" fill="#3b3f45"/><rect x="229" y="149" width="34" height="16" fill="#9fd3f0"/>','#dff0f8')
# açık hava sineması: gece, ekran, çimde oturanlar
svg('s3-b1x2-cinema','<rect width="400" height="260" fill="#1f2a4d"/><circle cx="350" cy="40" r="16" fill="#f4f1e8"/><g fill="#fff"><circle cx="40" cy="30" r="2"/><circle cx="120" cy="18" r="2"/><circle cx="260" cy="26" r="2"/><circle cx="80" cy="60" r="2"/><circle cx="310" cy="76" r="2"/></g>'
 '<rect x="196" y="140" width="8" height="40" fill="#6f5338"/><rect x="90" y="36" width="220" height="110" rx="4" fill="#f4f1e8"/><rect x="98" y="44" width="204" height="94" fill="#ffd9a0"/><circle cx="170" cy="82" r="14" fill="#fff"/><path d="M98 138 l60 -34 l50 20 l54 -28 l40 42z" fill="#e8743b"/>'
 '<rect x="0" y="180" width="400" height="80" fill="#2f5a3a"/>'
 +person(100,150,s=.55,skin='b',hair='short',hc='#222',top='#e8743b',arms='down')+person(180,156,s=.55,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='down')+person(260,150,s=.55,skin='a',hair='curly',hc='#7a4a24',top='#5fb38a',arms='down')+person(330,158,s=.55,skin='d',hair='bun',hc='#222',top='#4a7bd1',arms='down')
 +'<g fill="#e8d9b0" opacity=".9"><rect x="70" y="224" width="70" height="14" rx="6" fill="#a02f3d"/><rect x="250" y="226" width="80" height="14" rx="6" fill="#d9a066"/></g>','#1f2a4d')
# yeşil alan ve bank: ağaçlar, bank, çiçekler, gençler
svg('s3-b1x2-green',sun(340,40)+cloud(80,46)+grass(150)+tree(50,70,1.1)+tree(350,76,1)+tree(290,96,.7,'#5fae52')
 +bench(110,176,120)+person(140,100,s=.8,skin='c',hair='long',hc='#1f1610',top='#e5649a',arms='down')+person(200,100,s=.8,skin='b',hair='cap',hc='#2f6690',top='#e8743b',arms='down')
 +''.join(f'<g transform="translate({x},{y})"><path d="M0 0 v14" stroke="#3f8f4a" stroke-width="3"/><circle cy="-3" r="6" fill="{c}"/><circle cy="-3" r="2.5" fill="#ffd34d"/></g>' for x,y,c in [(260,222,'#e5649a'),(282,230,'#fff'),(304,220,'#f28c38'),(70,226,'#fff'),(92,218,'#e5649a'),(30,230,'#f28c38')]),'#cfe9f6')
# müzik sahnesi: açık sahne, grup, dinleyici gençler
svg('s3-b1x2-stage',sun(60,38)+cloud(320,50)+grass(190,'#a8cf86')+'<rect x="80" y="110" width="240" height="84" fill="#7a5a3a"/><rect x="70" y="100" width="260" height="14" fill="#a07a4c"/><rect x="80" y="54" width="8" height="48" fill="#6f5338"/><rect x="312" y="54" width="8" height="48" fill="#6f5338"/><path d="M76 56 h248 l-20 -16 h-208z" fill="#d9452b"/>'
 +person(150,40,s=.6,skin='b',hair='short',hc='#222',top='#4a7bd1',arms='hold')+person(250,40,s=.6,skin='a',hair='long',hc='#c8862f',top='#e5649a',arms='up')
 +'<g transform="translate(196,128)"><ellipse cx="0" cy="28" rx="18" ry="22" fill="#d9a066"/><rect x="-4" y="-18" width="8" height="30" fill="#8d5a3b"/><path d="M-14 28 h28 M-12 18 h24 M-12 38 h24" stroke="#8d5a3b" stroke-width="2"/></g>'
 +person(60,166,s=.45,skin='c',hair='bun',hc='#222',top='#5fb38a',arms='up')+person(120,172,s=.45,skin='d',hair='curly',hc='#222',top='#f2c94c',arms='up')+person(290,168,s=.45,skin='a',hair='cap',hc='#2f6fd1',top='#e8743b',arms='up')+person(350,172,s=.45,skin='b',hair='short',hc='#3a2a1d',top='#e5649a',arms='up')
 +'<g fill="#fff" opacity=".9"><path d="M30 120 v24 a8 6 0 1 1 -4 -6 v-18z"/><path d="M360 100 v24 a8 6 0 1 1 -4 -6 v-18z"/></g>','#cfe9f6')
