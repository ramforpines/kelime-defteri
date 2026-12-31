# B1 Sınav 13 · kuşbakışı ev planı: yatak odası, mutfak, salon, giriş; yalnızca çalışma masasının (DESK) yeri değişir. spot: living | bedroom | kitchen
def _ev(spot):
    T=lambda t,x,y,c='#111',sz=25:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M12 12 H288 V288 H12 z',5)
    s+=L('M150 12 V70 M150 114 V150 M12 150 H60 M106 150 H194 M240 150 H288',4)
    s+=T('BEDROOM',80,38)+T('KITCHEN',220,38)+T('LIVING ROOM',150,178)
    s+=box(20,52,48,78,2.4,seed=2)+box(27,58,34,18,2,seed=4)
    s+=box(222,56,56,36,2.4,seed=7)+L('M234 68 a7 7 0 1 0 14 0 a7 7 0 1 0 -14 0 M254 80 a7 7 0 1 0 14 0 a7 7 0 1 0 -14 0',2)
    s+=box(28,240,116,36,2.6,seed=9)+L('M42 240 V276 M130 240 V276',2)
    x,y={'bedroom':(74,82),'kitchen':(180,104),'living':(188,206)}[spot]
    s+=box(x,y,72,38,3,'#111',seed=3)+T('DESK',x+36,y+28,'#fff',27)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('living','bedroom','kitchen'):w('xb113-n1a-'+_k,_ev(_k))
