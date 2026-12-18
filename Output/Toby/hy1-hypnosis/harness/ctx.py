import sys, os, json
os.environ['PORT']='8991'
from hk import *
from PIL import Image, ImageDraw
mode=sys.argv[1]      # yama | kan | trial
variant=sys.argv[2]   # old | new
W,H=390,844
OUT='ev/'
TIMES=[700,800,900,1000,1150,1300,1450]
p,b,c,pg,errs=boot(W,H)
if os.environ.get('REDUCE'): pg.emulate_media(reduced_motion='reduce')
if variant=='old': pg.route('**/hypnorings.webp*', lambda r: r.abort())
BATTLE="""async ([crew]) => { const r=await import('./src/roster.js'); G.zone=crew?'asia':'th'; G.level=5; G.hpMax=G.hp=900; G.mpMax=G.mp=99; G.abilities.hypno=true;
  if(crew){ G.crew.push(r.actorFromLegacy({k:'kan',morale:100},'asia')); r.syncRoster(G); if(!G.party.members.includes('kan'))G.party.members.push('kan'); }
  G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama'; for(const f of b.foes){f.hp=f.maxHp=99999;f.atk=[0,0]} G.onChange(); }"""
def click(sel,t): pg.evaluate("([s,t])=>{const e=[...document.querySelectorAll(s)].find(x=>x.offsetParent&&x.textContent.trim().startsWith(t));e&&e.click()}",[sel,t])
if mode in('yama','kan'):
    pg.evaluate(BATTLE,[mode=='kan']); pg.wait_for_timeout(2500)
    pg.evaluate("()=>{ G.battle.kind = 'soul' }")
    for _ in range(3): pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
    pg.wait_for_timeout(2500)
    if mode=='kan':
        for turn in range(30):
            a=pg.evaluate("()=>G.battle?.actorId")
            if a and 'kan' in a and pg.evaluate("()=>!!document.querySelector('dialog[open] .actor-segment')"): break
            click('dialog[open] button, dialog[open] .actor-segment','ป้องกัน'); pg.wait_for_timeout(1300)
        print('actor',pg.evaluate("()=>G.battle?.actorId"))
    pg.evaluate("()=>{window.__fxh.draws.length=0;window.__fxlog.length=0}")
    click('dialog[open] .actor-segment','พลัง'); pg.wait_for_timeout(500)
    act='hypno' if mode=='yama' else 'crew:kan'
    pg.evaluate("(a)=>{document.querySelector(`dialog[open] .orb-choice[data-act=\"${a}\"]`)?.click()}",act); pg.wait_for_timeout(300)
    pg.evaluate("()=>{if(!window.__fxlog.length){const f=[...document.querySelectorAll('dialog[open] [data-foe-id]')].find(e=>e.getAttribute('aria-disabled')!=='true');f&&f.click()}}")
    STAGE='dialog[open] .combat-arena'
else:
    sp=__import__('importlib.util').util
    import importlib.util
    s=importlib.util.spec_from_file_location('ev2','/Users/agapae/agapae-work/.toby-worktrees/hy1-hypnosis/scripts/scene-fx-evidence.py'); ev2=importlib.util.module_from_spec(s); s.loader.exec_module(ev2)
    pg.evaluate("()=>{G.abilities.hypno=true;G.mpMax=G.mp=99}")
    ev2.open_trial(pg,None)
    pg.evaluate("()=>{G.abilities.hypno=true;G.mp=99;G.onChange()}"); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{window.__fxh.draws.length=0;window.__fxlog.length=0}")
    print('pw buttons',pg.evaluate("()=>[...document.querySelectorAll('[data-pw]')].map(e=>e.dataset.pw+':'+e.offsetParent)"))
    pg.evaluate("()=>{document.querySelector('[data-pw=\"hypno\"]')?.click()}")
    STAGE='dialog[open] .hud-stage'
for _ in range(80):
    if pg.evaluate("()=>window.__fxlog.some(e=>e.recipe==='hypno')"): break
    pg.wait_for_timeout(50)
info=pg.evaluate("()=>{const e=window.__fxlog.find(x=>x.recipe==='hypno');return e?{t:e.t,now:performance.now(),tg:e.tg}:null}")
print('log',info)
if not info: pg.screenshot(path=OUT+f'ctx-{mode}-{variant}-FAIL.png'); print(errs[:3]); c.close(); b.close(); p.stop(); sys.exit(1)
pg.evaluate("async()=>{window.__m=await import('./src/battle-fx.js?v=m2'); window.__m.fxAdvance(0)}")
el0=pg.evaluate("(t)=>performance.now()-t",info['t'])
tg=info['tg'][0]
cvinfo=pg.evaluate("()=>{const cv=document.querySelector('.fx-layer');const cr=cv.getBoundingClientRect();const st=window.__cam.stageEl();return {cr:[cr.left,cr.top,cr.width,cr.height],cw:cv.width,sw:st.clientWidth}}")
k=cvinfo['cr'][2]/cvinfo['sw']; dpr=cvinfo['cw']/cvinfo['sw']
cx=cvinfo['cr'][0]+tg['x']*k; cy=cvinfo['cr'][1]+tg['y']*k
clip={'x':max(0,cx-150),'y':max(0,cy-170),'width':300,'height':300}
frames=[]; cov=[]; last=0; el=el0
for T in TIMES:
    adv=max(0,T-el); pg.evaluate("(a)=>window.__m.fxAdvance(a)",adv); el+=adv
    m_=pg.evaluate("""([x,y,h,dpr])=>{const cv=document.querySelector('.fx-layer'); const x0=Math.round((x-h*.25)*dpr), y0=Math.round((y-h*.5)*dpr), ww=Math.round(h*.5*dpr), hh=Math.round(h*.3*dpr);
      const d=cv.getContext('2d').getImageData(Math.max(0,x0),Math.max(0,y0),ww,hh).data; let n=0,s=0,m=0; for(let i=3;i<d.length;i+=4){n++; s+=d[i]; if(d[i]>128)m++;} return [s/n/255,m/n]}""",[tg['x'],tg['y'],tg['h'],dpr])
    cov.append((round(el),round(m_[0],2),round(m_[1],2)))
    pg.screenshot(path=OUT+'t.png',clip=clip); frames.append((round(el),Image.open(OUT+'t.png').convert('RGB').copy()))
# fine sweep for coverage only (50 ms)
for T in range(1500,1500+1): pass
json.dump({'cov':cov,'el0':el0},open(OUT+f'ctx-{mode}-{variant}.json','w'))
sheet=Image.new('RGB',(300*len(frames),300)); d=ImageDraw.Draw(sheet)
for i,(t,f) in enumerate(frames): sheet.paste(f,(i*300,0)); d.text((i*300+4,286),f'{t} ms',fill=(255,255,255))
sheet.save(OUT+f'ctx-{mode}-{variant}'+('-reduced' if os.environ.get('REDUCE') else '')+'.png')
print(mode,variant,'coverage (ms, mean alpha, share>.5):',cov,errs[:3]); c.close(); b.close(); p.stop()
