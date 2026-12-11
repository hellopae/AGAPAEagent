from core import *
import glob
NEW=[l.strip() for l in open('../newfiles.txt') if l.strip()]
def grid(items,path,title,cols=6,cell=230,cellh=None):
    """items: list of (img_path,label)"""
    cellh=cellh or cell
    ft=font(12); rows=(len(items)+cols-1)//cols
    W=cols*cell; H=30+rows*(cellh+44)
    im=Image.new('RGBA',(W,H),BG); dr=ImageDraw.Draw(im); dr.text((6,6),title,font=font(15),fill=(255,220,140))
    mets=[]
    for k,(p,lab) in enumerate(items):
        r,c=divmod(k,cols); x=c*cell; y=30+r*(cellh+44)
        src=load(p)
        a=np.array(src)[:,:,3]; ys=np.where((a>10).any(1))[0]; xs=np.where((a>10).any(0))[0]
        crop=src.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)) if len(ys) else src
        s=min((cell-16)/crop.width,(cellh-16)/crop.height); r_=crop.resize((max(1,int(crop.width*s)),max(1,int(crop.height*s))),Image.LANCZOS)
        im.alpha_composite(r_,(x+(cell-r_.width)//2,y+cellh-8-r_.height))
        dr.line([(x+6,y+cellh-8),(x+cell-6,y+cellh-8)],fill=(60,60,66))
        h=haze(src)
        text_c(dr,x+cell/2,y+cellh,lab[:34],ft,(225,225,225))
        text_c(dr,x+cell/2,y+cellh+14,f'{src.width}x{src.height}',ft,(150,150,160))
        flag=''
        if h['far']>=0.05 or h['edge']>=0.20: flag='  !!'
        elif h['far']>=0.02: flag='  ?'
        text_c(dr,x+cell/2,y+cellh+28,f"edge {h['edge']:.3f} far {h['far']:.4f}{flag}",ft,(255,150,120) if flag else (150,150,160))
        mets.append(dict(src=p,w=src.width,h=src.height,edge=h['edge'],far=h['far'],bbox_touch=bool((a[0]>8).any() or (a[-1]>8).any() or (a[:,0]>8).any() or (a[:,-1]>8).any())))
    im.convert('RGB').save(path,optimize=True)
    return mets
def main():
    res={}
    d=OUT+'07-ko-foes-stills/'; os.makedirs(d,exist_ok=True)
    ko=sorted(p for p in NEW if p.startswith('img/ko-pose-v1/foes/') and p.endswith('.webp'))
    res['ko']=grid([(p,os.path.basename(p)[:-5]) for p in ko],d+'_overview-ko-foes.png','ko-pose-v1/foes (ท่าล้มของศัตรู 17 ตัว · ภาพนิ่ง)',cols=5,cell=240,cellh=140)
    d=OUT+'08-souls-stills/'; os.makedirs(d,exist_ok=True)
    z3=sorted(p for p in NEW if p.startswith('img/z3-events/soul-') and p.endswith('.webp'))
    z4=sorted(p for p in NEW if p.startswith('img/z4-events/soul-') and p.endswith('.webp'))
    res['z3']=grid([(p,os.path.basename(p)[5:-5]) for p in z3],d+'_overview-z3-souls.png','z3-events souls (เต็มตัว + -profile)',cols=6,cell=210)
    res['z4']=grid([(p,os.path.basename(p)[5:-5]) for p in z4],d+'_overview-z4-souls.png','z4-events souls (เต็มตัว + -profile)',cols=4,cell=240)
    res['misc']=grid([('img/zone-boss-guide-v2.webp','zone-boss-guide-v2')],d+'_overview-zone-boss-guide-v2.png','zone-boss-guide-v2 (ภาพนิ่ง · ui.js)',cols=1,cell=300)
    json.dump(res,open('stills.json','w'))
    for k,v in res.items(): print(k,len(v))
main()
