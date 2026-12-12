from source import *
from PIL import ImageFont
def font(s): return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',s)
def oriented(a,side):
    return a if side=='right' else np.ascontiguousarray(a[:,::-1])
def labeltext(a,xy,t,size=14,c='#EDF2F4'):
    ImageDraw.Draw(a).text(xy,t,font=font(size),fill=c)
def animate(name,frames,guide,eye):
    rgb=[matte(f) for f in frames]
    if guide:
        for f in rgb:
            ImageDraw.Draw(f,'RGBA').line((0,eye,319,eye),fill=(248,247,210,67))
    allframes=Image.new('RGB',(1280,640))
    for i,f in enumerate(rgb): allframes.paste(f,(i%4*320,i//4*320))
    pal=allframes.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=0)
    seq=[f.quantize(palette=pal,dither=0) for f in rgb]*5
    delays=[10*(round((i+1)*8.8)-round(i*8.8)) for i in range(40)]
    seq[0].save(name+('-guide' if guide else '')+'.gif',save_all=True,append_images=seq[1:],optimize=False,loop=0,duration=delays,disposal=1)
