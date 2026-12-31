# B2 Sınav 17 · kuşbakışı ortak bahçe: kulübe (sol üstte), gölet (sağda), kapı (altta); yalnızca arı kovanlarının (BEES) yeri değişir. spot: shed | pond | gate
def _bahce(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M110 290 H10 V10 H290 V290 H190',5)
    s+=T('GATE',150,284,sz=26)+L('M150 260 V232 M140 242 L150 231 L160 242',3)
    s+=box(20,20,112,74,3,seed=2)+T('SHED',76,66)
    s+=L('M160 140 q10 -40 60 -34 q58 2 56 46 q-4 40 -62 36 q-60 -2 -54 -48z',3)+T('POND',218,154)
    s+=TREE(40,190,16)+TREE(246,44,18)
    x,y,wd,h={'shed':(30,104,92,48),'pond':(172,196,92,48),'gate':(16,232,90,48)}[spot]
    s+=box(x,y,wd,h,3,'#111',seed=8)+T('BEES',x+wd/2,y+h/2+9,'#fff',29)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('shed','pond','gate'):w('xb217-n1a-'+_k,_bahce(_k))
