# B1 Sınav 9 · kuşbakışı süpermarket: kasalar, ekmek, dolaplar, giriş; yalnızca kahvenin (COFFEE) yeri değişir. spot: bread | fridges | tills
def _mar(spot):
    T=lambda t,x,y,c='#111',sz=26:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M36 288 H12 V12 H288 V288 H96',5)+L('M36 288 L58 264 M96 288 L74 264',4)
    s+=box(18,20,104,46,3,seed=5)+T('BREAD',70,52)+box(178,20,104,46,3,seed=6)+T('FRIDGES',230,52,sz=25)
    s+=box(60,134,170,20,2.4,seed=2)
    s+=box(136,232,146,40,3,seed=4)+T('TILLS',209,262)
    x,y={'bread':(18,72),'fridges':(178,72),'tills':(157,184)}[spot]
    s+=box(x,y,104,42,3,'#111',seed=3)+T('COFFEE',x+52,y+30,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('bread','fridges','tills'):w('xb19-n1a-'+_k,_mar(_k))
