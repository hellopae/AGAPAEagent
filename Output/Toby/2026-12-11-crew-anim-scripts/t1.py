import json,sys
from lib import *
d=json.load(open('../sheets.json'))
K=2
for key in ['th:taan','th:nira','west:guard']:
    info=d[key]
    n=8 if info['rig'] else 4
    CW,CH,PB=cell_dims(K)
    sheet=Image.new('RGBA',(CW*n,CH*3),BG)
    for i in range(n):
        for r,c in enumerate([side_cell(info,i,K), vert_cell(info,i//(n//4),0,K), vert_cell(info,i//(n//4),1,K)]):
            sheet.alpha_composite(c,(i*CW,r*CH))
    sheet.convert('RGB').save(f'test_{key.replace(":","_")}.png')
    print(key,sheet.size)
