from evidence import *
for z in ZONES:
    p,rs=descriptions(z)[0]
    a=baseline(p)
    frames=[rect_image(a,r) for r in rs]
    for i,f in enumerate(frames,1): f.save(OUT/f'input/{z}{i}.png')
    grid([(f'F{i+1}',f) for i,f in enumerate(frames)],f'{z}-inspect.png',(40 if z=='th' else 90,170,247 if z=='th' else 303,320))
