# B1 Sınav 2 kuşbakışı havaalanı salonu: aynı salon, yalnızca danışmanın (INFO) yeri değişir. spot: lifts | doors | cafe
def _salon(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    # salon duvarı, altta açık kapı
    s+=L('M106 284 H12 V12 H288 V284 H194',5)+L('M106 284 L128 258 M194 284 L172 258',4)+T('DOORS',150,248)
    # asansörler (sağ üst)
    s+=box(166,14,120,60,3,seed=5)+L('M206 16 V38 M246 16 V38',2)+T('LIFTS',226,64)
    # kafe (sol üst): iki yuvarlak masa
    s+=box(14,40,112,78,3,seed=4)+T('CAFÉ',70,72)+L('M34 96 a10 10 0 1 0 20 0 a10 10 0 1 0 -20 0 M84 96 a10 10 0 1 0 20 0 a10 10 0 1 0 -20 0',2.4)
    x,y={'lifts':(184,86),'doors':(202,222),'cafe':(28,126)}[spot]
    s+=box(x,y,80,44,3,'#111',seed=3)+T('INFO',x+40,y+32,'#fff',28)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('lifts','doors','cafe'):w('xb12-n1a-'+_k,_salon(_k))
