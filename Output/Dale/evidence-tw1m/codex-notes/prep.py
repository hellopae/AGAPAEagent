from source import *
for z in order:
 ns=[n for n in fresh if n.startswith(z)]
 a=Image.new('RGB',(320*len(ns),320))
 for i,n in enumerate(ns):
  a.paste(matte(walk(z,1)),(320*i,0))
  matte(old(n)).save('inputs/'+n+'.png')
 a.save('inputs/'+z+'.png')
