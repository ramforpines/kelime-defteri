# B1 Sınav 18 · kuşbakışı mahalle meydanı: kütüphane, okul, ortada ağaç; yalnızca pasta tezgahının (CAKES) yeri değişir. spot: school | library | tree
def _meydan(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M8 8 H292 V292 H8 z',4)
    s+=box(16,16,128,62,3,seed=2)+T('LIBRARY',80,56)+L('M58 78 v10 h44 v-10',2.4)
    s+=box(200,110,84,172,3,seed=4)+T('SCHOOL',242,190,sz=25)+L('M228 214 h28 v36 h-28z M242 214 v36',2.4)
    import math
    d='M%d 212'%(78+52)
    for i in range(1,13):
        a=i*math.pi/6;d+=' A15 15 0 0 1 %.1f %.1f'%(78+52*math.cos(a),212+52*math.sin(a))
    s+=L(d+'z',3,'#fff')+T('TREE',78,198)
    x,y={'school':(100,116),'library':(36,95),'tree':(30,218)}[spot]
    s+=box(x,y,96,42,3,'#111',seed=3)+T('CAKES',x+48,y+30,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('school','library','tree'):w('xb118-n1a-'+_k,_meydan(_k))
