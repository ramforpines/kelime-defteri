# B1 Sınav 4 · kuşbakışı plan: park; üç resimde yalnızca sahnenin (STAGE) yeri değişir. spot: trees | lake | play
def _park(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'+box(6,6,288,288,4)
    s+=''.join(TREE(x,42,17) for x in(34,78,222,266))+T('TREES',150,48,sz=26)
    s+=L('M22 214 q-6 -46 44 -46 q30 -8 50 14 q24 26 2 56 q-16 38 -58 28 q-36 -8 -38 -52z',3,'#fff')+T('LAKE',72,226)
    # oyun alanı: salıncak ve kaydırak
    s+=box(186,196,96,86,3,seed=4)+L('M198 246 l8 -36 l8 36 M206 210 h34 M232 246 l8 -36 l8 36 M218 210 v22 h10 v-22 M254 246 v-34 q4 26 22 34',2.4)+T('PLAY',234,274,sz=25)
    x,y={'trees':(105,62),'lake':(66,122),'play':(190,146)}[spot]
    s+=box(x,y,90,42,3,'#111',seed=3)+T('STAGE',x+45,y+30,'#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('trees','lake','play'):w('xb14-n1a-'+_k,_park(_k))
