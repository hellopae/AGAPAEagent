from check import *
Path('frames').mkdir(exist_ok=True)
allims=[]
for z in zones[:2]:
 ims=[]
 for i in range(1,9):
  key=next(k for k in params if k.startswith(z+str(i)))
  a,m=render(key)
  a.save(f'frames/{z}{i}.png')
  Image.fromarray(np.uint8(m*255)).save(f'mask/{z}{i}.png')
  ims.append(a)
 sheet(ims,4).save(z+'new.png')
 allims+=ims
sheet([a.crop((0,140,320,320)) for a in allims],4).save('all.png')
