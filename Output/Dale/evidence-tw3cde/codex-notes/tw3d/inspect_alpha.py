from checks import *
from scipy.ndimage import label
for p in sorted((OUT/'final').glob('*[0-9].png')):
  a=np.array(Image.open(p))[:,:,3]
  m=np.array(Image.open(OUT/'final'/f'{p.stem}-mask.png'))
  for threshold in [32,100,128,180]:
    ls,n=label(a>=threshold,np.ones((3,3)))
    cc=np.bincount(ls.ravel())
    for i in range(1,n+1):
        if cc[i]>10000:continue
        y,x=np.where(ls==i)
        if y.min()>185 and y.max()<290 and len(y)>=1:print(p.stem,threshold,cc[i],x.min(),y.min(),x.max(),y.max(),m[y,x].max())
