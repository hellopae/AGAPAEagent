import json,re
from lib import *
from scipy import ndimage
d=json.load(open('../sheets.json'))
ZONES=['th','asia','west','cyberhell']
CH_ORDER=['taan','plerng','dam','kan','boon','guard','nira']
K=2
res={}
def row_iou(masks):
    n=len(masks); v=[iou(masks[i],masks[(i+1)%n]) for i in range(n)]
    return v
def strays(c):
    a=np.array(c)[:,:,3]>=128
    lab,n=ndimage.label(a)
    if n<=1: return 0
    sizes=ndimage.sum(a,lab,range(1,n+1))
    big=sizes.max()
    return int(((sizes<0.01*big)&(sizes>=1)).sum()), int(sizes[sizes<0.01*big].sum()) if n>1 else 0
for z in ZONES:
    for k in CH_ORDER:
        info=d[f'{z}:{k}']
        nside=8 if info['rig'] else 4
        side=[side_cell(info,i,K) for i in range(nside)]
        dn=[vert_cell(info,i,0,K) for i in range(4)]
        up=[vert_cell(info,i,1,K) for i in range(4)]
        r={}
        for nm,cells in [('side',side),('down',dn),('up',up)]:
            m=[alpha_mask(c) for c in cells]
            v=row_iou(m)
            sr=[strays(c) for c in cells]
            r[nm]={'iou':v,'min':min(v),'mean':sum(v)/len(v),'max':max(v),'strays':[s if s else 0 for s in sr]}
        # also per-frame height (alpha bbox) for foot level consistency
        def bbox(c):
            a=np.array(c)[:,:,3]>=128; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]; return int(ys.min()),int(ys.max()),int(xs.min()),int(xs.max())
        r['feet']={nm:[bbox(c)[1] for c in cells] for nm,cells in [('side',side),('down',dn),('up',up)]}
        r['top']={nm:[bbox(c)[0] for c in cells] for nm,cells in [('side',side),('down',dn),('up',up)]}
        res[f'{z}:{k}']=r

hero=json.load(open('../hero.json'))
CW,CH,PB=cell_dims(K)
yama={}
for z in ZONES:
    sh=hero[z]; im=load(sh['src']); fs=sh['frameSize']; h=BASE_H*0.8*K
    for dr_ in ['down','up','left','right']:
        cells=[]
        for b in sh['directions'][dr_]:
            layer=Image.new('RGBA',(CW,CH),(0,0,0,0))
            height=h*sh['heightScale']; sc=height/fs['h']; width=fs['w']*sc
            crop=im.crop((b['x'],b['y'],b['x']+b['w'],b['y']+b['h']))
            x=CW/2-width/2+b['ox']*sc; y=(CH-PB)-h*sh['footOffset']-height+b['oy']*sc
            place(layer,crop,x,y,b['w']*sc,b['h']*sc); cells.append(layer)
        v=row_iou([alpha_mask(c) for c in cells])
        yama[f'{z}:{dr_}']={'iou':v,'min':min(v),'mean':sum(v)/len(v),'max':max(v)}
json.dump({'crew':res,'yama':yama},open('iou.json','w'))
for k,v in yama.items(): print(k,round(v['min'],3),round(v['mean'],3),round(v['max'],3))
