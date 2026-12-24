# B1 Sınav 3 · kuşbakışı plan: stadyum; üç resimde yalnızca koltukların (SEATS) yeri değişir. spot: goal | corner | middle
def _stad(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M44 6 H256 Q294 6 294 44 V256 Q294 294 256 294 H44 Q6 294 6 256 V44 Q6 6 44 6z',4,'#fff')
    # saha: kaleler üstte ve altta
    s+=box(92,66,116,168,3,seed=2)+L('M92 150 H208 M130 150 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 M122 66 v24 h56 v-24 M122 234 v-24 h56 v24',2.2)
    s+=L('M134 66 v-10 h32 v10 M134 234 v10 h32 v-10',4)
    s+=L('M14 132 H90 M14 168 H90',2.6,'none','stroke-dasharray="8 6"')+T('TUNNEL',50,158,sz=24)
    x,y={'goal':(108,250),'corner':(206,22),'middle':(12,88)}[spot]
    s+=box(x,y,82,40,3,'#111',seed=3)+T('SEATS',x+41,y+29,'#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('goal','corner','middle'):w('xb13-n1a-'+_k,_stad(_k))
