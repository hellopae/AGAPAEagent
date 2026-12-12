import sys
from paint import *

preview='--preview' in sys.argv
for zone in ZONES:
    if len(sys.argv)>1 and not preview and zone not in sys.argv[1:]:
        continue
    paths=descriptions(zone)
    actual=[(path,rs,baseline(path)) for path,rs in paths]
    path,rs,main=actual[0]
    edits={}
    for i,r in enumerate(rs,1):
        if (zone,i) not in OPS:
            continue
        art=Painting(rect_image(main,r))
        OPS[zone,i](art)
        pixels,_=art.finish()
        changed=np.any(pixels!=art.original,axis=2)
        edits[i]=(pixels,changed)
    print(zone,[(i,int(m.sum())) for i,(_,m) in edits.items()],flush=True)
    for path,rs,atlas in actual[:1] if preview else actual:
        for i,(pixels,changed) in edits.items():
            sx,sy,w,h,x,y=rs[i-1]
            if changed.sum()!=changed[y:y+h,x:x+w].sum():
                raise ValueError((path,i, 'repair outside rect'))
            r=(sx,sy,sx+w,sy+h)
            a=np.array(atlas.crop(r))
            m=changed[y:y+h,x:x+w]
            a[m]=pixels[y:y+h,x:x+w][m]
            atlas.paste(Image.fromarray(a),r[:2])
        if preview:
            atlas.save(OUT/f'{zone}-preview.webp',lossless=True,exact=True)
        else:
            atlas.save(ROOT/path,format='WEBP',lossless=True,exact=True,method=6)
