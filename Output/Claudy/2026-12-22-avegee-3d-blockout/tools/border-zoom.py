import sys,io
out=sys.argv[1];light=sys.argv[2];jobs=[a.split(',') for a in sys.argv[3:]]
sys.argv=['x','none'];exec(open("/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-22-avegee-3d-blockout/tools/border-gpu.py").read().split("if sys.argv[1]=='photo'")[0].replace('Path(__file__).parent',"Path('/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-22-avegee-3d-blockout/tools')"))
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist']);ims=[]
    pg=page(b,'?blockout=1'+light,2,1440,900)
    for r,x,y in jobs:
        pg.evaluate(MOUNT,[r,float(x),float(y)]);pg.wait_for_function("document.querySelector('.dungeon-load')?.hidden",timeout=20000);pg.wait_for_timeout(3500)
        print(r,x,y,pg.evaluate("[G.zoneTravel.active.position.x*1672,G.zoneTravel.active.position.y*941]"))
        ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    b.close();full=ims[:];ims=[m.resize((960,600),1) for m in ims]
for i,m in enumerate(full):m.save(out+str(i)+'.png')
o=Image.new('RGB',(1930,610*((len(ims)+1)//2)))
for i,m in enumerate(ims):o.paste(m,(i%2*970,i//2*610))
o.save(out,quality=90)
