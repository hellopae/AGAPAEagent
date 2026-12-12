from final import *
def mask(n,i,k):return (L if n in approved else Path('.'))/f'masks/{n}-right-F{i}-{k}.png'
def export(n):
 if n in approved:
  for i in range(1,9):
   path=Path(f'rgba/{n}-right-F{i}.png')
   path.write_bytes((L/path).read_bytes())
  return
 t,h,u,neck=fixed(n)
 Image.fromarray(u).save(f'masks/{n}-backing.png')
 for i in range(1,9):
  f,top,waist,lock=build(n,i)
  s=dy[i-1]
  Image.fromarray(f).save(f'rgba/{n}-right-F{i}.png')
  for k,a in dict(head=shift(h,y=s),top=top[:,:,3]>0,carry=lock&~shift(h,y=s),waist=waist,neck=shift(neck,y=s)).items():
   Image.fromarray(a).save(mask(n,i,k))
def filename(z):return D/f'worker-{z}-carry-side-v1'
def pack(z):
 atlas=Image.new('RGBA',(2700,1200))
 path=filename(z)
 meta=dict(image=path.name+'.webp',cell=320,foot=[160,320],padding=3,layout=['x','y','width','height','offsetX','offsetY'],sets={})
 y=3;width=0
 for kind in types:
  n=z+'-'+kind
  frames=[]
  scale=json.loads((D/(stem(n)+'.json')).read_text())['rows'][0].get('scale',1)
  meta['sets'][kind]=dict(scale=scale,frames=frames)
  x=3;bottom=0
  for i in range(1,9):
   f=Image.open(f'rgba/{n}-right-F{i}.png')
   l,t,r,b=f.getbbox()
   tile=f.crop((l,t,r,b))
   frames.append([x,y,r-l,b-t,l,t])
   atlas.paste(tile,(x,y))
   x+=tile.width+6
   bottom=max(bottom,tile.height)
  y+=bottom+6;width=max(width,x-3)
 atlas=atlas.crop((0,0,width,y-3))
 meta.update(width=atlas.width,height=atlas.height)
 atlas.save('packed.webp',lossless=True,quality=100,method=6,exact=True)
 Path('packed.webp').replace(path.with_suffix('.webp'))
 path.with_suffix('.json').write_text(json.dumps(meta,indent=1)+'\n')
 print(z,atlas.size,path.with_suffix('.webp').stat().st_size,flush=True)
if __name__=='__main__':
 import sys
 for z in sys.argv[1:] or order:
  for t in types:export(z+'-'+t)
  pack(z)
