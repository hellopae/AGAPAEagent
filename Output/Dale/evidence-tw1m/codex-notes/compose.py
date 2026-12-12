from source import *
from scipy.ndimage import binary_dilation,binary_erosion,distance_transform_edt
Y,X=np.mgrid[:320,:320]
dy=[0,-2,-4,-2]*2
def polygon(points):
    a=Image.new('1',(320,320))
    ImageDraw.Draw(a).polygon(points,1)
    return np.array(a)
def shift(a,x=0,y=0):
    b=np.roll(a,(y,x),(0,1))
    b[(X<x)|(Y<y)|(X>=320+x)|(Y>=320+y)]=0
    return b
def cut(a,m):
    b=a.copy()
    b[~m]=0
    return b
def over(a,b):
    return np.array(Image.alpha_composite(Image.fromarray(a),Image.fromarray(b)))
from scipy.ndimage import binary_fill_holes,label
from functools import lru_cache
def read(p):return np.array(Image.open(p))
def jm(z,i,k):return read(J/f'masks/{k}-{z}-right-F{i}.png')>0
def orig(z,i):return read(J/f'rgba/{z}-right-F{i}.png')
def head(z):
    a=np.array(walk(z,1))
    m=read(K/f'masks/{z}-right-F1-head.png')>0
    assert (a[m,3]>=128).all()
    a[~m]=0
    a[m,3]=255
    return a,m
def lum(f):return f[:,:,:3]@[.299,.587,.114]
def grid(f,box,scale=4,lines=True):
    a=matte(Image.fromarray(f)).crop(box)
    a=a.resize((a.width*scale,a.height*scale),0)
    if lines:
        d=ImageDraw.Draw(a,'RGBA')
        for t in range(0,a.width,10*scale):
            d.line((t,0,t,a.height),(255,255,255,55))
            d.text((t,0),str(box[0]+t//scale))
        for t in range(0,a.height,10*scale):
            d.line((0,t,a.width,t),(255,255,255,55))
            d.text((0,t),str(box[1]+t//scale))
    return a
def line(p):return np.interp(X,*zip(*p))
def zone(n):return n.split('-')[0]
@lru_cache(None)
def gen(n):
 z=zone(n)
 ns=[k for k in fresh if zone(k)==z]
 idx=ns.index(n)
 raw=Image.open('raw/'+z+'.png').convert('RGB')
 w=raw.width/len(ns)
 dx,dy={'th-thorns':(13,0),'cyberhell-carry':(3,5),'cyberhell-shards':(3,5)}.get(n,(0,0))
 a=np.array(raw.crop((round(w*idx),0,round(w*(idx+1)),raw.height)).resize((320,320),1))
 if n=='th-thorns':
  a=np.array(raw.crop((round(w*(idx-dx/320)),0,round(w*(idx+1-dx/320)),raw.height)).resize((320,320),1))
  dx=0
 d=np.linalg.norm(a.astype(float)-np.median(a[:32],axis=(0,1)),axis=2)
 c,k=label(d>31,np.ones((3,3)))
 m=binary_fill_holes(c==1+np.argmax(np.bincount(c.ravel())[1:]))
 alpha=np.where(binary_erosion(m),255,np.clip((d-10)*1.55,0,255)*binary_dilation(m))
 a[alpha<245]=[11,8,12]
 return shift(np.dstack([a,alpha]).round().astype('uint8'),dx,dy)
def panel(fs,box,s,c,name):
 w,h=(box[2]-box[0])*s,(box[3]-box[1])*s
 p=Image.new('RGB',(w*c,h*((len(fs)+c-1)//c)))
 for j,f in enumerate(fs):p.paste(grid(f,box,s),(j%c*w,j//c*h))
 p.save(name+'.png')
if __name__=='__main__':
 panel([gen(n) for n in fresh],(30,90,310,260),2,2,'upper')
 for z in order:panel([np.array(walk(z,i)) for i in range(1,9)],(50,140,270,270),2,2,z)
 panel([np.array(walk(z,1)) for z in ['th','west']],(40,90,280,180),5,1,'heads')
