from atlas import *
from PIL import ImageSequence, ImageFont
import time
Path('compare').mkdir(exist_ok=True)
def title(im,labels):
 out=Image.new('RGB',(im.width,im.height+38),'#202736')
 out.paste(im,(0,38))
 draw=ImageDraw.Draw(out)
 for i,s in enumerate(labels):draw.text(((i+.5)*im.width/len(labels),19),s,anchor='mm',font=ImageFont.load_default(19),fill='#ffdb9b')
 return out
allims=[]
dur=[90,90,80,90,90,90,80,90]
for z in zones:
 a=Image.open(root/reg[z]['walkSrc']).convert('RGBA')
 ims=[frame(a,r) for r in reg[z]['walk']]
 allims+=ims
 if z not in zones[:2]:continue
 title(sheet(ims,8),[f'{z.upper()}   F{i}' for i in range(1,9)]).save(f'{z}-contact.png')
 sheet(ims,4).save(f'{z}-contact-4x2.png')
 for i,im in enumerate(ims,1):
  row=sheet([src.crop((0,128,320,320)) for src in [ref(z,i),im,ref('asia',i)]],3).resize((1920,384),0)
  title(row,[f'{z.upper()} F{i}   /   TW3d',f'{z.upper()} F{i}   /   TW3e',f'ASIA F{i}   /   reference']).save(f'compare/{z}-F{i}.png')
 frames=[sheet([im],1) for im in ims]
 frames[0].save(z+'-walk.gif',append_images=frames[1:],save_all=True,loop=0,duration=dur,optimize=False,disposal=2)
title(sheet(allims,8),[f'F{i}' for i in range(1,9)]).save('four-zones.png')
# Play two cycles using the decoded GIF delays, sampling both rows.
play=[Image.open(z+'-walk.gif') for z in zones[:2]]
samples=[]
for loop in range(2):
 for i in range(8):
  for j,g in enumerate(play):
   g.seek(i)
   assert g.n_frames==8 and g.size==(320,320) and g.info['duration']==dur[i]
   im=g.convert('RGB')
   err=np.abs(np.array(im,int)-np.array(sheet([allims[8*j+i]],1),int)).mean()
   assert err<4
   if loop==0:samples.append(im)
  time.sleep(dur[i]/1000)
sheet([im.crop((0,185,320,320)) for im in samples[::2]+samples[1::2]],4).save('gif-decoded.png')
print('2 loops, 8 frames each, duration',sum(dur))
