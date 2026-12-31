# B1 Sınav 14 · kuşbakışı park planı: göl, oyun alanı, kapı; yalnızca piknik yerinin (PICNIC) yeri değişir. spot: gate | lake | play
def _park(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M12 12 H288 V288 H190 M110 288 H12 V12',5)
    s+=L('M28 70 q0 -42 48 -40 q54 -4 58 34 q6 48 -48 50 q-60 4 -58 -44z',2.6)+T('LAKE',80,80)
    s+=box(168,28,108,96,2.6,seed=4)+L('M186 74 l16 -30 l16 30 M202 44 v30 M236 74 v-30 h22 v30 M236 56 h22',2.4)+T('PLAY',222,112)
    s+=T('GATE',150,280)+L('M110 266 V290 M190 266 V290',4)
    s+=TREE(52,238,16)+TREE(252,238,16)+TREE(256,204,12)
    x,y={'gate':(92,208),'lake':(24,136),'play':(164,138)}[spot]
    s+=box(x,y,116,40,3,'#111',seed=3)+T('PICNIC',x+58,y+29,'#fff',28)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('gate','lake','play'):w('xb114-n1a-'+_k,_park(_k))
