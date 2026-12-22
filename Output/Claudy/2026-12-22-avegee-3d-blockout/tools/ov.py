import json,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
S=sys.argv[1];D='img/map-zone1/v7r/'
W,H=3840,2560
g=Image.new('RGB',(9830,6554))
for r in range(1,8):
    for c in range(1,11):
        try:g.paste(Image.open(f'{D}r{r}-c{c}.webp').convert('RGB'),((c-1)*1024,(r-1)*1024))
        except FileNotFoundError:print('missing',r,c)
g=g.resize((W,H),Image.LANCZOS);g.save(S+'/ground.jpg',quality=90)
m=np.frombuffer(open(S+'/walk.raw','rb').read(),np.uint8).reshape(1280,1920)
m=Image.fromarray(m).resize((W,H),Image.NEAREST)
a=np.asarray(g).astype(float);k=np.asarray(m)>0
a[k]=a[k]*.62+np.array([40,230,90])*.38
o=Image.fromarray(a.astype('uint8'));d=ImageDraw.Draw(o)
s=json.load(open(S+'/sites.json'))
for h in s['houses']:d.rectangle([h['x']-h['w']/2,h['y']-h['h'],h['x']+h['w']/2,h['y']],outline=(255,60,220),width=4)
for p in s['props']:d.ellipse([p['x']-p['rx'],p['y']-p['ry'],p['x']+p['rx'],p['y']+p['ry']],outline=(255,60,220),width=3)
for n,t in s['stations'].items():
    if 'hit' in t:d.rectangle(t['hit'],outline=(80,200,255),width=4);d.text((t['hit'][0]+6,t['hit'][1]+4),n,fill='white')
for x in range(0,W,320):d.line([x,0,x,H],fill=(255,255,255),width=1);d.text((x+3,2),str(x),fill='yellow')
for y in range(0,H,320):d.line([0,y,W,y],fill=(255,255,255),width=1);d.text((3,y+3),str(y),fill='yellow')
o.save(S+'/walk-overlay.jpg',quality=88)
o.resize((1920,1280)).save(S+'/ov-small.jpg',quality=85)
