#!/usr/bin/env python3
"""B1 Speaking Part 2 için ikinci fotoğraflar (karşılaştırma). Çıktı: ../../img/sx/b1-restaurant.svg, b1-bikeshop.svg"""
import os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','sx')
def svg(name,inner,bg='#f6efe4'):
    open(os.path.join(OUT,name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
def plate(x,y,c='#d9452b'):return f'<ellipse cx="{x}" cy="{y}" rx="22" ry="6" fill="#fff" stroke="#ccc"/><ellipse cx="{x}" cy="{y-2}" rx="14" ry="3.5" fill="{c}"/>'
# Restoranda yemek: masada iki kişi, ayakta garson
svg('b1-restaurant','<rect x="0" y="170" width="400" height="90" fill="#a9825a"/>'+win(40,24,90,64,'#f2c27a')+win(270,24,90,64,'#f2c27a')
 +'<path d="M170 20 v26 M170 46 a16 10 0 0 0 32 0 M186 20 v26" stroke="#8a6d3b" stroke-width="3" fill="#f7d774"/><circle cx="186" cy="56" r="10" fill="#f7d774"/>'
 +person(95,62,skin='a',hair='long',hc='#1f1610',top='#e5649a',arms='forward')+person(215,62,hair='short',top='#4a7bd1',arms='forward')
 +table(50,150,200,'#7a4b2a')+'<rect x="50" y="146" width="200" height="6" fill="#fff"/>'+plate(100,142)+plate(200,142,'#e8b04a')
 +'<rect x="140" y="128" width="8" height="18" rx="2" fill="#7ec8e3"/><rect x="150" y="132" width="7" height="14" rx="2" fill="#e23b3b"/>'
 +person(320,60,skin='c',hair='short',hc='#1f1610',top='#222',arms='hold',extra='<path d="M-12 52 l12 22 l12 -22z" fill="#fff"/><rect x="-8" y="76" width="16" height="4" fill="#d9452b"/>'),bg='#f3e0c2')
# Bisiklet dükkanı: satıcı ve müşteri, duvarda yeni bisikletler
def bike(x,y,c):return (f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#333" stroke-width="4"/><circle cx="{x+72}" cy="{y}" r="22" fill="none" stroke="#333" stroke-width="4"/>'
 f'<path d="M{x} {y} L{x+30} {y-34} L{x+58} {y-34} L{x+72} {y} M{x+30} {y-34} L{x+36} {y} L{x+58} {y-34} M{x+36} {y} L{x} {y}" stroke="{c}" stroke-width="5" fill="none"/><path d="M{x+56} {y-34} l-4 -10 h12" stroke="#333" stroke-width="3" fill="none"/>')
svg('b1-bikeshop','<rect x="0" y="180" width="400" height="80" fill="#c8ccd0"/><rect x="0" y="0" width="400" height="180" fill="#e6edf2"/>'
 +'<rect x="270" y="20" width="110" height="40" rx="4" fill="#2f6fb0"/><path d="M284 40 h82" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 6"/>'
 +bike(24,150,'#d9452b')+bike(130,150,'#2f9e5b')
 +person(250,70,skin='b',hair='short',top='#2f6fb0',arms='right')+person(330,76,skin='c',hair='long',hc='#1f1610',top='#f2994a',arms='forward')
 +bike(250,216,'#f2c94c').replace('stroke-width="4"','stroke-width="4"')
 +'<rect x="190" y="150" width="46" height="30" rx="3" fill="#8d6e4c"/><rect x="196" y="156" width="34" height="8" fill="#f6efe4"/>',bg='#e6edf2')
