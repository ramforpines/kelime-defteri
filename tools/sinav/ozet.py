#!/usr/bin/env python3
"""Bütün yeni düzen sınavlarda kullanılmış konu ve durumları listeler (yeni sınavda tekrar olmasın diye): python3 ozet.py"""
import glob,importlib.util,sys,os
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/src')
for f in sorted(glob.glob(H+'/src/x_*.py')):
    try:s=importlib.util.spec_from_file_location('x',f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);X=m.X
    except Exception as e:print(f,'okunamadı',e);continue
    print('##',X['id'],'|',X['L3']['sc'][0][1][:140])
    for k in('L1','L2'):print('  ',k,' | '.join(q['q'][:75]+' > '+q['right'][:45] for q in X[k]))
    print('   R1',' | '.join(q['x'].split('\n')[0] for q in X['R1']))
    for k in('L4','R2','R3','R5'):print('  ',k,X[k].get('title',''))
