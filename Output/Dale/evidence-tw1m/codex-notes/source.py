from pathlib import Path
J=Path('/Users/agapae/agapae-work/.codex-worktrees/20261212T105524Z-4ba64c72/output/coordination/2026-12-12-tw1j')
K=Path('/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261212T120335Z-c962309e/output/coordination/2026-12-12-tw1k')
import numpy as np, io, json, subprocess
from pathlib import Path
from PIL import Image, ImageDraw,ImageOps
zones=['asia-shards','cyberhell-thorns']
rig=json.loads(Path('../../../src/worker-region-rig-assets.js').read_text().split(' = ')[1].rstrip(';\n'))
def matte(im):
    a=Image.new('RGB',im.size,'#647281')
    a.paste(im,(0,0),im.getchannel('A'))
    return a
def walk(z,i):
    r=rig[z.split('-')[0]]
    x,y,w,h,dx,dy=r['walk'][i-1]
    a=Image.new('RGBA',(320,320))
    a.paste(Image.open('../../../'+r['walkSrc']).convert('RGBA').crop((x,y,x+w,y+h)),(dx,dy))
    return a
L=Path('/Users/agapae/agapae-work/.codex-worktrees/20261212T121927Z-d28ebf1f/output/coordination/2026-12-12-tw1l')
D=Path('../../../img/workers')
order=['th','asia','west','cyberhell']
types=['carry','thorns','shards']
approved=zones
zones=[z+'-'+t for z in order for t in types]
fresh=[n for n in zones if n not in approved]
rig['th']=dict(walkSrc='img/workers/worker-th-side-walk-v3.webp',walk=json.loads(Path('../../../src/worker-meal-rig-assets.js').read_text().split('TH_WALK_PARTS = ')[1].split(';')[0]))
def stem(n):
 z,t=n.split('-')
 return f"worker-{z}-carry"+('' if t=='carry' else '-'+t)+'-v1'
def old(n):return Image.open(D/(stem(n)+'.webp')).crop((0,0,320,320)).convert('RGBA')
if __name__=='__main__':
 a=Image.new('RGB',(1280,1280))
 for j,z in enumerate(order):
  a.paste(matte(walk(z,1)),(0,j*320))
  for k,t in enumerate(types):
   n=z+'-'+t
   a.paste(matte(old(n)),(320+k*320,j*320))
   print(n,json.loads((D/(stem(n)+'.json')).read_text())['rows'][0].get('scale',1))
 a.save('refs.png')
