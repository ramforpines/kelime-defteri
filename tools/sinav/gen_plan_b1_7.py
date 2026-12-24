# B1 Sınav 7 kuşbakışı plan: gemi güvertesi. Üç resimde yalnızca dans yerinin (DANCE) yeri değişir. spot: pool | front | cafe
def _gemi(spot):
    def b(x,y,wd,h,t,hot=False,sz=28):
        while width(t,sz)>wd-8:sz-=.5
        return box(x,y,wd,h,3,'#111' if hot else '#fff',seed=3)+text(t,x+wd/2,y+h/2+sz*.33,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M150 6 Q262 62 262 142 V262 Q262 294 230 294 H70 Q38 294 38 262 V142 Q38 62 150 6z',5,'#fff')
    for x in(4,272):
        for y in(120,170,220):s+=L(f'M{x} {y} q6 -9 12 0 t12 0',2.6)
    s+=L('M52 116 h84 v56 h-84z',3,'#fff')+text('POOL',94,144,27,b=.7)+L('M60 160 q8 -8 17 0 t17 0 t17 0 t17 0',2.2)
    s+=b(80,186,140,46,'CAFÉ')
    s+=b(*{'pool':(150,120,100,48),'front':(100,54,100,46),'cafe':(100,240,100,44)}[spot],'DANCE',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('pool','front','cafe'):w('xb17-n1a-'+_k,_gemi(_k))
