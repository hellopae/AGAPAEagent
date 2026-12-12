from checks import *
from io import BytesIO
p=descriptions('th')[0][0]
a=Image.open(ROOT/p).convert('RGBA')
for q in [95,100]:
    buf=BytesIO()
    a.save(buf,format='WEBP',quality=q,method=6,exact=True)
    b=Image.open(buf).convert('RGBA')
    print(q,len(buf.getvalue()),compare(np.asarray(a),np.asarray(b)),compare(np.asarray(a)[:100],np.asarray(b)[:100]))
