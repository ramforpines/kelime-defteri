# B2 Sınav 20 · kuşbakışı mahalle planı: okul, dükkanlar, park ve yol; yalnızca kütüphane aracının (VAN) yeri değişir. spot: park | school | shops
def _van(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M8 166 H292 M8 198 H292',3)+L('M24 182 H44 M76 182 H96 M224 182 H244 M262 182 H280',2)
    s+=box(14,20,124,76,3,seed=2)+T('SCHOOL',76,66)
    s+=box(164,82,122,62,3,seed=5)+T('SHOPS',225,121)
    s+=L('M12 206 H100 M192 206 H288 V290 H12 V206',3)
    s+=T('PARK',230,266)+TREE(40,250,13)+TREE(78,276,11)+TREE(178,270,11)
    x,y={'school':(36,116),'shops':(184,26),'park':(108,214)}[spot]
    s+=box(x,y,76,40,3,'#111',seed=3)+T('VAN',x+38,y+29,'#fff',28)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('park','school','shops'):w('xb220-n1a-'+_k,_van(_k))
