# B2 Sınav 13 · kuşbakışı plaj planı: kafe (sağ üstte), merdiven (ortada), kayalıklar (solda), deniz (altta); yalnızca cankurtaran kulübesinin yeri değişir. spot: cafe | steps | rocks
def _plaj(spot):
    T=lambda t,x,y,c='#111',sz=25:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M0 96 H118 M168 96 H300',3)+box(182,18,104,56,3,seed=5)+T('CAFÉ',234,55)
    s+=L('M118 40 V140 M168 40 V140 M118 56 H168 M118 74 H168 M118 92 H168 M118 110 H168 M118 126 H168',2.4)+T('STEPS',68,56)
    s+=L('M0 236 '+' '.join('q12 -10 25 0 t25 0' for _ in range(6)),2.6)+T('SEA',150,280)
    s+=L('M8 228 l10 -30 l14 8 l8 -20 l18 26 l10 16z M26 228 l20 -14 l26 14z',2.6,'#fff')+T('ROCKS',42,170)
    x,y={'cafe':(204,126),'steps':(108,148),'rocks':(80,194)}[spot]
    s+=box(x,y,70,42,3,'#111',seed=3)+L(f'M{x-6} {y} L{x+35} {y-20} L{x+76} {y}z',2.6,'#111')+T('GUARD',x+35,y+29,'#fff',23)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('cafe','steps','rocks'):w('xb213-n1a-'+_k,_plaj(_k))
