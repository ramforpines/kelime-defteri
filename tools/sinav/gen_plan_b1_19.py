# B1 Sınav 19 · kuşbakışı okul bahçesi: kapı, salon, sınıflar; yalnızca bisiklet park yerinin (BIKES) yeri değişir. spot: hall | gate | classrooms
def _okul(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M110 292 H8 V8 H292 V292 H190',4)
    s+=L('M110 270 V292 M190 270 V292',7)+T('GATE',150,284)
    s+=box(80,78,140,66,3,seed=2)+T('HALL',150,120)
    s+=box(192,160,92,100,3,seed=5)+T('CLASS',238,205,sz=25)+T('ROOMS',238,233,sz=25)
    x,y={'hall':(102,22),'gate':(20,226),'classrooms':(94,190)}[spot]
    s+=box(x,y,92,42,3,'#111',seed=3)+T('BIKES',x+46,y+30,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('hall','gate','classrooms'):w('xb119-n1a-'+_k,_okul(_k))
