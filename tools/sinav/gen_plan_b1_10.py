# B1 Sınav 10 · kuşbakışı ofis katı: asansör, mutfak, büyük pencere, masalar; yalnızca yazıcının (PRINTER) yeri değişir. spot: window | lift | kitchen
def _ofis(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M12 12 H288 V288 H12 z',5)
    s+=L('M60 5 h180 v13 h-180z M60 11.5 h180',2.6,'#fff')+T('WINDOW',150,44)
    s+=L('M160 288 V176 H200 M244 176 H288',4)+T('KITCHEN',225,276,sz=25)
    s+=box(14,222,66,64,3,seed=5)+L('M47 256 V286',2)+T('LIFT',47,249,sz=25)
    for x in(30,120,210):s+=box(x,122,56,28,2.4,seed=x)
    x,y={'window':(98,54),'lift':(20,174),'kitchen':(176,200)}[spot]
    s+=box(x,y,104,42,3,'#111',seed=3)+T('PRINTER',x+52,y+30,'#fff',26)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('window','lift','kitchen'):w('xb110-n1a-'+_k,_ofis(_k))
