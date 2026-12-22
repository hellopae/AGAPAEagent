"""Real-Chromium photos of zone 1 rooms on port 8942.
  room-gpu.py out.jpg room:x,y[:crew] ...        (x,y = 0-1 of the room picture, where Yama stands)
  ROOMZONE=asia  another zone · ROOMQ="&light=0"  extra switches
"""
import os,re,sys,io
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
R=Path('/Users/agapae/agapae-work/.claude-worktrees/town-center')
I=(R/'index.html').read_text()
HTML='<!doctype html><html><head>'+re.search(r'<script type="importmap">.*?</script>',I,re.S)[0]+'</head><body style="margin:0;background:#000"><canvas id="cv" width="1440" height="900" style="width:1440px;height:900px"></canvas></body></html>'
MOUNT="""async([k,x,y,wait])=>{
 const game=await import('./src/game.js'),data=await import('./src/data.js'),art=await import('./src/art.js'),W=await import('./src/room-art-assets.js'),Z=await import('./src/zone-rooms.js'),M=await import('./src/room.js?v=minigame-review-20261011'),F=await import('./src/foreman.js').catch(()=>null);
 window.alive=(window.alive||0)+1;const mine=alive,g=window.G=game.createGame();g.zone='@Z';g.save=()=>true;g.onChange=()=>{};data.syncSceneZone?.('@Z');art.bindZone(()=>'@Z');
 g.stations=data.STATIONS.map(def=>({def,slots:[],build:0,fire:0}));window.G=g;
 if(k==='canteen'){g.zoneEvents.th||={};g.zoneEvents.th.frontierBreach='cleared';g.coin=9999;g.food=99;g.hireWorker('cook');g.hireWorker('server');g.hireWorker();const s=data.STATIONS.find(d=>d.k===k);const {zoneWorkers}=await import('./src/workers.js');for(const w of zoneWorkers(g)){w.x=s.x;w.y=s.y;}}
 const def=data.STATIONS.find(d=>d.k===k)||{k},wide=W.wideStationRoom?.('@Z',k)||Z.wideStationRoom?.('@Z',k);
 const base=k==='canteen'?{...data.ROOM_DEFAULT,souls:[],crew:null,...M.TH_CANTEEN_ROOM}:wide||{...(data.ROOMS[k]||data.ROOM_DEFAULT),...(data.ROOMS[k]?.ui4||{})};
 const bg=Z.roomBackground?.('@Z',k)||W.roomBackground?.('@Z',k)||art.roomBackground?.('@Z',k);
 const room={...base,me:[x,y]};
 const R=M.makeRoom(cv,g,def,room,bg,'',()=>window.alive===mine);window.RM=R;R.st=g.stations.find(s=>s.def.k===k);
 R.start();return [k,bg,!!wide,R.pos()];}""".replace("@Z",os.environ.get("ROOMZONE","th"))
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1440,'height':900})
    pg.on('pageerror',lambda e:print('ERR',str(e)[:300]));pg.route('**/index.html*',lambda r:r.fulfill(body=HTML,content_type='text/html'));pg.goto('http://127.0.0.1:8942/index.html?blockout=1'+os.environ.get('ROOMQ',''))
    ims=[]
    for a in sys.argv[2:]:
        k,xy=a.split(':')[:2];x,y=map(float,xy.split(','))
        print(pg.evaluate(MOUNT,[k,x,y,0]));pg.wait_for_timeout(1800);im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');ImageDraw.Draw(im).text((10,10),a,fill='white');ims.append(im)
    b.close()
n=len(ims);c=1 if n==1 else 2;o=Image.new('RGB',(1440*c,900*((n+c-1)//c)))
for i,im in enumerate(ims):o.paste(im,(i%c*1440,i//c*900))
o.save(sys.argv[1],quality=88);print(o.size)
