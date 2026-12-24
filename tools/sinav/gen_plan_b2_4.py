# B2 Sınav 4 · kuşbakışı fuar salonu: sahne, kafe, giriş; yalnızca standın (US) yeri değişir. spot: cafe | door | stage
def _fuar(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M112 286 H12 V12 H288 V286 H188',5)+L('M112 286 L134 262 M188 286 L166 262',4)+T('ENTRANCE',150,250,sz=25)
    # sahne (üst sağ): önü yuvarlak
    s+=L('M128 14 H284 V52 q-78 34 -156 0z',3,'#fff')+T('STAGE',206,46)
    # kafe (sol orta)
    s+=box(56,104,92,58,3,seed=4)+T('CAFÉ',102,143)
    x,y={'cafe':(20,54),'door':(207,234),'stage':(170,82)}[spot]
    s+=box(x,y,74 if spot!='cafe' else 70,42,3,'#111',seed=3)+T('STAND',x+(37 if spot!='cafe' else 35),y+30,'#fff',25 if spot!='cafe' else 24)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('cafe','door','stage'):w('xb24-n1a-'+_k,_fuar(_k))
