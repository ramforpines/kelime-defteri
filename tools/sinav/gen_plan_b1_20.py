# B1 Sınav 20 · kuşbakışı bahçe planı: ev, gölet, ağaç, bahçe kapısı; yalnızca bankın (BENCH) yeri değişir. spot: pond | gate | tree
def _bahce(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M122 288 H12 V12 H288 V288 H188',5)+L('M122 276 V292 M188 276 V292 M122 284 H188',3)
    s+=box(70,20,160,56,3,seed=2)+T('HOUSE',150,58)+T('GATE',155,268)
    s+=L('M24 150 q6 -44 52 -40 q50 -4 48 36 q2 40 -46 38 q-52 4 -54 -34z',3)+T('POND',74,154)
    s+=TREE(226,132,26)+L('M226 140 V162',4)+T('TREE',226,190)
    x,y={'pond':(30,188),'gate':(188,240),'tree':(182,200)}[spot]
    s+=box(x,y,92,38,3,'#111',seed=3)+T('BENCH',x+46,y+28,'#fff',25)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('pond','gate','tree'):w('xb120-n1a-'+_k,_bahce(_k))
