# C1 Sınav 1 · kuşbakışı plan: adliyenin giriş katı; yalnızca danışma masasının (DESK) yeri değişir
def _court(spot):
    def b(x,y,wd,h,t,hot=False,sz=27):
        while width(t,sz)>wd-8:sz-=.5
        return box(x,y,wd,h,3,'#111' if hot else '#fff',seed=3)+text(t,x+wd/2,y+h/2+sz*.33,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M8 8 H292 V292 H92 M44 292 H8 V8',5)
    # mahkeme salonları (üstte), kapı aralıklarıyla
    s+=L('M8 92 H62 M96 92 H164 M198 92 H292 M150 8 V92',4)+text('COURT 1',79,56,27,b=.7)+text('COURT 2',221,56,27,b=.7)
    # merdiven (solda) ve asansör (sağ altta)
    s+=L('M11 140 H88 V248 H11 z',3,'#fff')+''.join(L(f'M11 {y} H88',2) for y in(158,176,230))+text('STAIRS',49.5,212,24,b=.6)
    s+=b(184,240,74,48,'LIFT')
    s+=L('M68 298 V270 M60 279 L68 269 L76 279',3)
    s+=b(*{'court':(214,98,74,42),'stairs':(93,182,74,42),'lift':(184,164,74,42)}[spot],'DESK',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('court','stairs','lift'):w('xc11-n1a-'+_k,_court(_k))
