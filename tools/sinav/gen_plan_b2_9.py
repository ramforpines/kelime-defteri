# B2 Sınav 9 · kuşbakışı park planı: göl, kafe, giriş kapısı; yalnızca gönüllü çadırının (TENT) yeri değişir. spot: gate | cafe | lake
def _park(spot):
    T=lambda t,x,y,c='#111',sz=28:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M12 12 H288 V282 H112 M36 282 H12 V12 M36 282 V262 M112 282 V262',4)+T('GATE',74,296,sz=24)
    s+=L('M26 130 q4 -44 52 -40 q62 -12 82 22 q26 36 -10 54 q-48 24 -96 6 q-32 -10 -28 -42z',3)+T('LAKE',98,142)
    s+=box(186,120,94,54,3,seed=4)+T('CAFÉ',233,157)
    s+=TREE(40,50,13)+TREE(252,56,13)+TREE(250,252,13)
    x,y={'gate':(32,216),'cafe':(192,182),'lake':(66,28)}[spot]
    s+=box(x,y,84,40,3,'#111',seed=3)+T('TENT',x+42,y+30,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('gate','cafe','lake'):w('xb29-n1a-'+_k,_park(_k))
