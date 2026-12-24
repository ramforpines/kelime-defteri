# A2 Sınav 3 kuşbakışı oda planı: aynı oda, yalnızca saatin yeri değişir (gen_tabela.py içinden çalışır)
def _oda(spot):
    T=lambda t,x,y,c='#111':text(t,x,y,26,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+box(8,8,284,284,4)
    s+=box(62,2,108,14,2.4,seed=2)+T('WINDOW',116,42)
    s+=L('M28 292 H92',7,'none').replace('#111','#fff')+L('M28 292 V232 M28 232 Q88 234 92 292',2.6)+T('DOOR',60,224)
    s+=box(222,122,64,108,3,seed=5)+L('M279 124 V228 M224 140 H279 M224 212 H279',2)+T('SOFA',250,185)
    s+=L('M70 140 a30 30 0 1 0 60 0 a30 30 0 1 0 -60 0',2.6)
    x,y={'window':(68,54),'door':(108,234),'sofa':(192,66)}[spot]
    s+=box(x,y,94,50,3,'#111',seed=3)+T('CLOCK',x+47,y+34,'#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('window','door','sofa'):w('xa23-n1a-'+_k,_oda(_k))
