from verify import *
from PIL import ImageSequence
from collections import Counter
import hashlib
counts=Counter()
rows=list(csv.DictReader(open('measurements.csv')))
assert len(rows)==192
for n in zones:
 fs=[]
 src=read(f'rgba/{n}-right-F1.png')
 unit=read(mask(n,1,'top')).astype(bool)
 for i in range(1,9):
  s=dy[i-1]
  unit&=~shift(read(mask(n,i,'waist')).astype(bool),y=-s)
 for i in range(1,9):
  s=dy[i-1]
  f=read(f'rgba/{n}-right-F{i}.png')
  a=read(f'rgba/{n}-left-F{i}.png')
  assert np.array_equal(a,f[:,::-1])
  if n in approved:assert np.array_equal(f,read(L/f'rgba/{n}-right-F{i}.png'))
  assert diff(f,shift(src,y=s),shift(unit,y=s))==0,(n,i)
  if n.startswith('west') and i==8:
   m=f[:,:,3]>=128;w=np.array(walk('west',8))[:,:,3]>=128
   assert np.array_equal(binary_fill_holes(m)&~m,binary_fill_holes(w)&~w)
  counts['frames']+=2
 assert Image.open(n+'-right-contact-320.png').size==(1280,640)
 for k in ['right','left','right-guide']:
  g=Image.open(n+'-'+k.split('-')[0]+'-320'+('-guide' if 'guide' in k else '')+'.gif')
  assert g.n_frames==40 and g.size==(320,320) and g.info['loop']==0
  seq=[(f.convert('RGB').tobytes(),f.info['duration']) for f in ImageSequence.Iterator(g)]
  assert sum(t for _,t in seq)==3520 and all(a==seq[j%8][0] for j,(a,t) in enumerate(seq))
  if k=='right':right=seq[:8]
  if k=='left':
   for j,(a,t) in enumerate(seq[:8]):
    assert a==ImageOps.mirror(Image.frombytes('RGB',(320,320),right[j][0])).tobytes()
  counts['loops']+=1
 print(n,'unit',unit.sum(),'rune',read('masks/'+n+'-rune.png').sum() if n.startswith('cyberhell') and n in fresh else '-')
for r in rows:
 assert not any(int(r[k]) for k in ['halo','armDiff','legDiff','extraParts','below259','headDiff'])
 assert int(r['holes'])==(379 if r['set'].startswith('west-') and r['frame']=='8' else 0)
 assert int(r['foot'])>0
for z in order:
 for ext in ['webp','json']:
  f=filename(z).with_suffix('.'+ext)
  counts[ext]+=f.stat().st_size
  print(f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest())
assert Image.open('all-12-sets-48px.gif').n_frames==40
print(counts)
