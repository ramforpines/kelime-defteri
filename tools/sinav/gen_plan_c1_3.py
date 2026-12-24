# gen_tabela.py içinden çalışır: galeri kat planı (yalnızca halının yeri değişir)
def _c13plan(spot):
    def lab(x,y,w,h,t,hot=False,sz=27):
        while width(t,sz)>w-8:sz-=.5
        return box(x,y,w,h,3,'#111' if hot else '#fff',seed=5)+text(t,x+w/2,y+h/2+sz*.33,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=L('M110 262 H8 V8 H292 V262 H190',4)+L('M8 92 H180 M238 92 H292',4)
    s+=text('ENTRANCE',150,290,25,b=.6)+L('M150 264 V238 M141 248 L150 237 L159 248',3)
    s+=lab(16,196,100,56,'CAFÉ')
    s+=''.join(L(f'M232 {y} h52',2.6) for y in range(108,186,13))+L('M232 108 V186 M284 108 V186',2.6)+text('STAIRS',255,212,25,b=.6)
    x,y,wd={'end':(160,26,122),'opp':(92,128,116),'cafe':(16,142,114)}[spot]
    s+=lab(x,y,wd,44,'TAPESTRY',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('end','opp','cafe'):w('xc13-n1a-'+_k,_c13plan(_k))
