from checks import *
import hashlib,sys
old=Path(sys.argv[1])
data=json.loads((OUT/'pixel-checks.json').read_text())
prompts=json.loads((OUT/'prompts.json').read_text())
def schedule(p):
    with Image.open(p) as im:
        assert im.size==(320,320) and im.n_frames==8
        ms=[]
        for n in range(8):
            im.seek(n)
            ms.append(im.info['duration'])
    return ms
def png(rel,shape=None):
    with Image.open(OUT/rel) as im:
        assert im.format=='PNG' and (not shape or im.size==shape),rel
        im.verify()
for key,a in prompts.items():
    png(a['raw'])
    for ref in a['referenced_image_paths']:png(ref,(320,320))
assert len(prompts)==30
total=0
for z,info in data.items():
    gif=schedule(OUT/f'{z}-walk-320.gif')
    assert gif==schedule(old/f'{z}-after-walk-320.gif')
    print(z,'ms',gif)
    png(f'{z}-contact-320.png',(1280,684))
    for f in info['frames']:
        n=f['frame']
        if not f['changed']:continue
        total+=1
        png(f'{z}-F{n}-triptych-2x.png',(1920,390))
        name=z+str(n)
        assert len([k for k,v in prompts.items() if k.startswith(name+'-') and v['used']])==1
        image=np.array(Image.open(OUT/f'final/{name}.png'))
        for threshold in (32,100,128,180):
            ids,ncomp=label(image[:,:,3]>=threshold,np.ones((3,3)))
            for k,count in enumerate(np.bincount(ids.ravel())):
                if k==0 or count>10000:continue
                y,x=np.where(ids==k)
                assert y.min()<=185 or y.max()>=290,(name,k,threshold)
    for file in info['files']:
        path=ROOT/file['path']
        assert path.stat().st_size==file['new']
        print(hashlib.sha256(path.read_bytes()).hexdigest(),file['path'])
assert total==28
print('28 triptychs, 30 raw PNGs, 4 GIFs match TW3c timing, 4 contact sheets, 0 isolated components in repaired legs')
