import re,io,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
R=Path('/Users/agapae/agapae-work/.claude-worktrees/town-center');I=(R/'index.html').read_text()
HTML='<!doctype html><html><head>'+re.search(r'<script type="importmap">.*?</script>',I,re.S)[0]+'</head><body style="margin:0;background:#000"><canvas id="cv" width="1440" height="900"></canvas></body></html>'
JS="""async()=>{
 const game=await import('./src/game.js'),D=await import('./src/data.js'),art=await import('./src/art.js'),M=await import('./src/room.js?v=minigame-review-20261011'),W=await import('./src/workers.js'),C=await import('./src/canteen.js'),K=await import('./src/canteen-room-motion.js'),K2=await import('./src/walk.js?v=k1d'),F=await import('./src/route-blockout/town-floor.js');
 await F.prepareTown?.('th');D.syncSceneZone('th');K2.resetWalk();art.bindZone(()=>'th');
 const g=window.G=game.createGame();g.save=()=>true;g.onChange=()=>{};g.coin=10000;g.food=60;g.paused=false;g.level=5;g.mobs=[];g.zoneEvents.th={frontierBreach:'cleared'};
 const def=D.STATIONS.find(s=>s.k==='canteen'),st={def,slots:[]};g.stations.push(st);const at=C.canteenPoint(g);
 g.hire('dam');const cook=g.hireWorker('cook');[cook.x,cook.y]=at;
 for(const [i,k] of ['taan','dam'].entries()){const r=g.crewOf(k);[r.x,r.y]=K2.nearestWalk(at[0]+50+i*45,at[1]+560);r.hunger=i*60;}
 let ms=0;const sim=to=>{while(ms<to){if(ms===9600){g.hireWorker('serve');g.hireWorker('serve');}if(ms%480===0)W.stepWorkers(g);C.stepCanteen(g,16);W.advanceWorkers(g,16);ms+=16;}};
 sim(15600);
 const R=M.makeRoom(cv,g,def,{...D.ROOM_DEFAULT,crew:null,souls:[],...M.TH_CANTEEN_ROOM},'img/food-art/interior-th.webp','',()=>true);R.st=st;R.start();
 await new Promise(r=>setTimeout(r,2500));
 const t0=performance.now();window.jumps=0;window.frames=0;window.long=0;let last=new Map(),lt=t0;
 const f=n=>{sim(15600+n-t0);frames++;if(n-lt>25)long++;const now=new Map();for(const a of K.canteenRoomFrame(g).actors){const p=[a.point[0]*832,a.point[1]*468];now.set(a.worker.id,p);const q=last.get(a.worker.id);if(q&&Math.hypot(p[0]-q[0],p[1]-q[1])>2.2*Math.max(1,(n-lt)/16)+2.2)jumps++;if(!q&&p[1]<460&&last.size!==undefined&&frames>2)window.pop=(window.pop||0)+1;}last=now;lt=n;requestAnimationFrame(f)};requestAnimationFrame(f);return Object.keys(g.workerState.workers).length}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1440,'height':900})
    pg.on('pageerror',lambda e:print('ERR',str(e)[:300]));pg.route('**/index.html*',lambda r:r.fulfill(body=HTML,content_type='text/html'));pg.goto('http://127.0.0.1:8942/index.html?blockout=1')
    print(pg.evaluate(JS));ims=[]
    for i in range(6):pg.wait_for_timeout(700);ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    pg.wait_for_timeout(9000);print(pg.evaluate("({jumps,frames,long,pop:window.pop||0})"));b.close()
o=Image.new('RGB',(960*2,600*3))
for i,im in enumerate(ims):o.paste(im.resize((960,600),1),(i%2*960,i//2*600))
o.save('/private/tmp/claude-501/s/017365254704/scratchpad/z2/live.jpg',quality=88)
