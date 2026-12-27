# b1_6 kuşbakışı plan: at çiftliği. Üç resimde yalnızca samanlığın (HAY) yeri değişir. spot: across | stable | maingate
def _at(spot):
    T=lambda t,x,y,sz=27,c='#111':text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+box(6,6,288,288,3.4)
    # ahırlar: sol duvar boyunca bölmeli uzun bina, yazı dikey
    s+=box(16,72,52,142,3,seed=5)+L('M26 72 V214 M16 100 H26 M16 129 H26 M16 157 H26 M16 186 H26',2)+f'<g transform="rotate(-90 47 143)">{T("STABLES",47,152)}</g>'
    # pist: iç içe iki dikey oval
    s+=L('M86 118 a57 57 0 0 1 114 0 V168 a57 57 0 0 1 -114 0z',3)+L('M105 118 a38 38 0 0 1 76 0 V168 a38 38 0 0 1 -76 0z',3)+T('TRACK',143,152,24)
    # ana kapı: altta çitte açıklık ve iki kanat
    s+=L('M106 294 H180',8,'none').replace('#111','#fff')+L('M106 294 V264 M180 294 V264',5)+L('M106 270 L132 288 M180 270 L154 288',3)+T('GATE',143,258)
    x,y={'across':(212,121),'stable':(16,20),'maingate':(192,244)}[spot]
    s+=box(x,y,74,44,3,'#111',seed=3)+T('HAY',x+37,y+32,29,'#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('across','stable','maingate'):w('xb16-n1a-'+_k,_at(_k))
