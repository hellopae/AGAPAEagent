"""Real-Chromium room: frame times, a photo and a short clip of the canvas.
  room-clip.py outdir room:x,y ...      (tarang gets three sample prisoners)
"""
import re,sys,io
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
R=Path('/Users/agapae/agapae-work/.claude-worktrees/town-center')
I=(R/'index.html').read_text()
HTML='<!doctype html><html><head>'+re.search(r'<script type="importmap">.*?</script>',I,re.S)[0]+'</head><body style="margin:0;background:#000"><canvas id="cv" width="1440" height="900" style="width:1440px;height:900px"></canvas></body></html>'
MOUNT="""async([k,x,y,wait])=>{
 const game=await import('./src/game.js'),data=await import('./src/data.js'),art=await import('./src/art.js'),W=await import('./src/room-art-assets.js'),Z=await import('./src/zone-rooms.js'),M=await import('./src/room.js?v=minigame-review-20261011'),F=await import('./src/foreman.js').catch(()=>null);
 window.alive=(window.alive||0)+1;const mine=alive,g=window.G=game.createGame();g.save=()=>true;g.onChange=()=>{};data.syncSceneZone?.('th');art.bindZone(()=>'th');
 g.stations=data.STATIONS.map(def=>({def,slots:[],build:0,fire:0}));window.G=g;
 if(k==='canteen'){g.zoneEvents.th||={};g.zoneEvents.th.frontierBreach='cleared';g.coin=9999;g.food=99;g.hireWorker('cook');g.hireWorker('server');g.hireWorker();const s=data.STATIONS.find(d=>d.k===k);const {zoneWorkers}=await import('./src/workers.js');for(const w of zoneWorkers(g)){w.x=s.x;w.y=s.y;}}
 if(k==='tarang')g.held=[{id:901,sp:7,name:'A'},{id:902,sp:3,name:'B'},{id:903,sp:5,name:'C'}];
 const def=data.STATIONS.find(d=>d.k===k)||{k},wide=W.wideStationRoom?.('th',k)||Z.wideStationRoom?.('th',k);
 const base=k==='canteen'?{...data.ROOM_DEFAULT,souls:[],crew:null,...M.TH_CANTEEN_ROOM}:wide||{...(data.ROOMS[k]||data.ROOM_DEFAULT),...(data.ROOMS[k]?.ui4||{})};
 const bg=Z.roomBackground?.('th',k)||W.roomBackground?.('th',k)||art.roomBackground?.('th',k);
 const room={...base,me:[x,y]};
 const R=M.makeRoom(cv,g,def,room,bg,'',()=>window.alive===mine);window.RM=R;R.st=g.stations.find(s=>s.def.k===k);
 R.start();return [k,bg,!!wide,R.pos()];}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1440,'height':900})
    pg.on('pageerror',lambda e:print('ERR',str(e)[:300]));pg.route('**/index.html*',lambda r:r.fulfill(body=HTML,content_type='text/html'));pg.goto('http://127.0.0.1:8942/index.html?blockout=1')
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True);import base64
    for a in sys.argv[2:]:
        k,xy=a.split(':')[:2];x,y=map(float,xy.split(','))
        pg.evaluate(MOUNT,[k,x,y,0]);pg.wait_for_timeout(2500);pg.screenshot(path=str(out/(k+'.png')))
        ft=pg.evaluate("""()=>new Promise(r=>{const d=[];let l;const f=n=>{if(l)d.push(n-l);l=n;d.length<240?requestAnimationFrame(f):r(d)};requestAnimationFrame(f)})""")
        ft.sort();print(k,'median %.1f p95 %.1f max %.1f late(>20ms) %d/240'%(ft[120],ft[228],ft[-1],sum(v>20 for v in ft)))
        b64=pg.evaluate("""()=>new Promise(r=>{const m=new MediaRecorder(cv.captureStream(30),{mimeType:'video/webm;codecs=vp9',videoBitsPerSecond:9e6}),c=[];m.ondataavailable=e=>c.push(e.data);m.onstop=()=>{const f=new FileReader();f.onload=()=>r(f.result.split(',')[1]);f.readAsDataURL(new Blob(c))};m.start();setTimeout(()=>m.stop(),4000)})""")
        (out/(k+'.webm')).write_bytes(base64.b64decode(b64))
    b.close()
