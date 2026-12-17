import sys, json, time, os
os.environ['PORT']=sys.argv[1]
from hk import *
port=sys.argv[1]; phase=sys.argv[2]; W=int(sys.argv[3]); H=int(sys.argv[4]); what=sys.argv[5]  # fire|seal|scan|lotus
out=f'ev/{phase}-{W}'+('-'+os.environ['TAG'] if os.environ.get('TAG') else ''); os.makedirs(out,exist_ok=True)
DELAY={'fire_m':590,'foe_claw_s':260,'shield':380,'overdueSeal':420,'scanBeam':420,'heal':520,'palmFromThrone':420}
WANT={'fire':['fire_m','foe_claw_s'],'seal':['shield','foe_claw_s','overdueSeal'],'scan':['scanBeam'],'lotus':['heal'],'palm':['palmFromThrone']}[what]
seen=0; shots={}
def poll(pg, secs):
    global seen
    t0=time.time()
    while time.time()-t0<secs:
        n=pg.evaluate("()=>window.__fxlog.length")
        while seen<n:
            idx=seen; seen+=1
            e=pg.evaluate(f"()=>{{const e=window.__fxlog[{idx}];return {{recipe:e.recipe,special:e.special,t:e.t,now:performance.now()}}}}")
            name=e['special'] or e['recipe']
            if name in WANT and name not in shots:
                wait=DELAY[name]-(e['now']-e['t'])
                if wait>0 and not os.environ.get('SEQ'): pg.wait_for_timeout(int(wait))
                tg=pg.evaluate("(i)=>{const cv=document.querySelector('.fx-layer'),cr=cv.getBoundingClientRect(),st=window.__cam.stageEl(),e=window.__fxlog[i];return {cr:[cr.left,cr.top,cr.width,cr.height],k:st.clientWidth/cr.width,truth:window.__truth(),log:e.tg,logTruth:e.truth}}",idx)
                f=f'{out}/{what}-{name}.png'
                if not os.environ.get('SEQ'): pg.screenshot(path=f)
                shots[name]={'file':f,**tg}
                if os.environ.get('SEQ'):
                    cr=tg['cr']; sk=1/tg['k']; best=None
                    for kk,t in tg['logTruth'].items():
                        if abs(t['h']-tg['log'][0]['h'])>.12: continue
                        d=(t['x']-tg['log'][0]['x'])**2+(t['y']-tg['log'][0]['y'])**2
                        if best is None or d<best[0]: best=(d,t)
                    t=best[1]; cx=cr[0]+t['x']*sk; cy=cr[1]+t['y']*sk
                    clip={'x':max(0,cx-130),'y':max(0,cy-110),'width':260,'height':220}
                    shots[name]['seq']=[]
                    for q in range(16):
                        el=pg.evaluate("(i)=>performance.now()-window.__fxlog[i].t",idx); ff=f'{out}/{what}-{name}-seq{q:02d}.jpg'; pg.screenshot(path=ff,clip=clip,type='jpeg',quality=70); shots[name]['seq'].append([q,round(el),ff])
        pg.wait_for_timeout(60)
p,b,c,pg,errs=boot(W,H)
def click_text(sel,t): pg.evaluate("([s,t])=>{const e=[...document.querySelectorAll(s)].find(x=>x.offsetParent&&x.textContent.trim().startsWith(t));e&&e.click()}",[sel,t])
if what=='fire':
    pg.evaluate("""async () => { G.zone='th'; G.level=5; G.hpMax=G.hp=900; G.mpMax=G.mp=99; G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama'; for(const f of b.foes){f.hp=f.maxHp=9999;} G.onChange(); }""")
elif what in('seal','scan','palm'):
    sk,kd={'seal':('overdueSeal','heavyHit'),'scan':('scanBeam','groupHit'),'palm':('palmFromThrone','heavyHit')}[what]
    pg.evaluate("""async ([skill,kind]) => { G.zone='cyberhell'; G.level=5; G.hpMax=G.hp=9000; G.mpMax=G.mp=99; G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama'; for(const f of b.foes){f.hp=f.maxHp=99999; f.skills=[{id:skill,kind,warn:1,power:.5,name:skill,when:{firstAct:1,everyActs:1}}];} G.onChange(); }""",[sk,kd])
else:
    pg.evaluate("""async () => { const r=await import('./src/roster.js'); G.zone='west'; G.level=5; G.hpMax=G.hp=9000; G.mpMax=G.mp=99; G.crew.push(r.actorFromLegacy({k:'boon',morale:100},'west')); r.syncRoster(G); if(!G.party.members.includes('boon'))G.party.members.push('boon'); G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama'; for(const f of b.foes){f.hp=f.maxHp=99999; f.atk=[0,0];} G.onChange(); }""")
pg.wait_for_timeout(2500)
pg.evaluate("()=>{ G.battle.kind='soul' }")
for _ in range(3): pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
pg.wait_for_timeout(1500)
pg.evaluate("()=>{window.__fxh.on=false;window.__fxlog.length=0}")
if what=='fire':
    pg.evaluate("()=>{const f=[...document.querySelectorAll('dialog[open] [data-foe-id]')].find(e=>e.getAttribute('aria-disabled')!=='true');if(f)f.click()}"); pg.wait_for_timeout(400)
    click_text('dialog[open] .actor-segment','พลัง'); pg.wait_for_timeout(500)
    click_text('dialog[open] .orb-choice','ลูกไฟ'); pg.wait_for_timeout(400)
    pg.evaluate("()=>{const f=[...document.querySelectorAll('dialog[open] [data-foe-id]')].find(e=>e.getAttribute('aria-disabled')!=='true');f.click()}")
    poll(pg,5.5)
elif what in('seal','scan','palm'):
    for turn in range(5):
        click_text('dialog[open] button, dialog[open] .actor-segment','ป้องกัน'); poll(pg,4.5)
        if all(n in shots for n in WANT): break
else:
    for turn in range(30):
        a=pg.evaluate("()=>G.battle?.actorId")
        if a=='west:boon' and pg.evaluate("()=>!!document.querySelector('dialog[open] .actor-segment')"): break
        click_text('dialog[open] button, dialog[open] .actor-segment','ป้องกัน'); pg.wait_for_timeout(1200)
    pg.evaluate("()=>{G.battle.youHp=Math.floor(G.battle.youMax*.4); G.onChange()}"); pg.wait_for_timeout(300)
    click_text('dialog[open] .actor-segment','พลัง'); pg.wait_for_timeout(500)
    pg.evaluate("()=>{const b=document.querySelector('dialog[open] .orb-choice[data-act=\"crew:boon\"]');b.click()}"); pg.wait_for_timeout(600)
    pg.evaluate("()=>{const e=[...document.querySelectorAll('dialog[open] .battle-portrait')].find(x=>x.textContent.includes('ยามา'));e&&e.click()}")
    poll(pg,4.5)
json.dump(shots,open(f'{out}/{what}.json','w'),indent=1)
print(phase,W,what,list(shots),errs[:3])
c.close(); b.close(); p.stop()
