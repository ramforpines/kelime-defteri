# A2 Sınav 4 kuşbakışı kasaba meydanı: aynı meydan, yalnızca mısırcının (CORN) yeri değişir. spot: fountain | post | tree
def _meydan(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    # meydanın kenarı ve postane
    s+=box(8,8,284,284,4)
    s+=box(70,14,160,58,3,seed=4)+T('POST OFFICE',150,46)+L('M136 72 V56 H164 V72',2.4,'#fff')
    # çeşme: iç içe iki daire, ortada su
    s+=L('M30 200 a42 42 0 1 0 84 0 a42 42 0 1 0 -84 0',3.4)+L('M44 200 a28 28 0 1 0 56 0 a28 28 0 1 0 -56 0',1.8)
    s+=L('M72 210 V188 M72 190 q-12 -10 -16 6 M72 190 q12 -10 16 6',2.6)+T('FOUNTAIN',72,272,sz=24)
    # büyük ağaç
    s+=L('M206 196 q-22 -4 -14 -24 q-4 -22 20 -22 q12 -16 28 -2 q24 -2 20 20 q14 18 -8 26 q-10 14 -24 4 q-14 8 -22 -2z',3)+T('TREE',228,184)
    x,y={'fountain':(30,110),'post':(108,80),'tree':(188,206)}[spot]
    s+=box(x,y,84,42,3,'#111',seed=3)+T('CORN',x+42,y+31,'#fff',28)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('fountain','post','tree'):w('xa24-n1a-'+_k,_meydan(_k))
