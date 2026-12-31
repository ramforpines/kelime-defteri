# B2 Sınav 15 · kuşbakışı meydan planı: belediye binası (üstte), fıskiye (ortada), otobüs durağı (altta); yalnızca çiçek tezgahının (FLOWERS) yeri değişir. spot: hall | fountain | bus
def _meydan(spot):
    T=lambda t,x,y,c='#111',sz=27:text(t,x,y,sz,fill=c,b=.7)
    s='<rect width="300" height="300" fill="#fff"/>'
    s+=box(64,10,172,62,3,seed=2)+T('TOWN HALL',150,50)
    s+=L('M106 152 a44 36 0 1 0 88 0 a44 36 0 1 0 -88 0',3)+L('M150 164 V138 M150 140 q-14 -12 -22 6 M150 140 q14 -12 22 6',2.4)
    s+=T('FOUNTAIN',150,214,sz=24)
    s+=L('M12 262 H288',3)+box(14,230,120,56,3,seed=5)+T('BUS STOP',74,267,sz=26)
    x,y={'hall':(82,78),'fountain':(8,128),'bus':(160,232)}[spot]
    w_=96 if spot=='fountain' else 134
    h_=34 if spot=='hall' else 48
    s+=box(x,y,w_,h_,3,'#111',seed=3)+T('FLOWERS',x+w_/2,y+(26 if spot=='hall' else 32),'#fff',23 if spot=='fountain' else 28)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">{s}</svg>\n'
for _k in('hall','fountain','bus'):w('xb215-n1a-'+_k,_meydan(_k))
