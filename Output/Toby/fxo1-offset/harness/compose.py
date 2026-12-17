import json, math, sys, os
from PIL import Image, ImageDraw, ImageFont
W=int(sys.argv[1]); items=sys.argv[2].split(',')  # e.g. fire:fire_m,seal:overdueSeal
CW,CH=(380,280) if W==1280 else (270,300)
try: F=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',13)
except Exception: F=ImageFont.load_default()
def pick(info):
    tg=info['log'][0]; best=None
    for k,v in (info['logTruth'] or {}).items():
        if abs(v['h']-tg['h'])>0.12: continue
        d=math.hypot(v['x']-tg['x'],v['y']-tg['y'])
        if best is None or d<best[0]: best=(d,k,v)
    return tg,best
def panel(phase,what,name,label):
    info=json.load(open(f'ev/{phase}-{W}/{what}.json'))[name]
    tg,m=pick(info); _,k,v=m
    now=(info['truth'] or {}).get(k,v)   # the same figure when the picture was taken
    cr=info['cr']; sk=1/info['k']
    cx=cr[0]+v['x']*sk; cy=cr[1]+v['y']*sk          # true centre on the screen
    ex=cr[0]+tg['x']*sk; ey=cr[1]+tg['y']*sk        # where the effect was aimed
    im=Image.open(info['file']).convert('RGB')
    x0=int(cx-CW/2); y0=int(cy-CH/2)
    crop=im.crop((x0,y0,x0+CW,y0+CH)); d=ImageDraw.Draw(crop)
    px,py=cx-x0,cy-y0
    d.line((px-14,py,px-4,py),fill=(255,40,40),width=2); d.line((px+4,py,px+14,py),fill=(255,40,40),width=2)
    d.line((px,py-14,px,py-4),fill=(255,40,40),width=2); d.line((px,py+4,px,py+14),fill=(255,40,40),width=2)
    qx,qy=ex-x0,ey-y0
    d.ellipse((qx-4,qy-4,qx+4,qy+4),outline=(60,255,60),width=2)
    dx,dy=(tg['x']-v['x']),(tg['y']-v['y'])
    d.rectangle((0,0,CW,34),fill=(0,0,0)); d.text((4,2),f'{label} - {phase} - {name}',fill=(255,255,255),font=F); d.text((4,18),f'aim - target = ({dx:+.1f}, {dy:+.1f}) px  {k}',fill=(255,255,120),font=F)
    return crop,(dx,dy,k)
rows=[]; meta={}
for it in items:
    what,name=it.split(':')
    try:
        a,ma=panel('before',what,name,what); b,mb=panel('after',what,name,what)
    except Exception as e: print('skip',it,e); continue
    row=Image.new('RGB',(CW*2+6,CH),(30,30,30)); row.paste(a,(0,0)); row.paste(b,(CW+6,0)); rows.append(row); meta[it]={'before':ma,'after':mb}
sheet=Image.new('RGB',(CW*2+6,(CH+6)*len(rows)),(30,30,30))
for i,r in enumerate(rows): sheet.paste(r,(0,i*(CH+6)))
out=sys.argv[3]; sheet.save(out,quality=85); json.dump(meta,open(out+'.json','w'),indent=1); print(out,meta)
