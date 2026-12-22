"""Real-Chromium check of a border route on port 8942.
  border-gpu.py photo out.jpg [route]   contact sheet: old | new at SPOTS
  border-gpu.py time route light        light off vs on
  border-gpu.py time [route]            frame times on the real GPU, old vs new, DPR 2
"""
import re,sys,json,io,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
R=Path('/Users/agapae/agapae-work/.claude-worktrees/town-center')
I=(R/'index.html').read_text()
HTML='<!doctype html><html><head>'+re.search(r'<script type="importmap">.*?</script>',I,re.S)[0]+''.join(re.findall(r'<style.*?</style>|<link[^>]*stylesheet[^>]*>',I,re.S))+'<style>#host,#host .dungeon-view{height:100vh!important;max-height:100vh;min-height:0;box-sizing:border-box}#host .dungeon-stage{height:calc(100vh - 2px)!important;min-height:0;max-height:none}</style></head><body style="margin:0"><div id="host" style="position:fixed;inset:0"></div></body></html>'
MOUNT="""async([route,x,y])=>{
 const v=await import('./src/dungeon-view.js'),z=await import('./src/zone-travel.js'),art=await import('./src/art.js');
 const [zone,to]=route.split(':');art.bindZone(()=>zone);await v.prepareDungeonRoute?.(route);
 const g={zone,level:3,hp:10,hpMax:10,mp:20,mpMax:20,bossCleared:{[zone]:true},zoneEvents:{},save(){}};
 z.initializeZoneTravel(g);z.beginDungeon(g,to);const a=g.zoneTravel.active;
 a.cleared=z.dungeonStatus(g).route.checkpoints.map(c=>c.id);a.checkpoint=3;
 a.patrolDefeated=z.dungeonPatrols(route).map(p=>p.id);a.position={x:x/1672,y:y/941};
 g.bossGuides={version:2,zones:{[zone]:{won:true,farewell:true}}};
 window.kill?.();host.innerHTML='';window.kill=v.mountDungeonView(host,g);window.G=g;}"""
SPOTS=json.loads((Path(__file__).parent/'border-spots.json').read_text())
def page(b,q,dpr,w=1440,h=900):
    pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=dpr)
    pg.on('pageerror',lambda e:print('ERR',str(e)[:200]))
    pg.route('**/index.html*',lambda r:r.fulfill(body=HTML,content_type='text/html'));pg.goto('http://127.0.0.1:8942/index.html'+q);return pg
def shots(job):
    q,spots,route=job
    with sync_playwright() as p:
        time.sleep(4*(q[-1]=='1'));b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist']);pg=page(b,q,1,960,600);o=[]
        for s in spots:
            pg.evaluate(MOUNT,[route,*s[1:]]);pg.wait_for_function("document.querySelector('.dungeon-load')?.hidden",timeout=20000);pg.wait_for_timeout(700);o.append(Image.open(io.BytesIO(pg.screenshot(clip=dict(x=240,y=90,width=480,height=300)))).convert('RGB'))
        b.close();return o
if sys.argv[1]=='photo':
    route=sys.argv[3] if len(sys.argv)>3 else 'asia:west';s=SPOTS[route];route=route.split()[0];n=len(s)
    # Two browsers at most: the simple server on 8942 refuses connections beyond that.
    with ThreadPoolExecutor(2) as ex:old,new=ex.map(shots,[(q,s,route) for q in ('?blockout=0','?blockout=1')])
    W,H=480,300;im=Image.new('RGB',(W*4+10,H*((n+1)//2)))
    for i in range(n):
        x=(i%2)*(W*2+10);y=i//2*H
        for j,(t,src) in enumerate((('OLD',old),('NEW',new))):
            im.paste(src[i].resize((W,H),1),(x+j*W,y));ImageDraw.Draw(im).text((x+j*W+6,y+H-16),f'{t} {s[i][0]}',fill='white',stroke_width=2,stroke_fill='black')
    im.save(sys.argv[2],quality=88);print(im.size)
else:
    route=sys.argv[2] if len(sys.argv)>2 else 'asia:west'
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist'])
        for name,x,y,keys in SPOTS[route+' walk']:
            real=route.split()[0]
            for tag,q in ((('dark','?blockout=1&light=0'),('light','?blockout=1')) if 'light' in sys.argv else (('old','?blockout=0'),('new','?blockout=1'))):
                pg=page(b,q,2);pg.evaluate(MOUNT,[real,x,y]);pg.wait_for_function("document.querySelector('.dungeon-load')?.hidden",timeout=20000);pg.wait_for_timeout(1500)
                for kk in keys:pg.keyboard.down(kk)
                r=pg.evaluate("""()=>new Promise(d=>{const o=[];let l=performance.now();const f=n=>{o.push(n-l);l=n;if(o.length<240)requestAnimationFrame(f);else{const s=o.slice(10).sort((a,b)=>a-b);d({frame:+s[s.length>>1].toFixed(1),dropped:s.filter(v=>v>25).length,of:s.length,max:+s.at(-1).toFixed(0),at:[G.zoneTravel.active.position.x*1672|0,G.zoneTravel.active.position.y*941|0]})}};requestAnimationFrame(f)})""")
                print(name,tag,json.dumps(r),flush=True);pg.close()
        b.close()
