from atlas import *
import sys
def pack(z):
 for f,rs in pages(z):
  im=base(f)
  for i,(sx,sy,w,h,x,y) in enumerate(rs,1):
   box=(x,y,x+w,y+h)
   pic=Image.open(f'frames/{z}{i}.png').crop(box)
   m=Image.open(f'mask/{z}{i}.png').crop(box).point(lambda v:255 if v else 0)
   im.paste(pic,(sx,sy),m)
  # Preserve even the hidden RGB in transparent pixels
  stream=io.BytesIO()
  im.save(stream,format='WEBP',lossless=True,quality=100,method=6,exact=True)
  decoded=Image.open(io.BytesIO(stream.getvalue())).convert('RGBA')
  assert np.array_equal(np.array(decoded),np.array(im)),f
  print(f,len(stream.getvalue()),flush=True)
  (root/f).write_bytes(stream.getvalue())
if __name__=='__main__':pack(sys.argv[1])
