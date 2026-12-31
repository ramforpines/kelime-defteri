# B2 Sınav 8 · kuşbakışı site planı: iki blok ve kapı; yalnızca geri dönüşüm kutularının (BINS) yeri değişir. spot: gate | between | behind
def _site(spot):
    T=lambda t,x,y,c='#111',sz=28:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M12 282 H112 M188 282 H288 M112 282 V262 M188 282 V262',4)+T('GATE',150,296,sz=24)
    s+=box(14,100,106,104,3,seed=2)+T('BLOCK',67,146)+T('A',67,178)
    s+=box(180,100,106,104,3,seed=5)+T('BLOCK',233,146)+T('B',233,178)
    s+=TREE(34,36,13)+TREE(150,36,13)
    x,y={'gate':(20,230),'between':(114,218),'behind':(194,30)}[spot]
    if spot=='between':y=132
    w_=72 if spot=='between' else 92
    if spot=='between':x=114
    s+=box(x,y,w_,42,3,'#111',seed=3)+T('BINS',x+w_/2,y+31,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('gate','between','behind'):w('xb28-n1a-'+_k,_site(_k))
