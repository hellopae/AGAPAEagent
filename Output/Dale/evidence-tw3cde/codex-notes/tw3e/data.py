from pathlib import Path
import io,subprocess,json
from PIL import Image,ImageDraw
import numpy as np
root=Path('../../..')
zones=['th','west','asia','cyberhell']
reg=json.loads((root/'src/worker-region-rig-assets.js').read_text().split(' = ')[1].split(';')[0])
reg['th']=dict(walkSrc='img/workers/worker-th-side-walk-v3.webp',walk=json.loads((root/'src/worker-meal-rig-assets.js').read_text().split('TH_WALK_PARTS = ')[1].split(';')[0]))
def base(path,rev='bc76ef8a'):
 return Image.open(io.BytesIO(subprocess.check_output(['git','show',rev+':'+path]))).convert('RGBA')
def frame(a,r):
 sx,sy,w,h,x,y=r
 im=Image.new('RGBA',(320,320));im.paste(a.crop((sx,sy,sx+w,sy+h)),(x,y));return im
def ref(z,i):return Image.open(f'ref/{z}{i}.png').convert('RGBA')
def sheet(ims,n,bg='#c0c6cc'):
 w,h=ims[0].size
 out=Image.new('RGB',(n*w,((len(ims)+n-1)//n)*h),bg)
 for i,im in enumerate(ims):out.paste(im,(i%n*w,i//n*h),im if im.mode=='RGBA' else None)
 return out
if __name__=='__main__':
 for z in zones:
  a=base(reg[z]['walkSrc'])
  for i,r in enumerate(reg[z]['walk'],1):frame(a,r).save(f'ref/{z}{i}.png')
  if z in zones[:2]:
   old=base(f'img/workers/worker-{z}-sheet-v2.webp','237945d4^')
   for i in range(4):old.crop((320*i,320,320*i+320,640)).save(f'ref/{z}old{i+1}.png')
 for z in zones[:3]:sheet([ref(z,i) for i in range(1,9)],4).save(z+'.png')
 sheet([ref(z,'old'+str(i)) for z in zones[:2] for i in range(1,5)],4).save('old.png')
