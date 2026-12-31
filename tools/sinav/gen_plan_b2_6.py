# B2 Sınav 6 · kuşbakışı istasyon planı: istasyon binası, ana kapı, yol, dükkanlar; yalnızca taksi bekleme yerinin (TAXI) yeri değişir. spot: side | door | road
def _ist(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    # istasyon binası (üst orta), ana kapı alt kenarında
    s+=box(84,18,200,96,3,seed=2)+T('STATION',184,66)+L('M162 114 v-22 h44 v22',3)
    # yol
    s+=L('M0 188 H300 M0 224 H300',2.6)+L('M6 206 H296',1.8,'none','stroke-dasharray="14 12"')
    # dükkanlar (yolun karşısı, sağda)
    s+=box(176,238,110,48,3,seed=5)+T('SHOPS',231,271)
    x,y={'side':(6,44),'door':(146,130),'road':(40,238)}[spot]
    if spot!='side':s+=L('M14 60 h50 M14 84 h50',2)
    s+=box(x,y,72,46,3,'#111',seed=3)+T('TAXI',x+36,y+32,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('side','door','road'):w('xb26-n1a-'+_k,_ist(_k))
