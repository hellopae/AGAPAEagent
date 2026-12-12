from paint import *
from scipy.ndimage import binary_fill_holes, label

# One region around each visible toe, ordered by x for separated feet and by
# vertical position for overlapping feet. These regions exclude the other foot.
TOES={
    'th':[
        [(65,295,107,320),(180,283,240,320)],[(63,286,105,318),(157,291,203,320)],
        [(129,291,174,320),(146,258,186,283)],[(102,301,151,320),(179,266,220,301)],
        [(64,295,107,320),(183,281,239,320)],[(62,286,105,316),(157,290,203,320)],
        [(128,288,174,320),(142,254,187,277)],[(100,301,151,320),(178,264,220,303)],
    ],
    'asia':[
        [(117,298,150,320),(232,278,289,318)],[(113,291,149,311),(191,291,249,320)],
        [(197,290,221,320),(207,253,233,280)],[(164,301,200,320),(214,263,274,304)],
        [(117,297,150,320),(232,277,289,318)],[(113,291,149,311),(192,290,249,320)],
        [(196,285,220,320),(201,252,234,276)],[(162,301,199,320),(218,263,275,305)],
    ],
    'west':[
        [(124,298,166,320),(252,275,298,316)],[(120,285,158,313),(225,277,263,320)],
        [(211,284,239,320),(218,255,253,280)],[(172,303,214,320),(244,256,284,298)],
        [(124,298,166,320),(252,275,298,316)],[(120,285,158,313),(225,277,263,320)],
        [(211,284,239,320),(217,252,253,278)],[(172,303,214,320),(244,257,284,301)],
    ],
    'cyberhell':[
        [(127,292,166,320),(251,279,303,320)],[(123,286,161,313),(217,283,260,320)],
        [(199,283,238,320),(222,257,245,279)],[(162,301,205,320),(246,258,294,301)],
        [(127,292,166,320),(251,279,303,320)],[(123,286,161,313),(217,283,260,320)],
        [(199,282,238,320),(222,256,245,280)],[(162,301,205,320),(246,258,294,301)],
    ],
}
HIP={
    'th':[(133,207),(132,207),(128,205),(131,201),(132,207),(131,209),(130,202),(133,204)],
    'asia':[(178,202),(179,208),(164,204),(162,199),(173,205),(170,211),(174,198),(174,199)],
    'west':[(177,220),(171,218),(180,213),(172,215),(171,218),(177,220),(184,211),(173,213)],
    'cyberhell':[(195,213),(194,215),(168,211),(173,210),(198,223),(190,227),(191,205),(194,208)],
}
TIMING=json.loads((OUT/'timing.json').read_text())

def masked(a):
    return a[:,:,3]>=128

def toe(a, box):
    x,y,r,b=box
    ys,xs=np.where(masked(a)[y:b,x:r])
    assert len(xs)>12,box
    right=xs.max()
    edge=ys[xs==right]
    assert right+x<r-1, (box,right+x)
    return int(right+x),float(np.median(edge)+y)

def hip_match(before,after,center):
    x,y=center
    patch=before[y-3:y+4,x-3:x+4].astype(int)
    assert (patch[:,:,3]>=128).sum()>36, center
    _,_,dx,dy=min((np.abs(after[y+dy-3:y+dy+4,x+dx-3:x+dx+4]-patch).sum(),dx*dx+dy*dy,dx,dy)
                  for dx in range(-4,5) for dy in range(-4,5))
    return x+dx,y+dy

def holes(a):
    solid=masked(a)
    enclosed=binary_fill_holes(solid)&~solid
    labs,n=label(enclosed)
    out=[]
    for k in range(1,n+1):
        y,x=np.where(labs==k)
        if y.min()>=180 and y.max()<300:
            out.append([int(len(x)),int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)])
    return out

def compare(a,b):
    return int(np.any(a!=b,axis=2).sum())

def animate(frames,path,zone):
    schedule=TIMING[zone]
    delays=np.diff(np.round(np.arange(9)*schedule['frameMs']/10)*10).astype(int)
    shades=[gray(frames[i]).quantize(colors=255,method=Image.Quantize.MEDIANCUT)
            for i in schedule['frames']]
    shades[0].save(path,save_all=True,append_images=shades[1:],duration=list(delays),
                    loop=0,disposal=2,optimize=False)
    with Image.open(path) as im:
        assert im.size==(320,320) and im.n_frames==8
        for i,ms in enumerate(delays):
            im.seek(i)
            assert im.info['duration']==ms

data={}
for zone in ZONES:
    sources=[]
    masks=[]
    before=[]
    after=[]
    for file,rs in descriptions(zone):
        old=baseline(file)
        with Image.open(ROOT/file) as loaded:
            assert loaded.format=='WEBP'
            assert loaded.size==old.size
            new=loaded.convert('RGBA')
        sources.append((old,new,file,rs))
        before.append([np.array(rect_image(old,r)) for r in rs])
        after.append([np.array(rect_image(new,r)) for r in rs])
    data[zone]={'files':[],'frames':[]}
    for i,base in enumerate(before[0],1):
        art=Painting(Image.fromarray(base))
        if (zone,i) in OPS:
            OPS[zone,i](art)
        want,mask=art.finish()
        # The two fallbacks receive the same repaired pixels as the primary, even for TH.
        mask &= np.any(want!=base,axis=2)
        masks.append(mask)
        for src in after:
            assert np.array_equal(want[mask],src[i-1][mask]),(zone,i)
        result=after[0][i-1]
        assert np.array_equal(want,result),(zone,i)
        b_hip=HIP[zone][i-1]
        a_hip=hip_match(base,result,b_hip)
        b_toes=[toe(base,r) for r in TOES[zone][i-1]]
        a_toes=[toe(result,r) for r in TOES[zone][i-1]]
        toe_rgba_diffs=[]
        for r in TOES[zone][i-1]:
            l,t,rr,b=r
            toe_rgba_diffs.append(compare(base[t:b,l:rr],result[t:b,l:rr]))
        reach=[[round(x-b_hip[0],2),round(y-b_hip[1],2)] for x,y in b_toes]
        reach_after=[[round(x-a_hip[0],2),round(y-a_hip[1],2)] for x,y in a_toes]
        max_delta=max(abs(a-b) for p,q in zip(reach,reach_after) for a,b in zip(p,q))
        assert max_delta<=2 and b_toes==a_toes,(zone,i,b_toes,a_toes)
        rgba_after=[compare(result,v[i-1]) for v in after[1:]]
        rgba_before=[compare(base,v[i-1]) for v in before[1:]]
        assert all(np.array_equal(result[:,:,3],v[i-1][:,:,3]) for v in after[1:])
        if zone != 'th':
            assert rgba_after==[0,0]
        assert after[1][i-1].tobytes()==after[2][i-1].tobytes()
        outside_foot_baseline=np.where(masked(base).any(axis=1))[0][-1]
        current_baseline=np.where(masked(result).any(axis=1))[0][-1]
        assert outside_foot_baseline==current_baseline==319,(zone,i,outside_foot_baseline,current_baseline)
        b_holes,a_holes=holes(base),holes(result)
        y,x=np.where(art.cover)
        box=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)] if x.size else None
        data[zone]['frames'].append(dict(frame=i,box=box,mask_pixels=int(mask.sum()), hip_before=b_hip,
            hip_after=a_hip,toes_before=b_toes,toes_after=a_toes,toe_box_rgba_changes=toe_rgba_diffs,
            reach_before=reach,reach_after=reach_after,max_delta=max_delta,baseline=int(current_baseline),
            rgba_diffs_before=rgba_before,rgba_diffs_after=rgba_after,holes_before=b_holes,holes_after=a_holes))
    for old,new,file,rs in sources:
        delta=np.any(np.asarray(old)!=np.asarray(new),axis=2)
        allowed=np.zeros_like(delta)
        margin=np.zeros_like(delta)
        for i,(sx,sy,w,h,x,y) in enumerate(rs):
            allowed[sy:sy+h,sx:sx+w] |= masks[i][y:y+h,x:x+w]
            box=data[zone]['frames'][i]['box']
            if box:
                l,t,r,b=box
                margin[max(sy,sy+t-y-12):min(sy+h,sy+b-y+12),
                       max(sx,sx+l-x-12):min(sx+w,sx+r-x+12)]=True
        outside_mask=int((delta&~allowed).sum())
        outside_margin=int((delta&~margin).sum())
        assert outside_mask==outside_margin==0,(file,outside_mask,outside_margin)
        base_size=len(subprocess.check_output(['git','show',f'HEAD:{file}'],cwd=ROOT))
        data[zone]['files'].append(dict(path=file,bytes_before=base_size,bytes_after=(ROOT/file).stat().st_size,
            rgba_changed=int(delta.sum()),outside_mask=outside_mask,outside_repair_plus_12=outside_margin))
    for phase,cel in [('before',before[0]),('after',after[0])]:
        frames=[Image.fromarray(a) for a in cel]
        labels=[(f'F{i+1}',f) for i,f in enumerate(frames)]
        grid(labels,f'{zone}-{phase}-contact-320.png')
        grid(labels,f'{zone}-{phase}-chest-to-feet-2x.png',(0,139,320,320))
        animate(frames,OUT/f'{zone}-{phase}-walk-320.gif',zone)
    pairs=[]
    for i,mask in enumerate(masks):
        if mask.any():
            pairs.extend([(f'F{i+1} BEFORE',Image.fromarray(before[0][i])),
                          (f'F{i+1} AFTER',Image.fromarray(after[0][i]))])
    grid(pairs,f'{zone}-repaired-pairs-2x.png',(0,139,320,320))

(OUT/'pixel-checks.json').write_text(json.dumps(data,indent=2))
