# A2 Sınav 5 kuşbakışı sınıf planı: aynı sınıf, yalnızca hamsterın (PET) yeri değişir. spot: board | window | door
def _sinif(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+box(8,8,284,284,4)
    # tahta üst duvarda, pencere alt duvarda, kapı sol altta
    s+=box(84,10,132,34,3,seed=5)+T('BOARD',150,36)
    s+=box(178,278,108,12,2.6,seed=2)+L('M180 284 H284',1.4)+T('WINDOW',232,270)
    s+=L('M11 214 V276',8).replace('#111','#fff')+L('M10 214 H70 M70 214 Q68 274 12 276',2.6)+T('DOOR',46,206)
    # dört öğrenci sırası
    for x,y in((90,108),(158,108),(90,158),(158,158)):s+=box(x,y,50,32,2.4,seed=x+y)
    x,y={'board':(112,54),'window':(196,202),'door':(76,236)}[spot]
    s+=box(x,y,76,44,3,'#111',seed=3)+T('PET',x+38,y+33,'#fff',30)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('board','window','door'):w('xa25-n1a-'+_k,_sinif(_k))
