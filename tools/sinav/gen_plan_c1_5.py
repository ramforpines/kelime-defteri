# gen_tabela.py içinden çalışır: botanik bahçesi (yalnızca orkidelerin yeri değişir)
def _c15plan(spot):
    def lab(x,y,wd,h,t,hot=False,sz=26):
        while width(t,sz)>wd-8:sz-=.5
        return box(x,y,wd,h,3,'#111' if hot else '#fff',seed=5)+text(t,x+wd/2,y+h/2+sz*.33,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M118 288 H8 V8 H292 V288 H182',5)
    s+=text('GATE',150,293,25,b=.6)
    # palmiye evi (solda), arkasında boşluk
    s+=lab(18,72,118,58,'PALM HOUSE')
    # gölet (ortada)
    s+=L('M96 176 q2 -26 54 -25 q54 1 54 27 q-1 24 -56 23 q-52 0 -52 -25z',3,'#fff')+text('POND',150,185,25,b=.6)
    # kaya bahçesi (sağ üst)
    s+=''.join(L(f'M{x} {y} l7 -13 h12 l7 13z',2.4,'#fff') for x,y in((190,72),(222,72),(254,72),(206,92),(238,92)))
    s+=text('ROCKS',235,120,25,b=.6)
    s+=TREE(40,258,13)+TREE(264,256,13)
    x,y,wd,h={'pond':(94,212,112,46),'palm':(18,18,112,46),'rock':(178,14,108,40)}[spot]
    s+=lab(x,y,wd,h,'ORCHIDS',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('pond','palm','rock'):w('xc15-n1a-'+_k,_c15plan(_k))
