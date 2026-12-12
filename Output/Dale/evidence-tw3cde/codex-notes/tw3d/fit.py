from checks import *
import cv2,sys
from scipy.ndimage import distance_transform_edt
from scipy.optimize import minimize
def read(p):return Image.open(OUT/p).convert('RGBA')
def fit(a,b,m):
    old=np.asarray(a).astype('float32')
    src=np.asarray(b.resize((320,320),Image.Resampling.LANCZOS)).astype('float32')
    for q in old,src:q[:,:,:3]*=q[:,:,3:]/255
    dist=distance_transform_edt(m==0)+distance_transform_edt(m>0)
    y,x=np.where((dist<=13)&(old[:,:,3]>100))
    w=(.2+np.exp(-dist[y,x]*.22))
    w*=np.where(m[y,x]>0,.6,1.)
    tx,ty=x.astype('float32'),y.astype('float32')
    def error(v):
        dx,dy,k=map(float,v)
        scale=1+k*.01
        u=(tx[:,None]-160-dx)/scale+160
        v=(ty[:,None]-240-dy)/scale+240
        diff=np.abs(cv2.remap(src,u,v,cv2.INTER_LINEAR)[:,0]-old[y,x])
        return (w[:,None]*np.minimum(diff,80)).mean()+.012*(dx**2+dy**2+k**2)
    start=min(([i,j,0] for i in range(-8,9,2) for j in range(-8,9,2)),key=error)
    return minimize(error,start,method='Powell',bounds=[(-16,16),(-16,16),(-9,9)]).x.round(2).tolist()
def align(im,v):
    dx,dy,k=map(float,v)
    s=320*(1+k*.01)/im.width
    x=160+dx-160*(1+k*.01)
    y=240+dy-240*(1+k*.01)
    # One whole-frame isotropic downscale + translation, resampled in premultiplied alpha
    size=round(im.width*s)
    canvas=Image.new('RGBA',(400,400))
    canvas.paste(im.resize((size,size),Image.Resampling.LANCZOS),(40+round(x),40+round(y)))
    return canvas.crop((40,40,360,360))
def merge(a,b,mask):
    q=np.array(a); t=np.array(b)
    f=mask[:,:,None].astype(float)/255
    alpha=(1-f)*q[:,:,3:]+f*t[:,:,3:]
    rgb=((1-f)*q[:,:,:3]*q[:,:,3:]+f*t[:,:,:3]*t[:,:,3:])/np.maximum(alpha,.001)
    result=np.concatenate((rgb,alpha),axis=2).round().clip(0,255).astype('uint8')
    result[mask==0]=q[mask==0]
    return Image.fromarray(result)
def edit(name):
    z,i=name[:-1],int(name[-1])-1
    a=read('input/'+name+'.png')
    b=read('raw/'+name+('-2.png' if (OUT/'raw'/(name+'-2.png')).exists() else '-1.png'))
    m=np.array(Image.open(OUT/f'masks/{name}.png'))
    for l,t,r,d in TOES[z][i]:m[t:d,l:r]=0
    x,y=HIP[z][i];assert not m[y-3:y+4,x-3:x+4].any(),name
    v=overrides.get(name) or fit(a,b,m)
    aligned=align(b,v)
    c=merge(a,aligned,m)
    print(name,v,holes(np.array(c)))
    for box in TOES[z][i]:assert toe(np.array(a),box)==toe(np.array(c),box)
    assert np.array_equal(np.array(c)[319],np.array(a)[319])
    c.save(OUT/f'final/{name}.png')
    Image.fromarray(m).save(OUT/f'final/{name}-mask.png')
    return a,aligned,c,v
overrides={}
if __name__=='__main__':
    (OUT/'final').mkdir(exist_ok=True)
    for zone in sys.argv[1:] or ZONES:
        rows=[];reg={}
        for p in sorted((OUT/'raw').glob(zone+'*-1.png')):
            name=p.name.split('-')[0]
            a,b,c,v=edit(name);reg[name]=v
            rows.extend([a,b,c])
        if not rows:continue
        (OUT/f'{zone}-align.json').write_text(json.dumps(reg,indent=2))
        l=45 if zone=='th' else 93
        img=Image.new('RGB',(3*172*3,len(rows)//3*104*3),'#555964')
        for j,f in enumerate(rows):
            img.paste(gray(f.crop((l,190,l+172,294))).resize((516,312),0),(j%3*516,j//3*312))
        img.save(OUT/f'{zone}-check.png')
