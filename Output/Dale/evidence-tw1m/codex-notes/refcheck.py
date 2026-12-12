from source import *
from anim import labeltext
for z in order:
 out=Image.new('RGB',(3*320,3*250),'#243344')
 for i,t in enumerate(types):
  n=z+'-'+t
  for j,(key,src) in enumerate([('WALK F1',walk(z,1)),('CARRY V1',old(n)),('TW1m F1',Image.open(f'rgba/{n}-right-F1.png'))]):
   p=matte(src).crop((0,44,320,266))
   labeltext(out,(320*j+10,250*i+6),n.upper()+'    /    '+key)
   out.paste(p,(j*320,i*250+28))
 out.save(z+'-references.png')
