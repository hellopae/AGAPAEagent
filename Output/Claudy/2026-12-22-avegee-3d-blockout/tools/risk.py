import json,numpy as np
from PIL import Image,ImageDraw
S='/private/tmp/claude-501/s/017365254704/scratchpad/z2/'
T='/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-22-avegee-3d-blockout/input/'
W,H=1920,1280
for z,g in(('th',T+'town-zone1-ground.jpg'),('asia',S+'ground.jpg')):
    m=np.frombuffer(open(S+f'walk-{z}.raw','rb').read(),np.uint8).reshape(H,W)>0
    # run of solid cells below each cell
    below=np.zeros((H,W),np.int32)
    for y in range(H-2,-1,-1):below[y]=np.where(~m[y],np.where(~m[y+1],below[y+1]+1,0),0)
    risk=np.zeros((H,W),bool)
    hh,ww=34,9            # body about 68 tall, 36 wide in world units
    near=m.copy()
    for d in range(1,ww+1):near[:,d:]|=m[:,:-d];near[:,:-d]|=m[:,d:]
    for d in range(1,hh+1):
        foot=np.zeros_like(m);foot[:-d]=near[d:]
        risk|=(~m)&foot&(below>=d+14)
    base=Image.open(g).convert('RGB').resize((W*2,H*2));a=np.asarray(base).astype(float)
    M=np.kron(m,np.ones((2,2),bool));R=np.kron(risk,np.ones((2,2),bool))
    a[M]=a[M]*.75+np.array([40,230,90])*.25
    a[R]=a[R]*.45+np.array([255,240,0])*.55
    o=Image.fromarray(a.astype('uint8'));d=ImageDraw.Draw(o,'RGBA')
    for depth,p in json.load(open(S+f'cuts-{z}.json')):d.polygon([tuple(q) for q in p],fill=(255,40,220,120))
    for x in range(0,3840,160):d.line([x,0,x,2560],fill=(255,255,255,90));[d.text((x+3,y+3),f'{x},{y}',fill=(255,255,0,255)) for y in range(0,2560,320)]
    for y in range(0,2560,160):d.line([0,y,3840,y],fill=(255,255,255,90))
    o.save(S+f'risk-{z}.jpg',quality=88);print(z,risk.mean(),m.mean())
    for i,b in enumerate([(0,200,1340,1240),(1240,200,2580,1240),(2500,200,3840,1240),(300,1120,1700,2120),(1240,1120,2580,2120),(2500,1120,3840,2120)]):o.crop(b).save(S+f'r-{z}-{i}.jpg',quality=86)
