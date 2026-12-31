# B1 Sınav 16 · kuşbakışı park planı: giriş kapısı, göl, kafe; yalnızca piknik yerinin (PICNIC) yeri değişir. spot: gate | lake | cafe
def _park(spot):
    T=lambda t,x,y,sz=26:text(t,x,y,sz,fill='#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M10 290 V10 H290 V290 H186 M114 290 H10',5)
    s+=L('M114 270 V294 M186 270 V294',6)+T('GATE',150,262)
    s+=L('M30 84 C24 40 66 30 92 40 C128 32 142 74 122 98 C132 132 88 146 66 132 C32 138 20 112 30 84 z',3)+T('LAKE',78,96)
    s+=box(172,96,104,62,3,seed=5)+T('CAFE',224,128)+box(210,140,28,18,2.6,seed=8)
    s+=TREE(262,240)+TREE(44,240)+TREE(150,30)
    x,y={'gate':(94,197),'lake':(20,149),'cafe':(166,32)}[spot]
    s+=box(x,y,112,42,3,'#111',seed=3)+text('PICNIC',x+56,y+30,26,fill='#fff',b=.7)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('gate','lake','cafe'):w('xb116-n1a-'+_k,_park(_k))
