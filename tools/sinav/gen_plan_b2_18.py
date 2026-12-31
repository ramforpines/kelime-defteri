# B2 Sınav 18 · kuşbakışı kale avlusu: kule (üstte), kuyu (ortada), ana kapı (altta); yalnızca buluşma yerinin (MEET) yeri değişir. spot: well | gate | tower
def _kale(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M12 12 H288 V288 H196 M104 288 H12 V12',5)
    s+=box(20,20,120,66,3,seed=2)+T('TOWER',80,62)
    s+=L('M122 160 a28 28 0 1 0 56 0 a28 28 0 1 0 -56 0 M135 160 a15 15 0 1 0 30 0 a15 15 0 1 0 -30 0',3)+T('WELL',150,121)
    s+=T('GATE',150,281)
    x,y={'well':(186,134),'gate':(166,208),'tower':(152,28)}[spot]
    s+=box(x,y,96,50,3,'#111',seed=3)+T('MEET',x+48,y+34,'#fff',30)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('well','gate','tower'):w('xb218-n1a-'+_k,_kale(_k))
