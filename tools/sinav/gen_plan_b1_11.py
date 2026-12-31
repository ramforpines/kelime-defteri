# B1 Sınav 11 · kuşbakışı alışveriş merkezi katı: asansörler, kafe, merdiven, koridor; yalnızca ayakkabıcının (SHOES) yeri değişir. spot: cafe | lift | stairs
def _avm(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M8 8 H292 V292 H8 z',5)+L('M14 150 H286',1.8,'none','stroke-dasharray="14 12"')
    s+=box(14,18,84,96,3,seed=2)+T('LIFTS',56,62)+L('M38 78 h14 v26 h-14z M60 78 h14 v26 h-14z',2.2)
    s+=box(190,18,96,96,3,seed=4)+T('CAFÉ',238,62)+L('M224 80 h24 v14 q-12 12 -24 0z M248 83 q10 0 0 10',2.4)
    s+=box(14,186,84,96,3,seed=6)+T('STAIRS',56,218,sz=24)+L('M24 272 h16 v-10 h16 v-10 h16 v-10 h16',2.6)
    x,y={'lift':(101,18),'stairs':(101,186),'cafe':(194,186)}[spot]
    s+=box(x,y,88,96,3,'#111',seed=3)+T('SHOES',x+44,y+56,'#fff',25)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('cafe','lift','stairs'):w('xb111-n1a-'+_k,_avm(_k))
