# B1 Sınav 1 kuşbakışı liman planı: aynı liman, yalnızca teknenin (BOAT) yeri değişir. spot: pier | light | market
def _liman(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    # kıyı çizgisi: altta kara, üstte deniz
    s+=L('M2 196 H112 M150 196 H298',4)
    # iskele
    s+=L('M112 196 V84 H150 V196',4,'#fff')+''.join(L(f'M114 {y} H148',1.8) for y in range(98,196,14))
    s+=text('PIER',62,132,26,b=.7)
    # balık pazarı
    s+=box(10,222,112,66,3,seed=5)+T('FISH',66,250)+T('MARKET',66,277)
    # deniz feneri
    s+=L('M206 252 a34 34 0 1 0 68 0 a34 34 0 1 0 -68 0',4,'#fff')+L('M226 252 a14 14 0 1 0 28 0 a14 14 0 1 0 -28 0',3,'#111')+T('LIGHT-',168,248,sz=24)+T('HOUSE',168,272,sz=24)
    # dalgalar
    for x,y in((4,40),(206,34),(200,100),(20,96)):s+=L(f'M{x} {y} q9 -9 18 0 t18 0 t18 0 t18 0',2)
    x,y={'pier':(131,46),'light':(240,166),'market':(56,178)}[spot]
    g=lambda x,y:L(f'M{x-50} {y-18} H{x+28} Q{x+48} {y-14} {x+56} {y} Q{x+48} {y+14} {x+28} {y+18} H{x-50}z',3,'#111')+T('BOAT',x-8,y+9,'#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}{g(x,y)}</svg>\n'
for _k in('pier','light','market'):w('xb11-n1a-'+_k,_liman(_k))
