from align import *
from params import *
from scipy.ndimage import gaussian_filter
def poly(points):
 m=Image.new('L',(320,320));ImageDraw.Draw(m).polygon(points,255);return np.array(m)>0
def render(key):
 name=key.split('-')[0];z,i=name[:-1],int(name[-1])
 orig=ref(z,i)
 _,a=align(key,*params[key])
 b=np.array(a)
 if name in shade:
  amount,l=shade[name]
  b[:,:,:3]=np.rint(b[:,:,:3]*(1-(1-amount)*gaussian_filter(poly(l).astype(float),2.2))[:,:,None])
 if name in ("th1","th4","th5"):
  # Shadow directly beneath the bag.
  region={"th1":[(72,236),(85,237),(109,246),(102,252),(73,246)],"th4":[(70,235),(83,239),(103,246),(99,251),(70,246)],"th5":[(72,232),(92,239),(109,243),(100,250),(72,244)]}[name]
  b[:,:,:3]=np.rint(b[:,:,:3]*(1-.53*gaussian_filter(poly(region).astype(float),1.2))[:,:,None])
 m=mask(z,i)
 from protect import protect
 m=protect(name,m)
 for p in cut.get(name,[]):b[poly(p)]=0
 for p in keep.get(name,[]):
  m=np.minimum(m,distance_transform_edt(~poly(p))/3)
 # Apply a 3-pixel transition towards the editable side of the contours.
 # Exclude unrelated generated fists and accessories unconnected to the trousers.
 ids,n=label((b[:,:,3]>12)&(m>0))
 main=ids==np.bincount(ids.flatten())[1:].argmax()+1
 if name!="west6":b[(m>0)&(distance_transform_edt(~main)>1.5)]=0
 mix=Image.composite(Image.fromarray(b),orig,Image.fromarray(np.uint8(m*255)))
 v=np.array(mix)
 ids,count=label(v[:,:,3]>10)
 major=ids==np.bincount(ids.flatten())[1:].argmax()+1
 v[(m>0)&(gaussian_filter(major.astype(float),1)<.002)]=0
 v[(m>0)&(v[:,:,3]==0)]=0
 mix=Image.fromarray(v)
 assert not (np.any(v!=np.array(orig),axis=2)&(m==0)).any()
 return mix,m
if __name__=='__main__':
 import sys
 for z in zones[:2]:
  ims=[]
  for key in list(params):
   if not key.startswith(z) or (sys.argv[1:] and key.split('-')[0] not in sys.argv[1:]):continue
   x=32 if z=='th' else 88
   a,m=render(key)
   ims.append(a.crop((x,190,x+210,320)).resize((525,325),0))
  if ims:sheet(ims,3).save(z+'check.png')
