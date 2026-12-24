# b1_6 kuşbakışı plan: at çiftliği. Üç resimde yalnızca samanlığın (HAY) yeri değişir. spot: track | stables | gate
def _at(spot):
    T=lambda t,x,y,sz=27,c='#111':text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+box(6,6,288,288,3.4)
    # ahırlar: bölmeli uzun bina
    s+=box(18,18,172,54,3,seed=5)+L('M18 28 H190 M46 18 V28 M75 18 V28 M104 18 V28 M133 18 V28 M162 18 V28',2)+T('STABLES',104,58)
    # pist: iç içe iki oval, arada bir at yerine kesikli çizgi
    s+=L('M88 98 H212 a57 57 0 0 1 0 114 H88 a57 57 0 0 1 0 -114z',3)+L('M94 126 H206 a29 29 0 0 1 0 58 H94 a29 29 0 0 1 0 -58z',3)
    s+=T('TRACK',150,121,24) if spot=='track' else T('TRACK',150,165)
    # ana kapı: çitte açıklık ve iki kanat
    s+=L('M112 294 H188',8,'none').replace('#111','#fff')+L('M112 294 V262 M188 294 V262',5)+L('M112 268 L140 286 M188 268 L160 286',3)+T('GATE',150,252)
    x,y={'track':(112,134),'stables':(202,22),'gate':(202,240)}[spot]
    s+=box(x,y,76,44,3,'#111',seed=3)+T('HAY',x+38,y+32,29,'#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('track','stables','gate'):w('xb16-n1a-'+_k,_at(_k))
