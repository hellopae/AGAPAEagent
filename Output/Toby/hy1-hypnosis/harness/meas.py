import sys, os, json, math
os.environ['PORT']='8991'
from hk import *
W,H=int(sys.argv[1]),int(sys.argv[2])
tag=sys.argv[3]
os.makedirs('ev',exist_ok=True)
p,b,c,pg,errs=boot(W,H)
reqs=[]
pg.on('request', lambda r: reqs.append(r.url.split('/')[-1].split('?')[0]) if 'tsubunova' in r.url else None)
pg.evaluate("""async () => { G.zone='th'; G.level=5; G.hpMax=G.hp=900; G.mpMax=G.mp=99; G.abilities.hypno=true; G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama'; for(const f of b.foes){f.hp=f.maxHp=99999;f.atk=[0,0]} G.onChange(); }""")
pg.wait_for_timeout(2500)
pg.evaluate("()=>{ G.battle.kind = 'soul' }")
for _ in range(3): pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
pg.wait_for_timeout(2500)
res=[]
for rep in range(int(sys.argv[4]) if len(sys.argv)>4 else 2):
    pg.evaluate("()=>{window.__fxh.draws.length=0;window.__fxlog.length=0;G.mp=99}")
    pg.evaluate("()=>{const e=[...document.querySelectorAll('dialog[open] .actor-segment')].find(x=>x.offsetParent&&x.textContent.trim().startsWith('พลัง'));e&&e.click()}"); pg.wait_for_timeout(500)
    pg.evaluate("()=>{document.querySelector('dialog[open] .orb-choice[data-act=\"hypno\"]')?.click()}"); pg.wait_for_timeout(300)
    pg.evaluate("()=>{if(!window.__fxlog.length){const f=[...document.querySelectorAll('dialog[open] [data-foe-id]')].find(e=>e.getAttribute('aria-disabled')!=='true');f&&f.click()}}")
    for _ in range(60):
        if pg.evaluate("()=>window.__fxlog.some(e=>e.recipe==='hypno')"): break
        pg.wait_for_timeout(200)
    if rep==0: pg.screenshot(path=f'ev/{tag}-start.png')
    pg.wait_for_timeout(700)
    if rep==0: pg.screenshot(path=f'ev/{tag}-mid.png')
    pg.wait_for_timeout(1500)
    d=pg.evaluate("()=>window.__fxh.draws"); lg=pg.evaluate("()=>window.__fxlog.filter(e=>e.recipe==='hypno')")
    cvw=pg.evaluate("()=>{const cv=document.querySelector('.fx-layer');return [cv.width,cv.getBoundingClientRect().width,window.__cam.stageEl().clientWidth]}")
    res.append({'log':lg,'draws':d,'cvw':cvw})
    pg.wait_for_timeout(3500)
    for _ in range(10):
        if pg.evaluate("()=>!!document.querySelector('dialog[open] .actor-segment')"): break
        pg.wait_for_timeout(800)
json.dump({'reps':res,'reqs':reqs},open(f'ev/{tag}.json','w'))
print(tag,'tsubunova requests',reqs,'errors',errs[:3]); c.close(); b.close(); p.stop()
