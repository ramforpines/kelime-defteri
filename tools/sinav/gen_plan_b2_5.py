# B2 Sınav 5 · kuşbakışı kütüphane katı: asansör, danışma masası, pencere, raflar; yalnızca gazetelerin (NEWS) yeri değişir. spot: desk | lift | window
def _kut(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M116 286 H12 V12 H288 V286 H184',5)+L('M116 286 L138 262 M184 286 L162 262',4)
    # asansör (sol üst)
    s+=box(14,14,66,58,3,seed=5)+L('M47 48 V70',2)+T('LIFT',47,42,sz=24)
    # pencere (üst duvar): çift çizgi
    s+=L('M172 5 h106 v13 h-106z M172 11.5 h106',2.6,'#fff')+T('WINDOW',225,46,sz=25)
    # raflar (alt sol ve alt sağ)
    for y in(208,240):s+=box(26,y,70,16,2.4,seed=y)+box(204,y,70,16,2.4,seed=y+1)
    # masa (orta)
    s+=box(94,150,104,42,3,seed=4)+T('DESK',146,181)
    x,y={'desk':(109,102),'lift':(84,24),'window':(188,56)}[spot]
    s+=box(x,y,74,42,3,'#111',seed=3)+T('NEWS',x+37,y+30,'#fff',26)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('desk','lift','window'):w('xb25-n1a-'+_k,_kut(_k))
