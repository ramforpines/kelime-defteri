# B2 Sınav 7 · kuşbakışı vapur iskelesi planı: deniz, iskele, kafe, otopark; yalnızca bilet yerinin (TICKETS) yeri değişir. spot: parking | pier | cafe
def _iskele(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    # deniz (üst) ve iskele
    s+=''.join(L(f'M{x} {y} q8 -8 16 0 t16 0',2) for x,y in((14,34),(60,66),(214,30),(246,64),(24,96),(232,98)))
    s+=L('M0 122 H122 V10 H178 V122 H300',4)
    # kafe (sol), otopark (sağ alt)
    s+=box(8,150,110,56,3,seed=2)+T('CAFE',63,188)
    s+=L('M164 196 H292 V292 H164 z',3,'none','stroke-dasharray="10 9"')+T('CAR PARK',228,222,sz=25)
    x,y,wd={'parking':(172,236,112),'pier':(94,126,112),'cafe':(8,218,112)}[spot]
    s+=box(x,y,wd,42,3,'#111',seed=3)+T('TICKETS',x+wd/2,y+30,'#fff',26)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('parking','pier','cafe'):w('xb27-n1a-'+_k,_iskele(_k))
