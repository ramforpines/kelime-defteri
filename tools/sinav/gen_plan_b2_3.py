# b2_3 kuşbakışı plan: kazı alanı. Üç resimde yalnızca açmanın (TRENCH) yeri değişir. spot: tent | river | tower
def _dig(spot):
    def b(x,y,wd,h,t,hot=False,sz=28):
        while width(t,sz)>wd-10:sz-=.5
        return box(x,y,wd,h,3,'#111' if hot else '#fff',seed=3)+text(t,x+wd/2,y+h/2+sz*.33,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    # kule: kalın taş halka
    s+=L('M18 58 a46 46 0 1 0 92 0 a46 46 0 1 0 -92 0',7,'#fff')+text('TOWER',64,67,25,b=.7)
    # buluntu çadırı
    s+=L('M168 196 L229 130 L290 196 Z',3.5,'#fff')+L('M214 196 L229 164 L244 196',2.4)+text('TENT',229,224,28,b=.7)
    # nehir
    for y in(250,294):s+=L(f'M4 {y} q18 -12 37 0 '+' '.join('t37 0' for _ in range(7)),3)
    s+=text('RIVER',225,281,28,b=.7)
    s+=L('M268 42 v30 M212 34 v24',4)+TREE(268,42,15)+TREE(212,34,11)
    s+=b(*{'tent':(82,150,76,44),'river':(16,204,90,40),'tower':(116,36,78,44)}[spot],'DIG',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('tent','river','tower'):w('xb23-n1a-'+_k,_dig(_k))
