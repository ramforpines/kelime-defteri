# B1 Sınav 8 kuşbakışı plan: alışveriş caddesi. Üç resimde yalnızca bisikletin (BIKE) yeri değişir. spot: gap | fountain | shoes
def _cadde(spot):
    def b(x,y,wd,h,t,hot=False,sz=28):
        while width(t,sz)>wd-8:sz-=.5
        return box(x,y,wd,h,3,'#111' if hot else '#fff',seed=3)+text(t,x+wd/2,y+h/2+sz*.33,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=b(6,14,92,72,'BANK')+b(200,14,94,72,'BAKERY')
    s+=L('M0 98 H300 M0 152 H300',2.6)+L('M6 125 H296',1.8,'none','stroke-dasharray="14 12"')
    s+=L('M22 206 a38 38 0 1 0 76 0 a38 38 0 1 0 -76 0',3.4,'#fff')+L('M46 206 a14 14 0 1 0 28 0 a14 14 0 1 0 -28 0',2.4)+L('M60 192 q-3 -9 -11 -7 M60 192 q3 -9 11 -7',2.4)+text('FOUNTAIN',66,278,27,b=.7)
    s+=b(196,226,98,66,'SHOES')
    s+=b(*{'gap':(107,24,84,52),'fountain':(104,182,84,48),'shoes':(203,164,84,50)}[spot],'BIKE',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('gap','fountain','shoes'):w('xb18-n1a-'+_k,_cadde(_k))
