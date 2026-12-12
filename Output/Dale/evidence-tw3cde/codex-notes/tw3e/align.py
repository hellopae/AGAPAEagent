from masks import *
from scipy.ndimage import label
from PIL import ImageFilter
def box(im):
 return im.getchannel('A').point(lambda x:255*(x>=128)).getbbox()
def spans(a):return np.where(np.diff(np.r_[False,a,False]))[0].reshape(-1,2)
def foot(im,i):
 a=np.array(im)[:,:,3]>=128
 ids,n=label(a[-15:])
 b=[]
 for j in range(1,n+1):
  yy,xx=np.where(ids==j)
  if yy.max()>=12 and np.ptp(xx)>=8:b.append([xx.min().item(),xx.max().item()+1])
 b=np.array(sorted(b))
 ab=b[-1 if (i-1)%4<2 else 0]
 x,y=ab
 return (x+y-1)/2,ab.tolist()
def raw(key):
 im=Image.open('raw/'+key+'.png').convert('RGBA')
 a=np.array(im)
 a[a[:,:,3]<24]=0
 a[a[:,:,3]>238,3]=255
 return Image.fromarray(a)
def align(key,s,anchor,dx=0,dy=0,light=1):
 z,i=key.split('-')[0][:-1],int(key.split('-')[0][-1])
 im=raw(key)
 orig=ref(z,i)
 target=foot(orig,i)[0]
 a=im.resize(tuple(round(d*s) for d in im.size),Image.Resampling.LANCZOS)
 x=round(target-anchor*s)+dx
 y=320-box(a)[3]+dy
 out=Image.new('RGBA',(320,320));out.paste(a,(x,y))
 b=np.array(out)
 b[b[:,:,3]<10]=0
 if light!=1:b[:,:,:3]=np.clip(np.rint(b[:,:,:3]*light),0,255)
 out=Image.fromarray(b)
 m=mask(z,i)
 mix=Image.composite(out,orig,Image.fromarray(np.uint8(m*255)))
 sx,sy,w,h,bx,by=reg[z]['walk'][i-1]
 print(key, (x,y),'before',foot(orig,i),'after',foot(mix,i),'bbox lower',box(out.crop((0,248,320,320))),'limits',bx,bx+w)
 return mix,out
def inspect(params):
 ims=[]
 for k,p in params.items():
  if not Path('raw/'+k+'.png').exists():continue
  z,i=k.split('-')[0][:-1],int(k.split('-')[0][-1])
  l=22 if z=='th' else 80
  m,a=align(k,*p)
  ims+=[j.crop((l,185,l+229,320)).resize((458,270),0) for j in [ref(z,i),a,m]]
 if ims:sheet(ims,3).save('preview.png')
if __name__=='__main__':
 from params import params
 inspect(params)
