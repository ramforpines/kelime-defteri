# A2 Sınav 1 kuşbakışı çiftlik planı: aynı çiftlik, yalnızca kümesin (HENS) yeri değişir. spot: barn | pond | gate
def _farm(spot):
    T=lambda t,x,y,c='#111',sz=28:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    # çit, altta kapı
    s+=L('M12 12 H288 V268 H136 M44 268 H12 V12',5)
    s+=L('M44 250 V286 M136 250 V286',7)+L('M44 262 L136 278 M44 278 L136 262',2.6)+T('GATE',90,242)
    # ahır: çatı çizgili
    s+=box(28,28,104,84,3,seed=4)+L('M28 28 L50 48 H110 L132 28 M50 48 V92 M110 48 V92 M28 112 L50 92 H110 L132 112',1.8)+T('BARN',80,80,sz=25)
    # gölet
    s+=L('M176 78 q8 -38 52 -34 q50 0 48 38 q0 38 -52 36 q-52 0 -48 -40z',3)+T('POND',226,90)
    s+=L('M194 104 q8 -6 16 0 t16 0 M232 62 q7 -6 14 0 t14 0',1.8)
    s+=TREE(154,176,14)+TREE(262,236,14)
    x,y={'barn':(40,118),'pond':(188,122),'gate':(146,214)}[spot]
    s+=box(x,y,80,42,3,'#111',seed=3)+T('HENS',x+40,y+31,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('barn','pond','gate'):w('xa21-n1a-'+_k,_farm(_k))
