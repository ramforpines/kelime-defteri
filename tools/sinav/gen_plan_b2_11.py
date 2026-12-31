# B2 Sınav 11 · kuşbakışı arka bahçe planı: ev (üstte), kulübe (sağ alt), gölet (sol alt); yalnızca bankın (BENCH) yeri değişir. spot: pond | door | shed
def _bahce(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+box(10,10,280,280,3,seed=2)
    s+=box(34,18,232,66,3,seed=4)+T('HOUSE',150,62,sz=32)+box(132,70,36,14,2.4,seed=5)
    s+=L('M26 236 q-6 -40 42 -42 q52 -6 52 34 q4 44 -46 44 q-46 2 -48 -36z',2.8)+T('POND',72,243)
    s+=box(190,184,90,94,3,seed=9)+T('SHED',235,240)
    x,y,w_,h={'pond':(30,148,94,38),'door':(103,90,94,38),'shed':(146,184,40,94)}[spot]
    s+=box(x,y,w_,h,3,'#111',seed=3)
    if spot=='shed':s+=f'<g transform="rotate(-90 {x+w_/2} {y+h/2})">'+T('BENCH',x+w_/2,y+h/2+9,'#fff',26)+'</g>'
    else:s+=T('BENCH',x+w_/2,y+28,'#fff',28)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('pond','door','shed'):w('xb211-n1a-'+_k,_bahce(_k))
