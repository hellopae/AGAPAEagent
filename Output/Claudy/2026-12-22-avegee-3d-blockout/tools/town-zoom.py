import re,sys,io
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
R=Path(sys.argv[1]);PORT=sys.argv[2];out=sys.argv[3];jobs=[a.split(':') for a in sys.argv[4:]]
def html(r):
    head=re.search(r'<script type="importmap">.*?</script>',(R/'index.html').read_text(),re.S)[0]
    r.fulfill(body='<!doctype html><html>'+head+'<body style="margin:0"><canvas id="cv" width=1440 height=900 style="width:100vw;height:100vh;display:block"></canvas></body></html>',content_type='text/html')
ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist'])
    for zone,xy in jobs:
        X,Y=map(float,xy.split(','))
        pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:print('ERR',str(e)[:200]));pg.route('**/index.html*',html);pg.goto('http://127.0.0.1:'+PORT+'/index.html?blockout=1')
        pg.evaluate("""async([zone,X,Y])=>{
 const game=await import('./src/game.js'),data=await import('./src/data.js'),art=await import('./src/art.js'),scene=await import('./src/scene.js'),w=await import('./src/walk.js?v=k1d'),F=await import('./src/route-blockout/town-floor.js');
 const g=game.createGame();g.zone=zone;await F.prepareTown(zone,true);g.save=()=>true;g.onChange=()=>{};data.syncSceneZone(zone);w.resetWalk();art.bindZone(()=>g.zone);
 g.stations=data.STATIONS.map(def=>({def,slots:[],build:0,fire:0}));g.paused=true;g.syncBlocks(true);
 [X,Y]=w.nearestWalk(X,Y);   // never photograph a spot the player cannot stand on
 const cx=cv.getContext('2d'),W=1440,H=900,z=1.6;
 for(let i=0;i<90;i++){scene.setMapViewport(cv,{width:W,height:H,sx:z,sy:z,tx:W/2-X*z,ty:H/2-Y*z});Object.assign(g.player,{x:X,y:Y,face:1,tx:null,ty:null});scene.render(cx,g,i*16,null,null);await new Promise(r=>setTimeout(r,30));}}""",[zone,X,Y])
        ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'));pg.close()
    b.close()
o=Image.new('RGB',(1800,564*((len(ims)+1)//2)))
for i,m in enumerate(ims):o.paste(m.resize((900,562)),(i%2*900,i//2*564))
o.save(out,quality=88)
