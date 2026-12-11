from core import *
RIG=json.load(open('../rigs.json'))
ZONES=['th','asia','west','cyberhell']
S=200; W=460; H=560; PAD=100
AX=W/2; AY=H-PAD
def C(group,cid,frames,durs,src,title,note='',loop=True):
    return dict(group=group,id=cid,frames=frames,durs=durs,src=src,title=title,note=note,loop=loop,ay=AY)
def yama_clips():
    out=[]
    book_idle=[1000,320,100,480]
    for z in ZONES:
        b=RIG['yama'][z]['book']
        for d in ['down','left','right','up']:
            fr=[draw_parts(b['src'],p,S,W,H,AX,AY) for p in b['clips'][f'walk-{d}']]
            out.append(C('yama',f'yama-book-walk-{d}-{z}',fr,[7/190*1000]*8,b['src'],f'Yama book walk {d} · {z}','8 เฟรม · 7 หน่วย/เฟรม @190 u/s = 36.8 ms'))
            fi=[draw_parts(b['src'],p,S,W,H,AX,AY) for p in b['clips'][f'idle-{d}']]
            out.append(C('yama',f'yama-book-idle-{d}-{z}',fi,book_idle,b['src'],f'Yama book idle {d} · {z}','4 เฟรม [1000,320,100,480] ms'))
        c=RIG['yama'][z]['combat']
        fr=[draw_parts(c['src'],[p],S,W,H,AX,AY) for p in c['clips']['idle']]
        out.append(C('yama',f'yama-combat-idle-{z}',fr,[1000,240,420,100,100,260],c['src'],f'Yama sword idle (combat) · {z}','6 เฟรม [1000,240,420,100,100,260] ms'))
        fr=[draw_parts(c['src'],[p],S,W,H,AX,AY) for p in c['clips']['hurt']]
        out.append(C('yama',f'yama-combat-hurt-{z}',fr,[100,150,140,160],c['src'],f'Yama hurt · {z}','4 เฟรม [100,150,140,160] ms · เล่นครั้งเดียวในเกม',loop=False))
        # tea
        t=RIG['yama'][z]['tea']
        for mode in ['sit','sleep','hop','wake']:
            clip=t['clips'][mode]
            if mode in('sit','sleep'): total=2800; step=70
            else:
                total=max([k[0] for k in clip['poses']]+[k[0] for k in clip['scale']]+[k[0] for k in clip['lift']]+[0]); total=max(total,560) if mode=='hop' else total+60; step=40
            fr=[];ds=[]
            tt=0
            while tt<total:
                fr.append(tea_frame(t,clip,tt)); ds.append(step); tt+=step
            out.append(C('yama',f'yama-tea-{mode}-{z}',fr,ds,t['src'],f'Yama tea {mode} · {z}',f'keyframe sampled every {step} ms',loop=mode in('sit','sleep')))
        # sword rig (8 frames)
        sw=RIG['sword'][z]; sheet=RIG['swordSheets'][z]; sc=S*1.0/sheet['bodyHeight']
        SF=[85,80,60,35,40,80,100,100]
        for weapon in ['default','fang']:
            fr=[]
            for i in range(8):
                layer=Image.new('RGBA',(W+300,H),(0,0,0,0)); im=load(sw['src'])
                for (sx,sy,w,h,dx,dy) in [sw['body'][i],sw[weapon][i]]:
                    r=crop_resize(im,(sx,sy,w,h),w*sc,h*sc); paste_part(layer,r,(W+300)/2+dx*sc,AY+dy*sc)
                fr.append(layer)
            out.append(C('yama',f'yama-sword-slash-{weapon}-{z}',fr,SF,sw['src'],f'Yama sword slash ({weapon}) · {z}','8 เฟรม SWORD_FRAME_MS · ครั้งเดียวในเกม',loop=False))
    return out
def tea_frame(t,clip,time):
    name=[k for k in clip['poses'] if k[0]<=time][-1][1]
    def sample(keys,fb):
        if not keys: return fb
        for i,k in enumerate(keys):
            if k[0]>time:
                if i==0: return k[1:]
                b=keys[i-1]; return [b[j+1]+(k[j+1]-b[j+1])*(time-b[0])/(k[0]-b[0]) for j in range(len(k)-1)]
        return keys[-1][1:]
    sx,sy=sample(clip['scale'],[1,1]); lift=sample(clip['lift'],[0])[0]
    part=t['parts'][name]
    layer=draw_parts(t['src'],[part],S,W,H,AX,AY-S*lift)
    if abs(sx-1)>1e-6 or abs(sy-1)>1e-6:
        layer=layer.transform((W,H),Image.AFFINE,(1/sx,0,AX-AX/sx,0,1/sy,(AY-S*lift)-(AY-S*lift)/sy),resample=Image.BICUBIC)
    return layer
if __name__=='__main__':
    cs=yama_clips(); print(len(cs))
    import collections
    keys=['yama-book-walk-down-th','yama-book-walk-left-th','yama-combat-idle-th','yama-tea-hop-th','yama-sword-slash-default-th','yama-tea-wake-asia']
    sel=[c for c in cs if c['id'] in keys]
    n=max(len(c['frames']) for c in sel)
    sheet=Image.new('RGBA',(W*min(n,8),H*len(sel)),BG)
    for r,c in enumerate(sel):
        for i,f in enumerate(c['frames'][:8]): sheet.alpha_composite(f if f.size==(W,H) else f.crop((0,0,W,H)),(i*W,r*H))
    sheet.convert('RGB').resize((sheet.width//2,sheet.height//2)).save('t_yama.png'); print(sheet.size)
