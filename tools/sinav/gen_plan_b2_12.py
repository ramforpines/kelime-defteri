# B2 Sınav 12 · kuşbakışı müze zemin katı: giriş (altta), merdiven (solda), tuvaletler (sağ üstte); yalnızca hediyelik dükkanın (SHOP) yeri değişir. spot: entrance | stairs | toilets
def _muze(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M108 290 H10 V10 H290 V290 H192',5)
    s+=T('ENTRANCE',150,284,sz=25)+L('M150 260 V232 M140 242 L150 231 L160 242',3)
    s+=box(16,92,96,100,2.6,seed=3)+''.join(L(f'M22 {y} H106',1.8) for y in(104,116,166,178))+T('STAIRS',64,151)
    s+=box(178,16,106,66,3,seed=6)+T('TOILETS',231,58)
    x,y,wd,h={'entrance':(214,232,72,50),'stairs':(20,200,90,48),'toilets':(84,18,88,62)}[spot]
    s+=box(x,y,wd,h,3,'#111',seed=8)+T('SHOP',x+wd/2,y+h/2+9,'#fff',29)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('entrance','stairs','toilets'):w('xb212-n1a-'+_k,_muze(_k))
