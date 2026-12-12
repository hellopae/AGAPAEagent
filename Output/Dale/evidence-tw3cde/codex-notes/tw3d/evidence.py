from pathlib import Path
import json
import subprocess

import numpy as np
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
RECTS = json.loads((OUT / 'rects.json').read_text())
ZONES = ['th', 'asia', 'west', 'cyberhell']

def baseline(path):
    import io
    return Image.open(io.BytesIO(subprocess.check_output(['git', 'show', f'7acc46bc:{path}'], cwd=ROOT))).convert('RGBA')

def rect_image(atlas, rect):
    sx, sy, w, h, x, y = rect
    cel = Image.new('RGBA', (320, 320))
    cel.paste(atlas.crop((sx, sy, sx+w, sy+h)), (x, y))
    return cel

def descriptions(zone):
    atlas, rects, rig, rig_rects = RECTS[zone]
    return [(atlas, rects), (f'img/workers/worker-{zone}-sheet-v2.webp',
        [[i%4*320, (1 if i<4 else 12)*320, 320, 320, 0, 0] for i in range(8)]),
        (rig, rig_rects)]

def gray(im):
    out = Image.new('RGB', im.size, '#434750')
    out.paste(im, mask=im.getchannel('A'))
    return out

def grid(frames, name, crop=None, guides=False):
    x0, y0, x1, y1 = crop or (0,0,320,320)
    factor = 2 if crop else 1
    w, h = (x1-x0)*factor, (y1-y0)*factor
    cols = 4
    out = Image.new('RGB', (cols*w, ((len(frames)+cols-1)//cols)*(h+22)), '#282a30')
    draw = ImageDraw.Draw(out)
    for j, (label, frame) in enumerate(frames):
        x, y = j%cols*w, j//cols*(h+22)
        out.paste(gray(frame.crop((x0,y0,x1,y1))).resize((w,h),Image.Resampling.NEAREST),(x,y+22))
        draw.text((x+5,y+4),label, fill='white')
        if guides:
            for iy in range(y0+10,y1,10):
                yline=y+22+(iy-y0)*2
                draw.line((x,yline,x+9,yline), fill='white')
                draw.text((x+1,yline+1),str(iy),fill='white')
            for ix in range(x0+10,x1,10):
                xline=x+(ix-x0)*2
                draw.line((xline,y+22,xline,y+29),fill='white')
                draw.text((xline,y+30),str(ix),fill='white')
    out.save(OUT / name)

if __name__ == '__main__':
    for zone in ZONES:
        paths = descriptions(zone)
        src, rects = paths[0]
        frames = [rect_image(baseline(src),r) for r in rects]
        grid([(f'F{i+1}',f) for i,f in enumerate(frames)],f'{zone}-before-contact-320.png')
        grid([(f'F{i+1}',f) for i,f in enumerate(frames)],f'{zone}-before-chest-to-feet-2x.png',
             (62,139,297,320))
        grid([(f'F{i+1}',f) for i,f in enumerate(frames[:4])],f'{zone}-grid-1.png',(90,177,265,292),True)
        grid([(f'F{i+5}',f) for i,f in enumerate(frames[4:])],f'{zone}-grid-2.png',(90,177,265,292),True)
        for other, rs in paths[1:]:
            otherim = baseline(other)
            diffs = [(int(np.any(np.asarray(f) != np.asarray(b), axis=-1).sum()),
                      int((np.asarray(f)[:,:,3] != np.asarray(b)[:,:,3]).sum()))
                     for f,b in zip(frames,[rect_image(otherim,r) for r in rs])]
            print(zone, other, diffs)
