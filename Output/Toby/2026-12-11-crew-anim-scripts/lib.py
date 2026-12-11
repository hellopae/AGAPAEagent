import json, math
from PIL import Image, ImageDraw, ImageFont
import numpy as np
R='/Users/agapae/agapae-work/AVEGEE/'
BG=(0x2a,0x2a,0x2e,255)
FONT_TH='/System/Library/Fonts/Supplemental/Ayuthaya.ttf'
def font(sz): return ImageFont.truetype(FONT_TH, sz)
_img={}
def load(p):
    if p not in _img: _img[p]=Image.open(R+p).convert('RGBA')
    return _img[p]
BASE_H=82.0  # CREW_H in scene.js (map) -- px per 1.0 character scale
STRIDE=14; SPEED=190.0   # art.js HERO_WALK_STRIDE ; walk-motion.js map speed 190 u/s
TICK4=STRIDE/SPEED*1000  # ms per frame of 4-frame walks (73.7)
def cell_dims(K):
    h=BASE_H*1.25*K
    return int(round(h*1.25)), int(round(h))+int(round(16*K/2))+6, int(round(8*K/2))  # CW, CH, bottom pad
def place(cell, im, x, y, w, h):
    """alpha-composite im resized to (w,h) at float top-left (x,y) onto cell"""
    w=max(1,int(round(w))); h=max(1,int(round(h)))
    r=im.resize((w,h), Image.LANCZOS)
    cell.alpha_composite(r, (int(round(x)),int(round(y)))) if (round(x)>=0 and round(y)>=0) else _clip_paste(cell,r,int(round(x)),int(round(y)))
def _clip_paste(cell,r,x,y):
    # clip negative offsets (overflow will be detected by border check, still draw what fits)
    sx=max(0,-x); sy=max(0,-y)
    r=r.crop((sx,sy,r.width,r.height)); cell.alpha_composite(r,(x+sx,y+sy))
def mirror(c): return c.transpose(Image.FLIP_LEFT_RIGHT)
def side_cell(info, i, K):
    CW,CH,PB=cell_dims(K)
    cell=Image.new('RGBA',(CW,CH),(0,0,0,0))
    h=BASE_H*info['scale']*K
    ax=CW/2; ay=CH-PB
    if info['rig']:
        return rig_cell(info, i, K, cell, ax, ay, h)
    sh=info['sheet']; sheet=load(sh['src']); fs=sh['frameSize']; b=sh['frames'][i]
    drawH=h*sh['heightScale']; ps=drawH/fs['h']; drawW=ps*fs['w']
    footY=ay-h*sh['footOffset']
    tmp=Image.new('RGBA',(CW*2,CH*2),(0,0,0,0))   # draw un-mirrored around centre then mirror about ax
    crop=sheet.crop((b['x'],b['y'],b['x']+b['w'],b['y']+b['h']))
    # canvas: translate(x,footY); scale(dir*(rightFacing? 1:-1),1); image at (-drawW/2+ox*ps, -drawH+oy*ps)
    direction=1  # walking right
    sign=-direction if sh['rightFacing'] is False else direction
    x0=-drawW/2+(b.get('ox',0))*ps; y0=-drawH+(b.get('oy',0))*ps
    layer=Image.new('RGBA',(CW,CH),(0,0,0,0))
    # work in a layer centred on ax: draw at ax+x0 ; if sign<0 mirror about ax
    place(layer,crop,ax+x0,footY+y0,b['w']*ps,b['h']*ps)
    if sign<0:
        # mirror about vertical line x=ax  (layer width CW, ax=CW/2 -> plain flip)
        layer=mirror(layer)
    return layer
def rig_cell(info,i,K,cell,ax,ay,h):
    rig=info['rig']; sheet=load(rig['src'])
    parts=rig['clips']['walk-right'][i]   # face>0
    face=1
    sign = 1 if ((face<0)==(not rig['rightFacing'])) else -1
    layer=Image.new('RGBA',(CW:=cell.width,CH:=cell.height),(0,0,0,0))
    S=h
    for p in parts:
        sx,sy,sw,sh_,px,py,pw,ph=p[:8]; dx,dy,deg=(list(p[8:11])+[0,0,0])[:3] if len(p)>8 else (0,0,0)
        crop=sheet.crop((sx,sy,sx+sw,sy+sh_))
        W=max(1,int(round(pw*S))); H=max(1,int(round(ph*S)))
        r=crop.resize((W,H),Image.LANCZOS)
        # position in unit coords (origin at foot), x scaled by sign later via mirror
        ox=ax+(px+dx)*S; oy=ay+(py+dy)*S
        if deg:
            # rotate about (dx,dy) which is the translate origin
            big=Image.new('RGBA',(CW*2,CH*2),(0,0,0,0))
            cx,cy=CW,CH   # position of rotation origin in big
            big.alpha_composite(r,(int(round(cx+px*S)),int(round(cy+py*S))))
            big=big.rotate(-deg,center=(cx,cy),resample=Image.BICUBIC)
            big=big.crop((int(cx-ax-dx*S),int(cy-ay-dy*S),int(cx-ax-dx*S)+CW,int(cy-ay-dy*S)+CH))
            layer.alpha_composite(big)
        else:
            if ox<0 or oy<0: _clip_paste(layer,r,int(round(ox)),int(round(oy)))
            else: layer.alpha_composite(r,(int(round(ox)),int(round(oy))))
    if sign<0: layer=mirror(layer)
    return layer
def vert_cell(info, i, row, K):
    CW,CH,PB=cell_dims(K)
    layer=Image.new('RGBA',(CW,CH),(0,0,0,0))
    h=BASE_H*info['scale']*K
    v=load(info['vertical']); cw=v.width/4; chh=v.height/2
    w=h*cw/chh
    crop=v.crop((int(i*cw),int(row*chh),int((i+1)*cw),int((row+1)*chh)))
    ax=CW/2; ay=CH-PB
    place(layer,crop,ax-w/2,ay-h,w,h)
    return layer
def alpha_mask(c): return np.array(c)[:,:,3]>=128
def iou(a,b):
    u=(a|b).sum()
    return float((a&b).sum()/u) if u else 1.0
def touches_border(c):
    a=np.array(c)[:,:,3]>8
    return bool(a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any())
def fit_lines_ms(n,tick):
    """GIF frame durations (multiples of 10ms) with cumulative rounding"""
    out=[];acc=0.0;done=0
    for k in range(n):
        acc+=tick; t=int(round(acc/10.0))*10-done; t=max(20,t); out.append(t); done+=t
    return out
