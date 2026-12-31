# B2 Sınav 16 · kuşbakışı tiyatro fuayesi: salon kapıları (üstte), merdiven (solda), ana giriş (altta); yalnızca vestiyerin (COATS) yeri değişir. spot: hall | entrance | stairs
def _fuaye(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M100 290 H10 V10 H290 V290 H200',5)
    s+=L('M10 76 H62 M122 76 H290',5)+T('THEATRE HALL',150,52,sz=28)
    s+=T('ENTRANCE',150,284,sz=25)+L('M150 260 V232 M140 242 L150 231 L160 242',3)
    s+=box(182,138,96,100,2.6,seed=3)+''.join(L(f'M188 {y} H272',1.8) for y in(152,166,212,226))+T('STAIRS',230,198)
    x,y,wd,h={'hall':(126,82,96,48),'entrance':(14,232,80,50),'stairs':(82,164,96,48)}[spot]
    s+=box(x,y,wd,h,3,'#111',seed=8)+T('COATS',x+wd/2,y+h/2+9,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('hall','entrance','stairs'):w('xb216-n1a-'+_k,_fuaye(_k))
