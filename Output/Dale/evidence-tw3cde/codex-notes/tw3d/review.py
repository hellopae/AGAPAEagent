from fit import *
for z in sys.argv[1:] or ZONES:
    files=sorted((OUT/'final').glob(z+'?.png'))
    if not files:continue
    out=Image.new('RGB',(960,240*((len(files)+2)//3)),'#383b47')
    for j,p in enumerate(files):
        x=40 if z=='th' else 100
        out.paste(gray(read(p).crop((x,182,x+160,302))).resize((320,240),0),(j%3*320,j//3*240))
        ImageDraw.Draw(out).text((j%3*320+5,j//3*240+5),p.stem,fill='white')
    out.save(OUT/(z+'-review.png'))
