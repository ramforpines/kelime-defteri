# B1 Sınav 17 · kuşbakışı cadde planı: istasyon, banka, okul; yalnızca arabanın (CAR) yeri değişir. spot: school | station | bank
def _street(spot):
    T=lambda t,x,y,sz=26:text(t,x,y,sz,fill='#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M0 164 H300 M0 196 H300',3)+L('M6 180 H296',1.8,'none','stroke-dasharray="14 12"')
    s+=box(14,70,132,68,3,seed=3)+T('STATION',80,110)+box(66,126,28,12,2.4,seed=4)
    s+=box(164,70,76,68,3,seed=5)+T('BANK',202,110)+box(188,126,28,12,2.4,seed=6)
    s+=box(30,210,132,72,3,seed=7)+T('SCHOOL',96,256)+box(82,210,28,12,2.4,seed=8)
    x,y,wd={'station':(34,12,92),'bank':(248,82,42),'school':(178,224,92)}[spot]
    if spot=='bank':
        s+=box(x,y-12,42,68,3,'#111',seed=3)+f'<g transform="rotate(-90 {x+21} {y+22})">'+text('CAR',x+21,y+31,26,fill='#fff',b=.7)+'</g>'
    else:
        s+=box(x,y,wd,42,3,'#111',seed=3)+text('CAR',x+wd/2,y+30,26,fill='#fff',b=.7)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('school','station','bank'):w('xb117-n1a-'+_k,_street(_k))
