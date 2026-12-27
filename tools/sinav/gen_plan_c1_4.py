# gen_tabela.py içinden çalışır: konferans merkezinin katı (yalnızca öğle yemeğinin yeri değişir)
def _c14plan(spot):
    def lab(x,y,wd,h,t,hot=False,sz=27):
        while width(t,sz)>wd-8:sz-=.5
        return box(x,y,wd,h,3,'#111' if hot else '#fff',seed=5)+text(t,x+wd/2,y+h/2+sz*.33,sz,fill='#fff' if hot else '#111',b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+L('M8 8 H292 V212 H8 z',5)
    s+=lab(14,16,92,92,'HALL A')+lab(194,16,92,92,'HALL B')
    s+=lab(200,150,84,52,'LIFTS')
    # teras: korkuluk ve ağaçlar
    s+=L('M8 212 V290 H292 V212',3)+''.join(L(f'M{x} 278 V290',2) for x in range(24,290,16))+L('M8 278 H292',2)
    s+=text('TERRACE',232 if spot=='terrace' else 150,254,25,b=.6)
    x,y,wd,h={'between':(109,36,82,50),'terrace':(24,226,96,44),'lifts':(106,152,90,48)}[spot]
    s+=lab(x,y,wd,h,'LUNCH',True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('between','terrace','lifts'):w('xc14-n1a-'+_k,_c14plan(_k))
