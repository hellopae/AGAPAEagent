import importlib.util, os, sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright
PORT=os.environ.get('PORT','8993')
os.environ['BASE']=f'http://127.0.0.1:{PORT}/index.html'; os.environ['CH']='chromium'
WT='/Users/agapae/agapae-work/.toby-worktrees/hy1-hypnosis'
spec = importlib.util.spec_from_file_location('ev', WT+'/scripts/scene-fx-evidence.py'); ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)

HOOK = """()=>{
 if(window.__fxh) return; window.__fxh={draws:[],on:true}; window.__fxlog=[];
 const P=CanvasRenderingContext2D.prototype, od=P.drawImage;
 P.drawImage=function(...a){
   try{
     const cv=this.canvas;
     if(window.__fxh.on && cv && cv.classList.contains('fx-layer') && this.globalAlpha>0.04){
       let dx,dy,dw,dh; if(a.length===5){[,dx,dy,dw,dh]=a}else if(a.length===9){[,,,,,dx,dy,dw,dh]=a}else{dx=a[1];dy=a[2];dw=a[0].width;dh=a[0].height}
       const m=this.getTransform(), cx=dx+dw/2, cy=dy+dh/2;
       const X=m.a*cx+m.c*cy+m.e, Y=m.b*cx+m.d*cy+m.f;
       window.__fxh.draws.push({t:performance.now(),X,Y,w:Math.hypot(m.a,m.b)*dw,h:Math.hypot(m.c,m.d)*dh,a:this.globalAlpha,cw:cv.width});
     }
   }catch(e){}
   return od.apply(this,a);
 };
 // truth: visible-sprite centre of every figure, from the REAL screen rect of the <img> (zoom included) and the REAL canvas rect -> canvas (world) px
 window.__truth=()=>{
   const cv=document.querySelector('.fx-layer'); if(!cv||!window.__sr||!window.__cam) return null;
   const cr=cv.getBoundingClientRect(), st=window.__cam.stageEl(), k=st.clientWidth/cr.width, out={};
   for(const img of document.querySelectorAll('dialog[open] .cam-world img:not(.fx)')){
     const fig=img.closest('[data-foe-id],[data-crew-pick]'); if(!fig) continue;
     const id=fig.getAttribute('data-foe-id')?('foe:'+fig.getAttribute('data-foe-id')):('ally:'+fig.getAttribute('data-crew-pick'));
     const rest=window.__cam.rectOf(img), real=img.getBoundingClientRect(), sr=window.__sr(img); if(!sr||!rest.width) continue;
     const fx=v=>(v-rest.left)/rest.width, fy=v=>(v-rest.top)/rest.height;
     const L=real.left+fx(sr.l)*real.width, R=real.left+fx(sr.r)*real.width, T=real.top+fy(sr.t)*real.height, B=real.top+fy(sr.b)*real.height;
     out[id]={x:((L+R)/2-cr.left)*k, y:((T+B)/2-cr.top)*k, h:(B-T)*k};
   }
   return out;
 };
}"""
LOGLINE = "    try { const e = { t:performance.now(), recipe, special:special||null, tg:tg.map(t => ({ x:t.x, y:t.y, h:t.h })), src:{ x:src.x, y:src.y, feet:src.feet }, truth:window.__truth?.() }; (window.__fxlog ||= []).push(e); setTimeout(() => { try { e.truth2 = window.__truth?.(); } catch (x) {} }, 480); } catch (e) {}\n"
ANCHOR = "    preloadTex(WARM.filter(k => k.startsWith('fx-common')));\n"
def route_fx(page):
    def h(route):
        r=route.fetch(); body=r.text()
        assert ANCHOR in body, 'anchor missing'
        body=body.replace(ANCHOR, LOGLINE+ANCHOR,1)
        if os.environ.get('NOPT1'): body=body.replace("palmFromThrone:'fx-tn-holy',",'',1)
        route.fulfill(response=r, body=body)
    page.route('**/src/battle-fx.js*', h)
STATE = """async()=>{
 const cam=(await import('./src/battle-camera.js')).camera;
 const cv=document.querySelector('.fx-layer'); const st=cam.stageEl();
 const sr=st.getBoundingClientRect(); const cr=cv.getBoundingClientRect();
 return {cam:cam.state(), applied:cam.applied(), stageClient:[st.clientWidth,st.clientHeight], stageRect:[sr.left,sr.top,sr.width,sr.height], canvasRect:[cr.left,cr.top,cr.width,cr.height], canvasPx:[cv.width,cv.height]}
}"""
def boot(w,h,inject=True):
    import time
    p=sync_playwright().start()
    browser=p.chromium.launch(channel='chromium', args=['--autoplay-policy=no-user-gesture-required'])
    ctx=browser.new_context(viewport={'width':w,'height':h}, device_scale_factor=1)
    pg=ctx.new_page(); errs=[]
    pg.on('pageerror', lambda e: errs.append('pageerror: '+str(e)))
    pg.on('console', lambda m: errs.append('console.error: '+m.text) if m.type=='error' else None)
    if inject: route_fx(pg)
    pg.goto(os.environ['BASE']); pg.wait_for_timeout(3000)
    try: pg.click('#enter-gate button', timeout=1500)
    except Exception: pass
    pg.wait_for_timeout(500); pg.click('#splash-skip'); pg.wait_for_timeout(2000)
    pg.click('#t-start'); pg.wait_for_timeout(1500); pg.click('text=SLOT 1'); pg.wait_for_timeout(2500)
    pg.click('#intro-skip'); pg.wait_for_timeout(1500)
    for _ in range(8):
        n = pg.evaluate("()=>{const ds=[...document.querySelectorAll('dialog[open]')];ds.forEach(d=>d.close());return ds.length}")
        pg.wait_for_timeout(300)
        if not n: break
    pg.evaluate(HOOK)
    pg.evaluate("""async()=>{window.__cam=(await import('./src/battle-camera.js')).camera; window.__sr=(await import('./src/battle-scale.js?v=battle-anchor-20261012-k2-l2')).spriteRectSync}""")
    return p,browser,ctx,pg,errs
