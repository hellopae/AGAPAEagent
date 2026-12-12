from pack import *
import csv
def diff(a,b,m):return ((a!=b).any(2)&m).sum()
def measure(z):
 if z=='th':start,cols,width=193,[128,130],4
 if z=='west':start,cols,width=193,[154,158],4
 if z=='asia':start,cols,width=180,[155,160],5
 if z=='cyberhell':start,cols,width=194,[157,160],4
 vals=[]
 for i in range(1,9):
  r,g,b,_=np.array(walk(z,i)).astype(int).transpose(2,0,1)
  sel={'th':(r>122)&(r-g>30)&(g-b>21),'west':(r>81)&(r-g>23)&(g-b>6),'asia':(r-g>35)&(g<70),'cyberhell':(r>110)&(r-g>34)}[z]
  vals.append(float(np.mean([np.nonzero(sel[start:225,x:x+width])[0].min()+start for x in cols])))
 return vals, (vals[0]+vals[4]-vals[2]-vals[6])/2
def check(z):
 path=filename(z)
 atlas=Image.open(path.with_suffix('.webp')).convert('RGBA')
 meta=json.loads(path.with_suffix('.json').read_text())
 print(z,measure(z))
 for kind in types:
  n=z+'-'+kind
  back=read((L if n in approved else Path('.'))/f'masks/{n}-backing.png')
  for i,(x,y,b,d,dx,yy) in enumerate(meta['sets'][kind]['frames'],1):
   s=dy[i-1]
   tile=atlas.crop((x,y,x+b,y+d))
   a=Image.new('RGBA',(320,320))
   a.paste(tile,(dx,yy))
   assert a.getbbox()==(dx,yy,dx+b,yy+d)
   p=np.array(atlas.crop((x-3,y-3,x+b+3,y+d+3)))
   p[3:-3,3:-3]=0
   assert not p.any()
   f=np.array(a)
   src=read(f'rgba/{n}-right-F{i}.png')
   assert diff(f,src,(src[:,:,3]>0)|(f[:,:,3]>0))==0
   a.save(f'rgba/{n}-right-F{i}.png')
   if n in approved:assert np.array_equal(f,read(L/f'rgba/{n}-right-F{i}.png'))
   h,waist,top,arm=[read(mask(n,i,k)).astype(bool) for k in ['head','waist','top','carry']]
   if i==1:f1=f;arm1=arm;h1=h
   edge=h&binary_dilation(shift(back,y=s)[:,:,3]>0,np.ones((3,3)))
   halo=edge&(lum(f)>lum(shift(back,y=s))+40)
   assert np.array_equal(h,shift(h1,y=s))
   wh=np.array(walk(z,i))
   solid=f[:,:,3]>=128
   holes=binary_fill_holes(solid)&~solid
   cc=label(solid,np.ones((3,3)))[1]
   legs=(f[:,:,3]>0)&~top&~waist
   arm0=shift(arm1,y=s)
   assert np.all(f[h,3]==255)
   assert diff(f[:,:,:3],shift(np.array(walk(z,1)),y=s)[:,:,:3],h&~edge)==0
   if z=='cyberhell' and n in fresh:
    rune=read('masks/'+n+'-rune.png').astype(bool)
    assert diff(f,shift(np.array(walk(z,1)),x=6,y=s),shift(rune,y=s))==0
   issues=[int(v) for v in [halo.sum(),diff(f,shift(f1,y=s),arm0),diff(f,wh,legs),cc-1,holes.sum(),diff(f,wh,Y>=260),diff(f,shift(f1,y=s),h),diff(f,wh,Y>=259)]]
   if any(issues):print(n,i,issues)
   assert solid[319].any()
   for side in ['right','left']:
    if side=='left':
     a=ImageOps.mirror(a)
     a.save(f'rgba/{n}-left-F{i}.png')
     assert np.array_equal(np.array(a),f[:,::-1])
    yield [n,side,i,s,arm0.sum(),legs.sum(),edge.sum(),round(lum(f)[edge].max(),2),solid[319].sum(),*issues]
if __name__=='__main__':
 with open('measurements.csv','w') as stream:
  wr=csv.writer(stream)
  wr.writerow('set side frame dy arm legs contact peak foot halo armDiff legDiff extraParts holes below260 headDiff below259'.split())
  for z in order:wr.writerows(check(z))
