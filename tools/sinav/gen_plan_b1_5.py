# b1_5 kuşbakışı plan: ada haritası. Üç resimde yalnızca kuş kulübesinin (HUT) yeri değişir. spot: lake | harbour | hill
def _ada(spot):
    T=lambda t,x,y,sz=27,c='#111':text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    # ada kıyısı
    s+=L('M24 96 Q14 30 82 18 Q150 4 214 14 Q288 20 290 92 Q294 160 262 196 Q226 230 158 226 Q86 236 46 204 Q22 180 30 146 Q32 120 24 96z',4,'#fff')
    # tepe: iç içe iki halka
    s+=L('M36 92 q2 -58 60 -58 q58 2 58 54 q-2 54 -60 54 q-56 0 -58 -50z',2.4)
    if spot=='hill':s+=T('HILL',95,130)
    else:s+=L('M58 90 q2 -34 38 -34 q36 2 36 32 q-2 32 -38 32 q-34 0 -36 -30z',2.4)+T('HILL',95,98)
    # göl
    s+=L('M174 66 q4 -34 48 -34 q46 2 46 34 q-2 32 -48 32 q-44 0 -46 -32z',3)+T('LAKE',221,74)
    # iskele ve tekne
    s+=L('M96 226 V270 M112 228 V270 M96 270 H112 M96 241 H112 M96 256 H112',2.6)+L('M36 254 h44 l-9 16 h-27z M58 254 V228 l17 20 h-17',2.6,'#fff')
    s+=T('HARBOUR',198,268)
    x,y={'lake':(196,106),'harbour':(94,172),'hill':(57,58)}[spot]
    s+=box(x,y,76,44,3,'#111',seed=3)+T('HUT',x+38,y+32,29,'#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('lake','harbour','hill'):w('xb15-n1a-'+_k,_ada(_k))
