# B1 Sınav 12 · kuşbakışı mahalle parkı: kapı, büfe, çeşme; yalnızca bankın (BENCH) yeri değişir. spot: gate | kiosk | fountain
def _prk(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M110 290 H10 V10 H290 V290 H190',4)
    s+=L('M110 268 V290 M190 268 V290',7)+T('GATE',150,262)
    s+=box(20,22,100,58,3,seed=4)+T('KIOSK',70,62)
    s+=L('M180 100 a46 38 0 1 0 92 0 a46 38 0 1 0 -92 0',3,'#fff')+L('M226 92 v-28 M226 66 q-16 -10 -22 10 M226 66 q16 -10 22 10',2.4)+T('FOUNTAIN',226,160,sz=25)
    s+=TREE(46,156,16)+TREE(152,44,16)+TREE(252,252,16)
    x,y={'gate':(16,224),'kiosk':(24,88),'fountain':(176,170)}[spot]
    s+=box(x,y,94,42,3,'#111',seed=3)+T('BENCH',x+47,y+30,'#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('gate','kiosk','fountain'):w('xb112-n1a-'+_k,_prk(_k))
