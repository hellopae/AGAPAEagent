from checks import *
import io
from scipy.ndimage import maximum_filter
for z in ZONES:
    sources=descriptions(z)
    files=[]; frames=[]; before=[]; after=[]; masks=[]
    for i in range(1,9):
        p=OUT/f'final/{z}{i}-mask.png'
        masks.append(np.asarray(Image.open(p))>0 if p.exists() else np.zeros((320,320),bool))
    for path,rs in sources:
        old=baseline(path)
        new=Image.open(ROOT/path)
        assert new.format=='WEBP' and new.size==old.size
        new=new.convert('RGBA')
        before.append([np.array(rect_image(old,r)) for r in rs])
        after.append([np.array(rect_image(new,r)) for r in rs])
        allowed=np.zeros((old.height,old.width),bool)
        for i,(sx,sy,w,h,x,y) in enumerate(rs):
            allowed[sy:sy+h,sx:sx+w]|=masks[i][y:y+h,x:x+w]
        delta=np.any(np.array(old)!=np.array(new),axis=2)
        size=len(subprocess.check_output(['git','show','7acc46bc:'+path],cwd=ROOT))
        outside=int((delta&~allowed).sum())
        extended=int((delta&~maximum_filter(allowed,25)).sum())
        print(path,size,(ROOT/path).stat().st_size,int(delta.sum()),outside,extended,flush=True)
        assert outside==extended==0
        files.append(dict(path=path,old=size,new=(ROOT/path).stat().st_size,changed=int(delta.sum()),outside=outside,extended=extended))
    pre=Image.open(io.BytesIO(subprocess.check_output(['git','show','ffae1b58:'+sources[0][0]],cwd=ROOT))).convert('RGBA')
    for i,(a,b,m) in enumerate(zip(before[0],after[0],masks)):
        hip=HIP[z][i]
        d=hip_match(a,b,hip)
        assert d==hip
        toes=[toe(a,r) for r in TOES[z][i]]
        reach=[(x-hip[0],y-hip[1]) for x,y in toes]
        for aa,bb in zip(before,after):
            assert np.array_equal(aa[i][319],bb[i][319])
            assert masked(bb[i])[319].any()
            assert [toe(bb[i],r) for r in TOES[z][i]]==toes
            for x,y,r,s in TOES[z][i]: assert np.array_equal(aa[i][y:s,x:r],bb[i][y:s,x:r])
            assert hip_match(aa[i],bb[i],hip)==hip
            assert np.array_equal(b[m],bb[i][m])
            assert np.array_equal(aa[i][~m],bb[i][~m])
            assert np.array_equal(b[:,:,3],bb[i][:,:,3])
        assert np.array_equal(after[1][i],after[2][i])
        if z!='th':assert np.array_equal(b,after[1][i])
        assert len(holes(b))<=len(holes(a)),(z,i,holes(b))
        box=Image.fromarray(m).getbbox()
        frames.append(dict(frame=i+1,mask=box,changed=compare(a,b),hip=hip,hip_after=d,toes=toes,toes_after=[toe(b,r) for r in TOES[z][i]],reach=reach,reach_after=[(x-d[0],y-d[1]) for x,y in [toe(b,r) for r in TOES[z][i]]],ground=319,delta=0,outside=compare(a[~m].reshape(-1,1,4),b[~m].reshape(-1,1,4)),fallback_diff_before=compare(a,before[1][i]),fallback_diff_after=compare(b,after[1][i])))
        if m.any():
            assert np.array_equal(b,np.asarray(Image.open(OUT/f'final/{z}{i+1}.png')))
            trip=Image.new('RGB',(1920,390),'#282a30')
            for j,(label,pic) in enumerate([('Before TW3c',rect_image(pre,sources[0][1][i])),('TW3c',Image.fromarray(a)),('TW3d',Image.fromarray(b))]):
                trip.paste(gray(pic.crop((0,139,320,320))).resize((640,362),0),(640*j,28))
                ImageDraw.Draw(trip).text((640*j+10,6),f'{z}  F{i+1}     {label}',fill='white',font_size=16)
            trip.save(OUT/f'{z}-F{i+1}-triptych-2x.png')
    pics=[Image.fromarray(a) for a in after[0]]
    grid([(f'F{i+1}',a) for i,a in enumerate(pics)],z+'-contact-320.png')
    grid([(f'F{i+1}',a) for i,a in enumerate(pics)],z+'-chest-2x.png',(40 if z=='th' else 89,139,245 if z=='th' else 298,320))
    animate(pics,OUT/f'{z}-walk-320.gif',z)
    data[z]=dict(files=files,frames=frames)
(OUT/'pixel-checks.json').write_text(json.dumps(data,indent=2))
