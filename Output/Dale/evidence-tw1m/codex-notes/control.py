from PIL import Image
from pathlib import Path
for p in Path('rgba').glob('*.png'):
 im=Image.open(p)
 im.save('control/'+p.stem+'.webp',lossless=True,exact=True,method=0)
