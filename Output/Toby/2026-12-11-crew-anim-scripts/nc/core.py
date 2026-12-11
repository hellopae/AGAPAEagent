import json, math, os
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy import ndimage
R='/Users/agapae/agapae-work/AVEGEE/'
OUT='/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-11-new-chars/'
BG=(0x2a,0x2a,0x2e,255)
FT='/System/Library/Fonts/Supplemental/Ayuthaya.ttf'
def font(sz): return ImageFont.truetype(FT,sz)
_img={}
def load(p):
    if p not in _img: _img[p]=Image.open(R+p).convert('RGBA')
    return _img[p]
def mirror(c): return c.transpose(Image.FLIP_LEFT_RIGHT)
def paste_part(layer, r, x, y):
    x=int(round(x)); y=int(round(y))
    sx=max(0,-x); sy=max(0,-y)
    if sx>=r.width or sy>=r.height: return
    r=r.crop((sx,sy,r.width,r.height)); x+=sx; y+=sy
    w=min(r.width,layer.width-x); h=min(r.height,layer.height-y)
    if w<=0 or h<=0: return
    layer.alpha_composite(r.crop((0,0,w,h)),(x,y))
def crop_resize(im,box,w,h):
    sx,sy,sw,sh=box
    c=im.crop((sx,sy,sx+sw,sy+sh))
    return c.resize((max(1,int(round(w))),max(1,int(round(h)))),Image.LANCZOS)
def draw_parts(path, parts, S, W, H, ax, ay, mir=False):
    """parts of rig format [sx,sy,sw,sh,px,py,pw,ph,dx,dy,deg]; unit coords * S; origin at (ax,ay)"""
    im=load(path); layer=Image.new('RGBA',(W,H),(0,0,0,0))
    for p in parts:
        sx,sy,sw,sh,px,py,pw,ph=p[:8]; dx,dy,deg=(list(p[8:11])+[0,0,0])[:3] if len(p)>8 else (0,0,0)
        r=crop_resize(im,(sx,sy,sw,sh),pw*S,ph*S)
        if deg:
            big=Image.new('RGBA',(W*3,H*3),(0,0,0,0)); cx,cy=W*1.5,H*1.5
            paste_part(big,r,cx+px*S,cy+py*S)
            big=big.rotate(-deg,center=(cx,cy),resample=Image.BICUBIC)
            L=int(round(cx-(ax+dx*S))); T=int(round(cy-(ay+dy*S)))
            layer.alpha_composite(big.crop((L,T,L+W,T+H)))
        else:
            paste_part(layer,r,ax+(px+dx)*S,ay+(py+dy)*S)
    if mir: layer=mirror(layer)
    return layer
def amask(c,t=128): return np.array(c)[:,:,3]>=t
def iou(a,b):
    u=(a|b).sum(); return float((a&b).sum()/u) if u else 1.0
def cyc_iou(frames):
    m=[amask(f) for f in frames]; n=len(m)
    if n<2: return None
    v=[iou(m[i],m[(i+1)%n]) for i in range(n)]
    return {'min':min(v),'mean':sum(v)/n,'max':max(v)}
def lower_iou(frames,frac=.35):
    m=[amask(f) for f in frames]; n=len(m)
    if n<2: return None
    u=np.zeros_like(m[0])
    for x in m: u|=x
    ys=np.where(u.any(1))[0]
    if not len(ys): return None
    top,bot=ys.min(),ys.max(); cut=int(bot-(bot-top)*frac)
    mm=[]
    for x in m: y=x.copy(); y[:cut]=False; mm.append(y)
    v=[iou(mm[i],mm[(i+1)%n]) for i in range(n)]
    return sum(v)/n
def norm_height(f,H=256):
    """resize frame so that union? just frame bbox height-> not used"""
    return f
def haze(frame, target_h=256):
    """halo/fog metrics on the frame resized so the silhouette is target_h tall.
    edge_ratio  = pixels with alpha 10..200 / pixels alpha>200
    far_ratio   = semi-transparent pixels (alpha 10..200) lying >=3px (at target_h) from any opaque (alpha>=200) pixel / opaque pixels"""
    a=np.array(frame)[:,:,3]
    ys=np.where((a>10).any(1))[0]
    if not len(ys): return {'edge':0.0,'far':0.0,'opaque':0}
    top,bot=ys.min(),ys.max()+1; ch=bot-top
    k=target_h/ch
    if abs(k-1)>0.02:
        im=Image.fromarray(a[top:bot]); im=im.resize((max(1,int(round(a.shape[1]*k))),target_h),Image.LANCZOS); a=np.array(im)
    op=a>200; semi=(a>10)&(a<=200)
    n=op.sum()
    if n==0: return {'edge':0.0,'far':0.0,'opaque':0}
    dist=ndimage.distance_transform_edt(~op)
    far=(semi&(dist>=3)).sum()
    return {'edge':float(semi.sum()/n),'far':float(far/n),'opaque':int(n)}
def haze_clip(frames):
    hs=[haze(f) for f in frames]
    return {'edge':max(h['edge'] for h in hs),'far':max(h['far'] for h in hs)}
def foot_stats(frames):
    ys=[];xs=[];tops=[]
    for f in frames:
        a=np.array(f)[:,:,3]>=128; rr,cc=np.where(a)
        if not len(rr): continue
        b=rr.max(); ys.append(b); tops.append(rr.min())
        low=rr>b-0.12*(b-rr.min()+1); xs.append(cc[low].mean())
    if not ys: return None
    return {'foot_y':max(ys)-min(ys),'foot_x':max(xs)-min(xs),'top_y':max(tops)-min(tops),'h':max(ys)-min(tops)}
def empty_frames(frames):
    return [i for i,f in enumerate(frames) if (np.array(f)[:,:,3]>=128).sum()<50]
def border_touch(frames):
    r=[]
    for i,f in enumerate(frames):
        a=np.array(f)[:,:,3]>8
        if a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any(): r.append(i)
    return r
def fit_ms(durs):
    out=[];acc=0.0;done=0
    for d in durs:
        acc+=d; t=max(20,int(round(acc/10.0))*10-done); out.append(t); done+=t
    return out
def quant(f):
    return f.convert('RGB').quantize(colors=255,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
def save_gif(frames,durs,path):
    pal=[quant(f) for f in frames]
    pal[0].save(path,save_all=True,append_images=pal[1:],duration=fit_ms(durs),loop=0,disposal=2,optimize=False)
def text_c(dr,cx,y,s,f,fill=(235,235,235)):
    w=dr.textlength(s,font=f); dr.text((cx-w/2,y),s,font=f,fill=fill)
def labelled(frame, lines, W=None, pad=6, f=None, baseline=None):
    f=f or font(15)
    lh=int(f.size*1.35)
    W=W or frame.width; H=frame.height+lh*len(lines)+pad
    im=Image.new('RGBA',(W,H),BG); im.alpha_composite(frame,((W-frame.width)//2,0))
    dr=ImageDraw.Draw(im)
    if baseline is not None: dr.line([(0,baseline),(W,baseline)],fill=(70,70,78))
    for i,l in enumerate(lines): text_c(dr,W/2,frame.height+pad//2+i*lh,l,f,(230,230,230) if i==0 else (165,165,175))
    return im
def on_bg(frame):
    im=Image.new('RGBA',frame.size,BG); im.alpha_composite(frame); return im
