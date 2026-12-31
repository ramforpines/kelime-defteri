# B2 Sınav 14 · kuşbakışı çiftlik planı: altta yol ve çiftlik kapısı, sağda büyük ambar, solda gölet, ortada yukarıda ev; yalnızca yumurta tezgahının (EGGS) yeri değişir. spot: barn | gate | pond
def _ciftlik(spot):
    T=lambda t,x,y,c='#111',sz=25:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M0 252 H122 M178 252 H300 M0 292 H300',3)+L('M122 232 V252 M178 232 V252',7)+T('ROAD',62,282)+T('GATE',226,240,sz=23)
    s+=box(94,14,112,58,3,seed=4)+L('M94 14 L150 2 L206 14',2.6)+T('HOUSE',150,52)
    s+=box(196,90,96,70,3,seed=6)+L('M196 90 L244 72 L292 90',2.6)+T('BARN',244,134)
    s+=L('M14 120 q22 -34 62 -20 q36 8 26 40 q-6 34 -48 30 q-48 -4 -40 -50z',2.8)+T('POND',58,144)
    x,y={'barn':(192,168),'gate':(114,182),'pond':(36,180)}[spot]
    s+=box(x,y,72,40,3,'#111',seed=3)+T('EGGS',x+36,y+29,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('barn','gate','pond'):w('xb214-n1a-'+_k,_ciftlik(_k))
