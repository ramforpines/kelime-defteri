# C1 Sınav 2 · kuşbakışı plan: gözlemevi arazisi; yalnızca hava direğinin (MAST) yeri değişir
def _obs(spot):
    def b(x,y,wd,h,t,hot=False,sz=26):
        while width(t,sz)>wd-8:sz-=.5
        return box(x,y,wd,h,3,'#111' if hot else '#fff',seed=3)+text(t,x+wd/2,y+h/2+sz*.33,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M0 254 H300',2.6)+L('M6 276 H296',1.8,'none','stroke-dasharray="14 12"')
    # kubbe (daire) ve teleskop yarığı
    s+=L('M20 80 a58 58 0 1 0 116 0 a58 58 0 1 0 -116 0',3,'#fff')+L('M70 23 V56 M86 23 V56',2.4)+text('DOME',78,96,28,b=.7)
    s+=b(160,98,132,62,'LIBRARY')
    s+=b(12,176,128,66,'CAR PARK')
    s+=TREE(184,226,13)+TREE(276,222,13)
    s+=b(*{'dome':(132,44,72,44),'park':(146,194,72,44),'library':(190,36,72,44)}[spot],'MAST',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('library','dome','park'):w('xc12-n1a-'+_k,_obs(_k))
