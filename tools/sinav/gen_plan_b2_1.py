# B2 Sınav 1 · kuşbakışı plan: nehir, yaya köprüsü, iki yol köprüsü, ada; yalnızca kayık kiralama yerinin (BOATS) yeri değişir
def _river(spot):
    def b(x,y,wd,h,t,hot=False,sz=27):
        while width(t,sz)>wd-8:sz-=.5
        return box(x,y,wd,h,3,'#111' if hot else '#fff',seed=3)+text(t,x+wd/2,y+h/2+sz*.33,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    # nehir kıyıları ve dalgalar
    s+=L('M0 84 H300 M0 196 H300',3.4)
    for x,y in((186,108),(226,186),(186,186),(228,108)):s+=L(f'M{x} {y} q7 -8 14 0 t14 0',2)
    # yol köprüleri (yol boydan boya)
    for x in(148,262):s+=L(f'M{x} 0 V300 H{x+28} V0 z',0.1,'#fff')+L(f'M{x} 0 V300 M{x+28} 0 V300',3.4)+L(f'M{x+14} 6 V296',2,'none','stroke-dasharray="12 10"')
    # yaya köprüsü (basamaklı, ince)
    s+=L('M12 76 H36 V204 H12 z',3,'#fff')+''.join(L(f'M12 {y} H36',1.8) for y in range(90,200,14))
    # ada
    s+=L('M48 138 q4 -38 48 -38 q46 0 46 38 q0 38 -46 38 q-46 0 -48 -38z',3,'#fff')
    if spot!='island':s+=TREE(82,146,15)+TREE(112,142,12)
    s+=TREE(70,56,18)+TREE(106,46,14)+b(181,22,76,46,'HOTEL')+text('RIVER',219,152,25,b=.6)
    s+=b(*{'foot':(44,206,84,46),'island':(58,116,76,44),'between':(180,206,78,46)}[spot],'BOATS',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('between','foot','island'):w('xb21-n1a-'+_k,_river(_k))
