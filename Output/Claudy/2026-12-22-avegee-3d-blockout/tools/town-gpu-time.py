import json,sys
# usage: town-gpu-time.py [zone]   (th / asia / west)
from playwright.sync_api import sync_playwright
import re
from pathlib import Path
Z=sys.argv[1] if len(sys.argv)>1 else 'asia'
R=Path('/Users/agapae/agapae-work/.claude-worktrees/town-center')
def html(r):
    head=re.search(r'<script type="importmap">.*?</script>',(R/'index.html').read_text(),re.S)[0]
    r.fulfill(body='<!doctype html><html>'+head+'<body style="margin:0"><canvas id="cv" style="width:100vw;height:100vh;display:block"></canvas></body></html>',content_type='text/html')
SPOTS={'asia':((2,'lava',[620,420]),(2,'centre',[1916,600]),(2,'east',[3250,420])),'west':((2,'centre',[1916,900]),(2,'west',[620,640]),(2,'east',[3250,560])),'cyberhell':((2,'court',[1860,700]),(2,'bridge',[1925,1200]),(2,'gate',[1860,1560]),(2,'west',[880,640]),(2,'east',[3220,1560]))}
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist'])
    for dpr,name,XY in SPOTS.get(Z,SPOTS['asia']):
      for tag,q in (('old',''),('new','?blockout=1')):
        pg=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=dpr);pg.on('pageerror',lambda e:print('ERR',e));pg.route('**/index.html*',html);pg.goto('http://127.0.0.1:8942/index.html'+q)
        r=pg.evaluate("""async([X,Y0])=>{
 const game=await import('./src/game.js'),data=await import('./src/data.js'),art=await import('./src/art.js'),scene=await import('./src/scene.js'),w=await import('./src/walk.js?v=k1d'),F=await import('./src/route-blockout/town-floor.js'),terrain=await import('./src/town-terrain.js?v=k1d');
 const g=game.createGame();g.zone='ZONE';await F.prepareTown('ZONE',true);g.save=()=>true;g.onChange=()=>{};data.syncSceneZone('ZONE');w.resetWalk();art.bindZone(()=>g.zone);
 g.stations=data.STATIONS.map(def=>({def,slots:[],build:0,fire:0}));g.paused=true;
 const cx=cv.getContext('2d'),W=1440,H=900,z=1.6;
 const at=(x,y,t)=>{scene.setMapViewport(cv,{width:W,height:H,sx:z,sy:z,tx:W/2-x*z,ty:H/2-y*z});Object.assign(g.player,{x,y,face:1,tx:null,ty:null});scene.render(cx,g,t,null,null)};
 for(let i=0;i<70;i++){at(X,Y0+i*14,i*16);await new Promise(r=>setTimeout(r,40));}
 g.syncBlocks(true);for(let i=0;i<20;i++){at(X,Y0,i*16);await new Promise(r=>setTimeout(r,40));}
 const out=[],js=[];let last=performance.now(),i=0;
 await new Promise(done=>{const f=n=>{out.push(n-last);last=n;const a=performance.now();at(X,Y0+i*3.4,n);js.push(performance.now()-a);if(++i<300)requestAnimationFrame(f);else done()};requestAnimationFrame(f)});
 const s=a=>a.slice(10).sort((x,y)=>x-y),d=s(out),j=s(js),m=d[d.length>>1];
 return {frame:+m.toFixed(1),dropped:d.filter(v=>v>25).length,of:d.length,max:+d.at(-1).toFixed(0),js50:+j[j.length>>1].toFixed(2),js95:+j[j.length*.95|0].toFixed(2),mode:terrain.townTerrainViewStats().mode,on:!!F.townFor('ZONE')}}""".replace('ZONE',Z),XY)
        print(name,'dpr',dpr,tag,json.dumps(r),flush=True)
        pg.close()
    b.close()
