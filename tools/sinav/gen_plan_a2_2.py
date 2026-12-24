# A2 Sınav 2 kuşbakışı planı: kamp yeri. gen_tabela.py içinden çalışır; yalnızca çadırın yeri değişir.
def camp(spot):
    def lab(x,y,w,h,t,hot=False,sz=24):
        return box(x,y,w,h,3,'#111' if hot else '#fff',seed=5)+text(t,x+w/2,y+h/2+sz*.34,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M82 6 q-14 24 0 48 t0 48 t0 48 t0 48 t0 48 t0 48',3)+''.join(L(f'M14 {y} q10 -8 20 0 t20 0',2.2) for y in(30,80,196,246,282))
    s+=text('RIVER',40,146,24,b=.7)
    s+=lab(180,108,112,54,'SHOWERS')
    # büyük ağaç
    s+=L('M232 236 V278 M246 236 V278',3)+L('M190 224 q-20 -20 8 -32 q2 -22 30 -16 q20 -16 36 4 q28 4 20 26 q14 20 -16 28 q-10 16 -30 4 q-20 14 -32 -4 q-16 2 -16 -10z',2.6,'#fff')
    s+=L('M112 292 H128 M194 292 H210',4)+text('GATE',161,298,24,b=.6)
    x,y={'river':(94,96),'tree':(140,200),'showers':(194,28)}[spot]
    # çadır: siyah üçgen + beyaz yazılı kutu
    s+=L(f'M{x+2} {y+30} L{x+42} {y} L{x+82} {y+30}z',3,'#111')+lab(x,y+30,84,36,'TENT',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for k in('river','tree','showers'):w('xa22-n1a-'+k,camp(k))
