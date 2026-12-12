from atlas import *
from align import foot,box
from params import params
import hashlib
from PIL import ImageSequence
from scipy.ndimage import maximum_filter
def blob(f):return subprocess.check_output(['git','show','bc76ef8a:'+f])
def check(z):
 files=[]
 metrics=[]
 for j,(path,rs) in enumerate(pages(z)):
  data=blob(path)
  src=Image.open(io.BytesIO(data)).convert('RGBA')
  dst=Image.open(root/path).convert('RGBA')
  assert dst.size==src.size
  valid=np.zeros((dst.height,dst.width),bool)
  for i,r in enumerate(rs,1):
   sx,sy,w,h,x,y=r
   before=frame(src,r)
   after=frame(dst,r)
   pic=Image.open(f'frames/{z}{i}.png')
   m=np.array(Image.open(f'mask/{z}{i}.png'))>0
   assert m.sum()==m[y:y+h,x:x+w].sum()
   valid[sy:sy+h,sx:sx+w]=m[y:y+h,x:x+w]
   delta=(np.array(before)!=np.array(after)).any(axis=2)
   assert not (delta&~m).any()
   assert np.array_equal(np.array(after)[m],np.array(pic)[m])
   assert np.array_equal(np.array(after)[:,:,3],np.array(pic)[:,:,3])
   assert np.array_equal(np.array(before)[:204],np.array(after)[:204])
   if j==0:
    assert np.array_equal(np.array(after),np.array(pic))
    x1,b1=foot(before,i);x2,b2=foot(after,i)
    a,b=box(before)[3]-1,box(after)[3]-1
    assert a==b==319 and abs(x1-x2)<=4 and delta.sum()>4500
    k=next(k for k in params if k.startswith(z+str(i)))
    assert len(list(Path('raw').glob(z+str(i)+'-*.png')))<=4
    metrics.append(dict(frame=z+str(i),selected=k,tries=len(list(Path('raw').glob(z+str(i)+'-*.png'))),old=[x1,a],new=[x2,b],dx=x2-x1,span=[b1,b2],changed=int(delta.sum()),outside=int((delta&~m).sum()),outside12=int((delta&~maximum_filter(m,size=25)).sum())))
  outside=int(((np.array(src)!=np.array(dst)).any(axis=2)&~valid).sum())
  assert outside==0
  files.append(dict(path=path,before=len(data),after=(root/path).stat().st_size,outside=outside))
  if j==0 and z=='th':
   for opt in ('near','q100'):
    if opt=='near':
     res=subprocess.check_output(['cwebp','-quiet','-near_lossless','95','-exact',str(root/path),'-o','-'])
    else:
     res=subprocess.check_output(['cwebp','-quiet','-q','100','-exact',str(root/path),'-o','-'])
    a=np.array(Image.open(io.BytesIO(res)).convert('RGBA'),int);b=np.array(dst,int)
    err=np.abs(a-b)[(~valid)&(b[:,:,3]>0)]
    files[-1][opt]={'bytes':len(res),'maxErr':int(err.max()),'diff':int((err>0).any(axis=1).sum())}
  print(files[-1],flush=True)
 return files,metrics
if __name__=='__main__':
 same={}
 for z in zones[2:]:
  for f,rs in pages(z):
   assert (root/f).read_bytes()==blob(f)
   same[f]=hashlib.sha256(blob(f)).hexdigest()
 report={'identical':same}
 for z in zones[:2]:report[z]=check(z)
 Path('measurements.json').write_text(json.dumps(report,indent=2))
