import json,re
from lib import *
d=json.load(open('../sheets.json')); hero=json.load(open('../hero.json'))
ZONES=['th','asia','west','cyberhell']; CH_ORDER=['taan','plerng','dam','kan','boon','guard','nira']
K=2
def lower(masks,frac=0.35):
    # lower part of silhouette: below (feet - frac*height) where height from union bbox over frames
    u=np.zeros_like(masks[0])
    for m in masks: u|=m
    ys=np.where(u.any(1))[0]; top,bot=ys.min(),ys.max()
    cut=int(bot-(bot-top)*frac)
    out=[]
    for m in masks:
        mm=m.copy(); mm[:cut]=False; out.append(mm)
    return out
def rowv(ms,step=1):
    n=len(ms); v=[iou(ms[i],ms[(i+step)%n]) for i in range(n)]; return v
res={}
for z in ZONES:
    for k in CH_ORDER:
        info=d[f'{z}:{k}']; ns=8 if info['rig'] else 4
        rows={'side':[side_cell(info,i,K) for i in range(ns)],'down':[vert_cell(info,i,0,K) for i in range(4)],'up':[vert_cell(info,i,1,K) for i in range(4)]}
        r={}
        for nm,cells in rows.items():
            m=[alpha_mask(c) for c in cells]
            lw=lower(m)
            v=rowv(lw); r[nm]={'low_mean':sum(v)/len(v),'low_min':min(v)}
            if info['rig'] and nm=='side':
                v2=rowv(m,2); r[nm]['step2_mean']=sum(v2)/len(v2); r[nm]['step2_min']=min(v2)
                v2=rowv(lw,2); r[nm]['low_step2_mean']=sum(v2)/len(v2)
        res[f'{z}:{k}']=r
CW,CH,PB=cell_dims(K); yres={}
for z in ZONES:
    sh=hero[z]; im=load(sh['src']); fs=sh['frameSize']; h=BASE_H*0.8*K
    for dr_ in ['down','up','left','right']:
        cells=[]
        for b in sh['directions'][dr_]:
            layer=Image.new('RGBA',(CW,CH),(0,0,0,0))
            height=h; sc=height/fs['h']; width=fs['w']*sc
            crop=im.crop((b['x'],b['y'],b['x']+b['w'],b['y']+b['h']))
            place(layer,crop,CW/2-width/2+b['ox']*sc,(CH-PB)-height+b['oy']*sc,b['w']*sc,b['h']*sc); cells.append(layer)
        m=[alpha_mask(c) for c in cells]; v=rowv(lower(m)); yres[f'{z}:{dr_}']={'low_mean':sum(v)/len(v),'low_min':min(v)}
json.dump({'crew':res,'yama':yres},open('iou2.json','w'))
print('yama low:',{k:round(v['low_mean'],3) for k,v in yres.items()})
for k,r in res.items(): print(k,*[f"{r[n]['low_mean']:.3f}" for n in ['side','down','up']], ('step2 %.3f low2 %.3f'%(r['side']['step2_mean'],r['side']['low_step2_mean'])) if 'step2_mean' in r['side'] else '')
