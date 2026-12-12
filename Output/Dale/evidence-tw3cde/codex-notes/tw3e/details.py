from check import *
import sys
for z in zones[:2]:
 ims=[]
 for key in params:
  if not key.startswith(z) or (sys.argv[1:] and key.split('-')[0] not in sys.argv[1:]):continue
  x=70 if z=='th' else 120
  a,m=render(key)
  im=sheet([a.crop((x,200,x+140,270))],1).resize((560,280),0)
  d=ImageDraw.Draw(im,'RGBA')
  for j in range(0,560,40):
   d.line((j,0,j,280),(0,255,255,80));d.text((j,0),str(j//4+x),'white')
  for j in range(0,280,40):
   d.line((0,j,560,j),(0,255,255,80));d.text((0,j),str(j//4+200),'white')
  d.text((510,255),key,'white')
  ims.append(im)
 if ims:sheet(ims,2).save(z+'detail.png')
