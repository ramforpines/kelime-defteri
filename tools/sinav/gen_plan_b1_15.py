# B1 Sınav 15 · kuşbakışı okul planı: okul, spor salonu (GYM), yol (ROAD); yalnızca otobüsün (COACH) yeri değişir. spot: gym | front | behind
def _okul(spot):
    T=lambda t,x,y,c='#111',sz=28:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M0 244 H300',4)+L('M8 272 H296',2,'none','stroke-dasharray="16 12"')+T('ROAD',150,298,sz=24)
    s+=box(172,82,102,108,3,seed=2)+T('SCHOOL',223,146)
    s+=box(100,108,62,82,3,seed=5)+T('GYM',131,160)
    s+=TREE(44,56,15)+TREE(46,218,15)+TREE(110,58,13)
    x,y={'gym':(4,130),'front':(179,200),'behind':(179,22)}[spot]
    s+=box(x,y,88,38,3,'#111',seed=3)+T('COACH',x+44,y+28,'#fff',24)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('gym','front','behind'):w('xb115-n1a-'+_k,_okul(_k))
