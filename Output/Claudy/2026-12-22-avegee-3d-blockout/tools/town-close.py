"""Close pictures of Yama in a town, many spots on one page load.
town-close.py <worktree> <port> out.jpg <zone> [query=?blockout=1] x,y x,y ..."""
import re,sys,io
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageEnhance
a=sys.argv[1:];q='?blockout=1'
if a[4].startswith('?'):q=a.pop(4)
R=Path(a[0]);PORT,out,zone=a[1:4];spots=[tuple(map(float,s.split(','))) for s in a[4:]]
def html(r):
    head=re.search(r'<script type="importmap">.*?</script>',(R/'index.html').read_text(),re.S)[0]
    r.fulfill(body='<!doctype html><html>'+head+'<body style="margin:0"><canvas id="cv" width=900 height=640 style="width:100vw;height:100vh;display:block"></canvas></body></html>',content_type='text/html')
ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':900,'height':640});pg.on('pageerror',lambda e:print('ERR',str(e)[:200]));pg.route('**/index.html*',html);pg.goto(f'http://127.0.0.1:{PORT}/index.html'+q)
    pg.evaluate("""async zone=>{
 const game=await import('./src/game.js'),data=await import('./src/data.js'),art=await import('./src/art.js'),scene=await import('./src/scene.js'),w=await import('./src/walk.js?v=k1d'),F=await import('./src/route-blockout/town-floor.js');
 const g=game.createGame();g.zone=zone;await F.prepareTown(zone,true);g.save=()=>true;g.onChange=()=>{};data.syncSceneZone(zone);w.resetWalk();art.bindZone(()=>g.zone);
 g.stations=data.STATIONS.map(def=>({def,slots:[],build:0,fire:0}));g.paused=true;g.syncBlocks(true);let k=0;
 window.shot=async(X,Y,n)=>{[X,Y]=w.nearestWalk(X,Y);const cx=cv.getContext('2d'),W=900,H=640,z=3.4;
  for(let i=0;i<n;i++){scene.setMapViewport(cv,{width:W,height:H,sx:z,sy:z,tx:W/2-X*z,ty:H/2+70-Y*z});Object.assign(g.player,{x:X,y:Y,face:1,tx:null,ty:null});scene.render(cx,g,(k++)*16,null,null);await new Promise(r=>setTimeout(r,16));}
  return [Math.round(X),Math.round(Y)];}}""",zone)
    for i,(x,y) in enumerate(spots):
        at=pg.evaluate('([x,y,n])=>shot(x,y,n)',[x,y,120 if i==0 else 30])
        m=ImageEnhance.Brightness(Image.open(io.BytesIO(pg.screenshot())).convert('RGB')).enhance(1.6).resize((600,427))
        ImageDraw.Draw(m).text((6,6),f'{x:.0f},{y:.0f} -> {at[0]},{at[1]}',fill=(255,255,0));ims.append(m)
    b.close()
o=Image.new('RGB',(1800,429*((len(ims)+2)//3)))
for i,m in enumerate(ims):o.paste(m,(i%3*600,i//3*429))
o.save(out,quality=88)
