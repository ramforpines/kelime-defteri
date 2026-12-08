#!/usr/bin/env python3
"""B1 Sınav 2 Listening Part 1 resimli şıklar. Çıktı: ../../img/pet/x2-l1*.svg. Kullanım: python3 gen_pet_l1_b.py"""
import os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen_svg import person, table, win
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','..','img','pet');os.makedirs(OUT,exist_ok=True)
def svg(name,inner,bg='#eaf1f5'):
    open(os.path.join(OUT,name+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="{bg}"/>{inner}</svg>\n')
FLOOR='<rect x="0" y="190" width="400" height="70" fill="#d8c3a5"/>'
PHONE='<g transform="translate({x},{y}) rotate({r})"><rect width="26" height="46" rx="5" fill="#2b2f3a"/><rect x="3" y="5" width="20" height="33" rx="2" fill="#6ec1e4"/></g>'
# ---- b: Where was the phone? ----
svg('x2-l1b-kitchen','<rect x="0" y="0" width="400" height="190" fill="#f3ebdd"/>'+FLOOR
 +'<rect x="40" y="130" width="320" height="60" fill="#b58b56"/><rect x="30" y="118" width="340" height="16" rx="3" fill="#8d6e4c"/>'
 '<rect x="70" y="40" width="100" height="50" rx="4" fill="#9fb8c8"/><rect x="230" y="40" width="100" height="50" rx="4" fill="#9fb8c8"/>'
 '<rect x="80" y="76" width="50" height="42" rx="4" fill="#9aa3ad"/><path d="M95 66 q-5 -10 0 -16 M115 66 q-5 -10 0 -16" stroke="#bbb" stroke-width="3" fill="none"/>'
 '<ellipse cx="270" cy="114" rx="26" ry="5" fill="#fff"/><path d="M246 98 h48 l-6 16 h-36z" fill="#e8743b"/>'
 +PHONE.format(x=190,y=100,r=75),'#f3ebdd')
svg('x2-l1b-chair',FLOOR
 +'<rect x="150" y="150" width="110" height="16" rx="4" fill="#8d6e4c"/><rect x="156" y="166" width="10" height="64" fill="#6f5338"/><rect x="244" y="166" width="10" height="64" fill="#6f5338"/>'
 '<rect x="150" y="70" width="10" height="82" fill="#6f5338"/><rect x="150" y="70" width="60" height="10" rx="3" fill="#6f5338"/><rect x="150" y="96" width="50" height="8" fill="#6f5338"/>'
 +PHONE.format(x=196,y=106,r=80)+'<rect x="40" y="0" width="60" height="190" fill="#c9a77c" opacity=".35"/>')
svg('x2-l1b-coat',FLOOR
 +'<path d="M128 70 h144 l22 32 v96 h-188 v-96z" fill="#8a4b3a" transform="translate(0,-8)"/>'
 '<path d="M180 62 l20 30 l20 -30z" fill="#f3ebdd"/><path d="M200 92 v110" stroke="#5e2f22" stroke-width="4"/>'
 '<circle cx="190" cy="110" r="4" fill="#f2c94c"/><circle cx="190" cy="140" r="4" fill="#f2c94c"/><circle cx="190" cy="170" r="4" fill="#f2c94c"/>'
 '<path d="M226 126 h46 v44 h-46z" fill="#733b2d"/>'
 '<g transform="translate(235,104)"><rect width="26" height="46" rx="5" fill="#2b2f3a"/><rect x="3" y="5" width="20" height="33" rx="2" fill="#6ec1e4"/></g>'
 '<path d="M222 138 h54 v36 h-54z" fill="#8a4b3a"/><path d="M222 138 h54" stroke="#5e2f22" stroke-width="3"/>')
# ---- d: What is the problem in the flat? ----
svg('x2-l1d-heating','<rect x="0" y="0" width="400" height="190" fill="#f3ebdd"/>'+FLOOR
 +''.join(f'<rect x="{110+i*40}" y="80" width="28" height="104" rx="12" fill="#e9e9ee" stroke="#9aa3ad" stroke-width="3"/>' for i in range(5))
 +'<rect x="100" y="76" width="212" height="8" rx="3" fill="#9aa3ad"/><rect x="100" y="180" width="212" height="8" rx="3" fill="#9aa3ad"/>'
 '<rect x="312" y="86" width="12" height="14" fill="#9aa3ad"/><circle cx="330" cy="93" r="9" fill="#c0392b"/>'
 +''.join(f'<path d="M{x} 60 q-8 -12 0 -24 q8 -12 0 -24" stroke="#e8743b" stroke-width="4" fill="none" stroke-linecap="round"/>' for x in (150,205,260)),'#f3ebdd')
svg('x2-l1d-leak','<rect x="0" y="0" width="400" height="190" fill="#f3ebdd"/>'+FLOOR
 +'<rect x="0" y="0" width="400" height="50" fill="#e4dccd"/><path d="M170 50 q30 34 60 0z" fill="#b9a98a"/><path d="M180 50 q20 20 40 0z" fill="#9c8a66"/>'
 +''.join(f'<path d="M{x} {y} q-7 12 0 18 q7 -6 0 -18z" fill="#4fa6dc"/>' for x,y in [(200,78),(192,116),(208,150)])
 +'<ellipse cx="200" cy="205" rx="42" ry="9" fill="#4fa6dc" opacity=".8"/><path d="M168 168 h64 l-8 26 h-48z" fill="#8d96a3"/>','#f3ebdd')
svg('x2-l1d-landlord',FLOOR
 +person(150,40,skin='b',hair='short',hc='#9a9a9a',top='#3e7d6b',legs='#3b4a63',arms='down')
 +'<g transform="translate(236,128)"><circle cx="0" cy="0" r="12" fill="none" stroke="#c9a227" stroke-width="5"/><rect x="10" y="-3" width="40" height="6" fill="#c9a227"/><rect x="36" y="3" width="5" height="10" fill="#c9a227"/><rect x="45" y="3" width="5" height="8" fill="#c9a227"/></g>')
# ---- e: weather ----
svg('x2-l1e-rainy','<rect width="400" height="260" fill="#8c9aa8"/>'
 '<g fill="#cfd6dc"><circle cx="150" cy="80" r="40"/><circle cx="195" cy="62" r="46"/><circle cx="245" cy="82" r="38"/><rect x="120" y="82" width="150" height="38" rx="4"/></g>'
 +''.join(f'<path d="M{x} {y} l-8 22" stroke="#3d7fc4" stroke-width="5" stroke-linecap="round"/>' for x,y in [(140,140),(180,150),(220,140),(260,152),(160,190),(200,200),(240,190),(120,196),(280,196)]),'#8c9aa8')
svg('x2-l1e-windy','<rect width="400" height="260" fill="#cfe6f2"/>'
 +''.join(f'<path d="{d}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>' for d in ['M40 90 h170 q34 0 34 -26 q0 -20 -22 -20','M70 140 h210 q40 0 40 30 q0 22 -26 22','M40 190 h120 q28 0 28 -20'])
 +'<path d="M320 60 q20 -6 30 8 q-14 10 -30 -8z" fill="#6aa84f"/><path d="M90 220 q18 -10 30 4 q-14 10 -30 -4z" fill="#8cc152"/>','#cfe6f2')
svg('x2-l1e-sunny','<rect width="400" height="260" fill="#bfe3f5"/>'
 +''.join(f'<path d="M200 110 L{200+90*__import__("math").cos(a*0.5236):.0f} {110+90*__import__("math").sin(a*0.5236):.0f}" stroke="#f5b800" stroke-width="8" stroke-linecap="round"/>' for a in range(12))
 +'<circle cx="200" cy="110" r="52" fill="#ffd34d"/><rect x="0" y="210" width="400" height="50" fill="#8fc46a"/>','#bfe3f5')
# ---- f: food ----
PL='<ellipse cx="200" cy="170" rx="130" ry="40" fill="#fff"/><ellipse cx="200" cy="166" rx="104" ry="30" fill="#f3f3f3" stroke="#e0e0e0" stroke-width="3"/>'
svg('x2-l1f-fish',PL+'<path d="M120 150 q50 -50 110 -6 l34 -22 v56 l-34 -22 q-60 44 -110 -6z" fill="#7f9db5"/><path d="M150 148 q30 -22 62 -6" stroke="#5b7b95" stroke-width="3" fill="none"/><circle cx="144" cy="144" r="4" fill="#222"/><path d="M180 132 v26 M196 132 v26 M212 134 v22" stroke="#6a8aa3" stroke-width="3"/>','#f3ebdd')
svg('x2-l1f-pasta',PL+''.join(f'<path d="M{150+i*6} 150 q20 -14 40 0 t40 0 t40 0" stroke="#f2c94c" stroke-width="7" fill="none" stroke-linecap="round" transform="translate(0,{i*7-6})"/>' for i in range(4))
 +'<circle cx="190" cy="142" r="8" fill="#d8452f"/><circle cx="218" cy="150" r="8" fill="#d8452f"/><path d="M180 120 q4 -10 10 -2 q-2 8 -10 2z" fill="#3f8f4a"/>','#f3ebdd')
svg('x2-l1f-curry',PL+'<ellipse cx="200" cy="164" rx="86" ry="22" fill="#d9902f"/><g fill="#f0d9a8"><rect x="150" y="148" width="26" height="18" rx="6"/><rect x="196" y="156" width="26" height="18" rx="6"/><rect x="230" y="146" width="24" height="18" rx="6"/></g><circle cx="186" cy="160" r="5" fill="#3f8f4a"/><circle cx="236" cy="170" r="5" fill="#3f8f4a"/><path d="M170 132 q-5 -10 0 -18 M200 130 q-5 -10 0 -18 M230 132 q-5 -10 0 -18" stroke="#c8c8c8" stroke-width="4" fill="none"/>','#f3ebdd')
# ---- g: price tags ----
def tag(n):
    svg(f'x2-l1g-{n}','<g transform="rotate(-10 200 130)"><path d="M90 70 h160 l60 60 l-60 60 h-160z" fill="#fff6d6" stroke="#c9a227" stroke-width="6" stroke-linejoin="round"/><circle cx="116" cy="130" r="9" fill="#eaf1f5" stroke="#c9a227" stroke-width="4"/>'
     f'<text x="196" y="152" font-family="Arial,sans-serif" font-weight="700" font-size="58" text-anchor="middle" fill="#222">£{n}</text></g>','#eaf1f5')
for n in (20,30,45): tag(n)
print('x2-l1 tamam')
