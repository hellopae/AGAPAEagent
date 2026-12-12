from pack import *
from anim import *
for n in zones:
 frames=[Image.open(f'rgba/{n}-right-F{i}.png') for i in range(1,9)]
 eye={'th':120,'asia':117,'cyberhell':123,'west':120}[zone(n)]
 p=Image.new('RGB',(1280,640))
 for j,f in enumerate(frames):
  im=matte(f)
  labeltext(im,(12,10),'F'+str(j+1),16)
  p.paste(im,(320*(j%4),320*(j//4)))
 p.save(n+'-right-contact-320.png')
 animate(n+'-right-320',frames,False,eye)
 animate(n+'-right-320',frames,True,eye)
 animate(n+'-left-320',[ImageOps.mirror(f) for f in frames],False,eye)
 if n=='th-carry':
  a=Image.new('RGB',(4*344,2*344),'#647281')
  for j,f in enumerate(frames):
   im=f.resize((333,333),1)
   a.paste(im,(j%4*344+5,j//4*344+11),im)
  a.save(n+'-right-scale-1.041.png')
