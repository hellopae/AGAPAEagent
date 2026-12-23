"""Real-Chromium pictures/timing of a frontier courtyard on 8942.
  court-gpu.py zone photo out.jpg '[["name","?blockout=1",{lighting overrides}],...]' '[[x,y],...]'
  court-gpu.py zone time '["?blockout=1&light=0","?blockout=1"]' '[[x,y],...]'
"""
import sys,json,io,re
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
I=Path('/Users/agapae/agapae-work/.claude-worktrees/town-center/index.html').read_text()
CSS=Path('/Users/agapae/agapae-work/.claude-worktrees/town-center/src/dungeon-view.css').read_text()
HTML='<!doctype html><html><head>'+re.search(r'<script type="importmap">.*?</script>',I,re.S)[0]+'<style>'+CSS+'body{margin:0;background:#000}#cv{width:100vw;height:100vh;display:block}</style></head><body><canvas id="cv"></canvas></body></html>'
MOUNT="""async([zone,x,y,over])=>{
 const nav=await import('./src/frontier-navigation.js');await nav.prepareCourtyard?.(zone);
 if(over&&Object.keys(over).length){const m=await import('./src/route-blockout/courtyard-'+zone+'-baked.js');const c=Object.values(m).find(v=>v?.lighting)||m;const l=c.lighting;
  for(const [k,v] of Object.entries(over)){if(k==='pool'){l.pools=l.pools.map(([rgb,a])=>[rgb,a.map(p=>[p[0],p[1],p[2],p[3],p[4]*(v[rgb]??v.all)])])}else l[k]=v}}
 const {createGame}=await import('./src/game.js');const g=createGame();g.zone=zone;g.save=()=>true;g.onChange=()=>{};g.bossCleared[zone]=true;
 (await import('./src/zone-travel.js')).initializeZoneTravel(g);
 const {makeFrontierWalk,frontierSession,clearFrontierSession}=await import('./src/frontier.js');
 clearFrontierSession();Object.assign(frontierSession(zone).player,{x:x/1672,y:y/941});
 window.walk=makeFrontierWalk(cv,g,{kinds:[],wave:1,alive:()=>true});
 walk.start();}"""
FR="""()=>new Promise(d=>{const o=[];let l=performance.now();const f=n=>{o.push(n-l);l=n;if(o.length<170)requestAnimationFrame(f);else{const s=o.slice(10);d(s.filter(v=>v>25).length)}};requestAnimationFrame(f)})"""
zone,mode=sys.argv[1:3]
def page(b,q,dpr=1):
    pg=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=dpr);pg.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    pg.route('**/index.html*',lambda r:r.fulfill(body=HTML,content_type='text/html'));pg.goto('http://127.0.0.1:8942/index.html'+q);return pg
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist'])
    if mode=='photo':
        vs,sp=json.loads(sys.argv[4]),json.loads(sys.argv[5]);im=Image.new('RGB',(960*len(sp),600*len(vs)))
        for j,(n,q,o) in enumerate(vs):
            for i,(x,y) in enumerate(sp):
                pg=page(b,q);pg.evaluate(MOUNT,[zone,x,y,o]);pg.wait_for_timeout(1500)
                s=Image.open(io.BytesIO(pg.screenshot())).convert('RGB').resize((960,600),1);ImageDraw.Draw(s).text((8,580),f'{n} {x},{y}',fill='white',stroke_width=2,stroke_fill='black');im.paste(s,(960*i,600*j));pg.close()
        im.save(sys.argv[3],quality=88)
    else:
        qs,sp=json.loads(sys.argv[3]),json.loads(sys.argv[4])
        for x,y in sp:
            for q in qs+qs[::-1]:
                pg=page(b,q,2);pg.evaluate(MOUNT,[zone,x,y,{}]);pg.wait_for_timeout(1200);pg.keyboard.down('ArrowRight');print((x,y),q,pg.evaluate(FR),'/160',flush=True);pg.close()
    b.close()
