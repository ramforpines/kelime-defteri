# B2 Sınav 19 · kuşbakışı tatil köyü planı: resepsiyon (altta), havuz (sol üstte), spor salonu (sağ üstte); yalnızca havlu rafının (TOWELS) yeri değişir. spot: pool | desk | gym
def _koy(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=box(14,14,132,90,3,seed=2)+T('POOL',80,48)+L('M28 70 q12 -10 24 0 t24 0 t24 0 t24 0 M28 88 q12 -10 24 0 t24 0 t24 0 t24 0',2.4)
    s+=box(198,14,90,96,3,seed=5)+T('GYM',243,48)+L('M222 80 H264 M222 68 V92 M214 72 V88 M264 68 V92 M272 72 V88',3.4)
    s+=box(70,230,160,56,3,seed=7)+T('RECEPTION',150,267,sz=27)
    x,y={'pool':(20,114),'desk':(90,176),'gym':(170,120)}[spot]
    s+=box(x,y,120,46,3,'#111',seed=3)+T('TOWELS',x+60,y+33,'#fff',29)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('pool','desk','gym'):w('xb219-n1a-'+_k,_koy(_k))
