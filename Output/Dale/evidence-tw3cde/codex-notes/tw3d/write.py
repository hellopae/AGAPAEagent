from checks import *
import sys
def result(z,i):
    f=OUT/f'final/{z}{i}.png'
    if not f.exists():return None,None
    return np.asarray(Image.open(f)),np.asarray(Image.open(OUT/f'final/{z}{i}-mask.png'))>0
for z in sys.argv[1:] or ZONES:
    for file,rs in descriptions(z):
        atlas=baseline(file)
        for i,(sx,sy,w,h,x,y) in enumerate(rs,1):
            pixels,m=result(z,i)
            if pixels is None:continue
            a=np.array(atlas.crop((sx,sy,sx+w,sy+h)))
            region=np.s_[y:y+h,x:x+w]
            assert m[region].sum()==m.sum()
            a[m[region]]=pixels[region][m[region]]
            atlas.paste(Image.fromarray(a),(sx,sy))
        atlas.save(OUT/'pending.webp',format='WEBP',lossless=True,exact=True,method=6)
        (OUT/'pending.webp').replace(ROOT/file)
        print(file,(ROOT/file).stat().st_size,flush=True)
