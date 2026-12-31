# B2 Sınav 10 · kuşbakışı spor günü alanı: koşu pisti (altta), soyunma kulübesi (solda), otopark (sağ üstte); yalnızca ilk yardım çadırının yeri değişir. spot: track | cars | hut
def _alan(spot):
    T=lambda t,x,y,c='#111',sz=25:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M64 200 H236 A45 45 0 0 1 236 290 H64 A45 45 0 0 1 64 200z',3.4)+L('M68 222 H232 A23 23 0 0 1 232 268 H68 A23 23 0 0 1 68 222z',2.4)
    s+=T('TRACK',140,254)+L('M208 200 V222',7)+L('M208 200 V172 h24 l-7 8 l7 8 h-24',2.4,'#fff')
    s+=box(14,100,108,46,3,seed=5)+T('HUT',68,132)
    s+=L('M172 8 H292 V92 H172 z',2.4,'none','stroke-dasharray="10 8"')+T('CARS',232,35)
    for x in(186,238):s+=box(x,50,40,22,2.4,seed=x)+L(f'M{x+6} 74 h8 M{x+26} 74 h8',5)
    x,y={'track':(108,158),'cars':(188,100),'hut':(24,52)}[spot]
    s+=box(x,y,88,40,3,'#111',seed=3)+L(f'M{x+38} {y+8} h12 v6 h6 v12 h-6 v6 h-12 v-6 h-6 v-12 h6z',1,'#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('track','cars','hut'):w('xb210-n1a-'+_k,_alan(_k))
