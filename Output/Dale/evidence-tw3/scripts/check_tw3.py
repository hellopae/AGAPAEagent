import importlib.util, io, json, os, sys, collections
os.environ['BASE'] = 'http://127.0.0.1:8942/index.html'
HERE = '/Users/agapae/agapae-work/AVEGEE/scripts'
spec = importlib.util.spec_from_file_location('n1', os.path.join(HERE, 'n1-walk-check.py'))
n1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n1)
e12 = n1.e12; q5 = n1.q5
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ZONES = sys.argv[2].split(',') if len(sys.argv) > 2 else ['th', 'asia', 'west', 'cyberhell']
SPY = """
window.__draws=[];window.__rec=false;window.__cur=null;window.__alpha={};
const _o=CanvasRenderingContext2D.prototype.drawImage;
const _sc=document.createElement('canvas');
CanvasRenderingContext2D.prototype.drawImage=function(im,...a){
  if(window.__rec&&window.__cur&&a.length===8&&im&&im.src&&(/worker/.test(im.src))){
    const k=im.src+a.slice(0,4).join(',');
    if(!(k in window.__alpha)){try{_sc.width=Math.max(1,a[2]);_sc.height=Math.max(1,a[3]);const c=_sc.getContext('2d',{willReadFrequently:true});c.clearRect(0,0,_sc.width,_sc.height);_o.call(c,im,a[0],a[1],a[2],a[3],0,0,a[2],a[3]);const d=c.getImageData(0,0,_sc.width,_sc.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>8)n++;window.__alpha[k]=n;}catch(e){window.__alpha[k]=-1}}
    const t=this.getTransform();
    window.__draws.push({w:window.__cur,src:im.src.split('/').pop().split('?')[0],s:a.slice(0,4),d:a.slice(4),n:window.__alpha[k],tr:[t.a,t.e,t.f],t:performance.now()});
  }
  return _o.call(this,im,...a);};
"""
def wk(route):
    res = route.fetch(); body = res.text()
    a = 'export function drawWorker(ctx,w,time,height=48) {'
    assert a in body
    body = body.replace(a, 'function __dw(ctx,w,time,height=48) {')
    body += "\nexport function drawWorker(ctx,w,time,height=48){window.__dwc=(window.__dwc||0)+1;window.__cur={id:w.id,mode:w.mode,h:w.heading,face:w.face,mv:!!w.moving,cargo:!!(w.cargo),wd:w.walkDistance,x:w.x,y:w.y,hh:height};try{return __dw(ctx,w,time,height);}finally{window.__cur=null;}}\n"
    route.fulfill(response=res, body=body)

def boot(p, w=1440, h=900):
    browser = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    ctx = browser.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('response', lambda r: errs.append('http %d %s' % (r.status, r.url)) if r.status >= 400 else None)
    pg.add_init_script(SPY)
    pg.route('**/src/workers.js*', wk)
    pg.goto(e12.BASE, wait_until='commit')
    enter = pg.locator('#enter-button'); start = pg.locator('#t-start')
    pg.locator('#enter-button:visible, #splash.playing:visible, #t-start:visible').first.wait_for(timeout=180000)
    if enter.is_visible(): enter.click()
    start.click(timeout=60000)
    pg.locator('[data-save-slot]').first.click()
    pg.locator('#intro-skip').click(timeout=60000)
    pg.add_style_tag(content='dialog{display:none!important}')
    pg.evaluate("()=>{G.save=()=>true;for(const k of ['th','asia','west','cyberhell'])G.zoneIntroSeen[k]=true;}")
    return browser, pg, errs

report = {}
with sync_playwright() as p:
    browser, pg, errs = boot(p)
    for zone in ZONES:
        q5.goto_zone(pg, zone); pg.wait_for_timeout(1200); n1.dismiss(pg)
        pg.evaluate("()=>{G.paused=false}")
        info = pg.evaluate("""async(zone)=>{G.coin=999999;G.bossCleared.th=true;G.bossCleared[zone]=true;G.niraRest=null;G.zoneEvents=G.zoneEvents||{};G.zoneEvents.west=G.zoneEvents.west||{};G.zoneEvents.cyberhell=G.zoneEvents.cyberhell||{};G.zoneEvents.west.westHypnotized='cleared';G.zoneEvents.cyberhell.cyberRescue='cleared';const out=[];for(const m of ['auto','cook','serve','auto','auto','auto'])out.push(!!G.hireWorker(m));
          window.__scatter=()=>{G.player.x=1500;G.player.y=1330;G.player.tx=null;G.player.path=null;Promise.all([import('/src/workers.js'),import('/src/walk.js?v=k1d')]).then(([m,wk])=>{const ws=m.zoneWorkers(G);const A=[0,1,2,3,4,5].map(i=>i*Math.PI/3+(window.__rot=(window.__rot||0)+0.35));
            ws.forEach((w,i)=>{const r=(i%2?190:260);const p=wk.nearestWalk(1670+r*Math.cos(A[i%6]),1320+r*0.7*Math.sin(A[i%6]));if(p){w.x=p[0];w.y=p[1];}w.path=null;w.pathRetry=0;w.target=null;});});};
          window.__scatter();const m=await import('/src/workers.js');const why=(await import('/src/workers.js')).workerHireWhy(G);return {why,hired:out,n:m.zoneWorkers(G).length,zone:G.zone};}""", zone)
        print(zone, info)
        pg.wait_for_timeout(2500)
        pg.evaluate("()=>{window.__draws=[];window.__rec=true}")
        grabbed = set(); shots = {}
        for step in range(150):
            pg.wait_for_timeout(300); pg.evaluate('()=>{G.paused=false}')
            if step % 3 == 0: pg.evaluate('()=>window.__scatter()')
            for j in range(3):
                cur = pg.evaluate("""async()=>{const m=await import('/src/workers.js');return m.zoneWorkers(G).filter(w=>w.moving&&!w.cargo&&!w.meal).map(w=>({id:w.id,h:w.heading,face:w.face,x:w.x,y:w.y,mode:w.mode}))}""")
                for w in cur:
                    k = 'down' if w['h'] == 'down' else 'up' if w['h'] == 'up' else ('side-left' if w['face'] == -1 else 'side-right')
                    if len(shots.get(k, [])) >= 3: continue
                    sx, sy = pg.evaluate("([x,y])=>window.__sceneToClient(x,y)", [w['x'], w['y']])
                    if not (130 < sx < 1100 and 150 < sy < 700): continue
                    png = pg.screenshot(clip={'x': max(0, sx - 90), 'y': max(0, sy - 130), 'width': 180, 'height': 150})
                    shots.setdefault(k, []).append(png)
                    if len(shots[k]) == 3:
                        for i, pp in enumerate(shots[k]):
                            Image.open(io.BytesIO(pp)).resize((540, 450), Image.LANCZOS).save(f'{OUT}/{zone}-{k}-{i}.png')
                        grabbed.add(k)
                    break
                pg.wait_for_timeout(110)
            if {'down', 'up', 'side-left', 'side-right'} <= grabbed: break
        draws = pg.evaluate("()=>window.__draws")
        pg.evaluate("()=>{window.__rec=false}")
        modes = collections.Counter((d['w']['mode'], d['src'], bool(d['w']['cargo']), d['w']['mv']) for d in draws)
        blank = [d for d in draws if d['n'] == 0]
        # side walk sequence per worker
        seq = collections.defaultdict(list)
        for d in draws:
            w = d['w']
            if w['mv'] and w['h'] not in ('up', 'down') and not w['cargo']:
                seq[w['id']].append((d['t'], tuple(d['s']), w['wd'], w['x'], w['face'], w['hh']))
        report[zone] = {'draws': len(draws), 'blank': len(blank), 'blank_sample': blank[:3], 'grabbed': sorted(grabbed),
                        'modes': {str(k): v for k, v in modes.items()}, 'nseq': {k: len(v) for k, v in seq.items()}}
        json.dump({str(k): v for k, v in seq.items()}, open(f'{OUT}/{zone}-sideseq.json', 'w'))
        print(zone, 'draws', len(draws), 'blank', len(blank), 'grabbed', sorted(grabbed))
        for k, v in sorted(modes.items(), key=lambda kv: -kv[1])[:25]: print('   ', k, v)
    print('ERRS', errs[:10])
    report['errs'] = errs[:20]
    browser.close()
json.dump(report, open(f'{OUT}/report.json', 'w'), indent=1, default=str)
