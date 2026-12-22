"""Real-Chromium close-ups around Yama in zone 1 rooms (DPR 2, 260x260 css px).
  room-zoom.py <worktree> <port> out.jpg room:x,y ...
  ROOMZONE=asia  another zone · ROOMQ="&light=0"  extra switches
"""
import os,re,sys,io
ROOT,PORT=sys.argv[1:3];sys.argv[1:3]=[]
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
R=Path(ROOT)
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
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=2)
    pg.on('pageerror',lambda e:print('ERR',str(e)[:300]));pg.route('**/index.html*',lambda r:r.fulfill(body=HTML,content_type='text/html'));pg.goto('http://127.0.0.1:'+PORT+'/index.html?blockout=1'+os.environ.get('ROOMQ',''))
    ims=[]
    for a in sys.argv[2:]:
        k,xy=a.split(':')[:2];x,y=map(float,xy.split(','))
        r=pg.evaluate(MOUNT,[k,x,y,0]);pg.wait_for_timeout(1500);im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
        u,v=pg.evaluate("()=>{const p=RM.pos(),a=RM.anchor(...(Array.isArray(p)?p:[p.x,p.y]));return a}")
        X,Y=int(u/100*2880),int(v/100*1800)-90;X=max(260,min(2620,X));Y=max(260,min(1540,Y));im=im.crop((X-260,Y-260,X+260,Y+260))
        ImageDraw.Draw(im).text((8,8),a+' '+str(r[3])[:60],fill='white');ims.append(im)
    b.close()
n=len(ims);c=min(4,n);o=Image.new('RGB',(520*c,520*((n+c-1)//c)))
for i,im in enumerate(ims):o.paste(im,(i%c*520,i//c*520))
o.save(sys.argv[1],quality=90);print(o.size)
