# LT1 measurement: aim of every effect (target + source) minus the real figure centre at the moment the effect starts. usage: lt.py PORT phase W H what [reduced]
import sys, json, os, math
os.environ['PORT']=sys.argv[1]
from hk import *
port, phase, W, H, what = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
OUT=os.environ.get('OUT','ev'); os.makedirs(OUT,exist_ok=True)
FOE_SETUP = """async ([skill,kind,zone]) => { G.zone=zone; G.level=5; G.hpMax=G.hp=9000; G.mpMax=G.mp=99; G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama';
  for(const f of b.foes){f.hp=f.maxHp=99999; f.skills=[{id:skill,kind,warn:1,power:.5,name:skill,when:{firstAct:1,everyActs:1}}];} G.onChange(); }"""
YAMA_SETUP = """async ([zone,abil]) => { G.zone=zone; G.level=5; G.hpMax=G.hp=9000; G.mpMax=G.mp=99; for(const k of abil) G.abilities[k]=true; G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama';
  for(const f of b.foes){f.hp=f.maxHp=99999; f.atk=[0,0];} G.onChange(); }"""
SKILL_SETUP = """async ([zone,kind,skill]) => { const r=await import('./src/roster.js'); G.zone=zone; G.level=5; G.hpMax=G.hp=9000; G.mpMax=G.mp=99; G.abilities.teamJudgment=true;
  G.crew.push(r.actorFromLegacy({k:kind,morale:100},zone)); r.syncRoster(G); G.party.members=[kind,'nira'];
  const a=G.battleActors?.().find(x=>x.k===kind); const rid=a?.id||(zone+':'+kind);
  const zs=(G.training.zones ||= {}); const rec=((zs[zone] ||= {})[rid] ||= {exp:0,readyAtTick:0,attempts:{}}); const mv=((rec.moves ||= {})[skill] ||= {successes:0,high:false,unlocked:false}); Object.assign(mv,{successes:2,high:true,unlocked:true});
  G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama'; for(const f of b.foes){f.hp=f.maxHp=99999; f.atk=[0,0];} G.onChange(); return G.battleActors().map(a=>a.id); }"""
def click_text(pg,sel,t): return pg.evaluate("([s,t])=>{const e=[...document.querySelectorAll(s)].find(x=>x.offsetParent&&x.textContent.trim().startsWith(t));if(e){e.click();return true}return false}",[sel,t])
def click_act(pg,act): return pg.evaluate("(a)=>{const b=document.querySelector('dialog[open] .orb-choice[data-act=\"'+a+'\"]');if(b&&!b.disabled){b.click();return true}return b?'disabled':false}",act)
def click_foe(pg): return pg.evaluate("()=>{const f=[...document.querySelectorAll('dialog[open] [data-foe-id]')].find(e=>e.getAttribute('aria-disabled')!=='true');if(f){f.click();return true}return false}")
p,b,c,pg,errs=boot(W,H)
if os.environ.get('REDUCED'): pg.emulate_media(reduced_motion='reduce')
# keep the camera still-ish: no changes
if what in ('seal','scan'):
    sk,kd={'seal':('overdueSeal','heavyHit'),'scan':('scanBeam','groupHit')}[what]; pg.evaluate(FOE_SETUP,[sk,kd,'cyberhell'])
elif what=='ice': pg.evaluate(YAMA_SETUP,['th',['ice']])
elif what=='fire': pg.evaluate(YAMA_SETUP,['th',[]])
elif what=='skill':
    SZ,SK,SS=os.environ.get('SZ','west'),os.environ.get('SK','plerng'),os.environ.get('SS','copperInferno'); print(pg.evaluate(SKILL_SETUP,[SZ,SK,SS]))
elif what=='team': print(pg.evaluate(YAMA_SETUP,['th',['teamJudgment']]))
pg.wait_for_timeout(2500)
pg.evaluate("()=>{ G.battle.kind='soul' }")
for _ in range(3): pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
pg.wait_for_timeout(1500)
pg.evaluate("()=>{window.__fxh.on=false;window.__fxlog.length=0}")
if what in ('seal','scan'):
    for t in range(4): click_text(pg,'dialog[open] button, dialog[open] .actor-segment','ป้องกัน'); pg.wait_for_timeout(4200)
elif what=='ice':
    click_foe(pg) or None
    pg.wait_for_timeout(300); print('power', click_text(pg,'dialog[open] .actor-segment','พลัง')); pg.wait_for_timeout(500)
    print('ice', click_act(pg,'ice')); pg.wait_for_timeout(500); print('foe', click_foe(pg)); pg.wait_for_timeout(5500)
elif what=='fire':
    click_foe(pg); pg.wait_for_timeout(300); click_text(pg,'dialog[open] .actor-segment','พลัง'); pg.wait_for_timeout(500); click_act(pg,'fire'); pg.wait_for_timeout(400); click_foe(pg); pg.wait_for_timeout(5500)
elif what=='team':
    print(pg.evaluate("()=>({tr:G.teamJudgmentRemaining?.(), why:G.skillWhy('teamJudgment',{id:'you'})})"))
    pg.evaluate("()=>{G.battle.teamReadyTurn=0}")
    click_text(pg,'dialog[open] .actor-segment','พลัง'); pg.wait_for_timeout(500); print('tj', click_act(pg,'teamJudgment')); pg.wait_for_timeout(500); print('foe', click_foe(pg)); pg.wait_for_timeout(9000)
elif what=='skill':
    for t in range(30):
        a=pg.evaluate("()=>G.battle?.actorId"); 
        if a and a.endswith(':'+SK) and pg.evaluate("()=>!!document.querySelector('dialog[open] .actor-segment')"): break
        click_text(pg,'dialog[open] button, dialog[open] .actor-segment','ป้องกัน'); pg.wait_for_timeout(1300)
    print('actor',pg.evaluate("()=>G.battle?.actorId"), pg.evaluate("()=>[...document.querySelectorAll('dialog[open] .orb-choice')].map(x=>[x.dataset.act,x.disabled])"))
    click_text(pg,'dialog[open] .actor-segment','พลัง'); pg.wait_for_timeout(500)
    print('acts',pg.evaluate("()=>[...document.querySelectorAll('dialog[open] .orb-choice')].map(x=>[x.dataset.act,x.disabled])"))
    print('skill',click_act(pg,SS)); pg.wait_for_timeout(500); print('foe',click_foe(pg)); pg.wait_for_timeout(7000)
lg=pg.evaluate("()=>window.__fxlog")
def err(e):
    tr=e.get('truth') or {}; res=[]
    for t in e['tg']:
        best=None
        for k,v in tr.items():
            d=math.hypot(v['x']-t['x'],v['y']-t['y'])
            if best is None or d<best[0]: best=(d,k,v['x']-t['x'],v['y']-t['y'])
        res.append(best and [round(best[0],1),best[1],round(-best[2],1),round(-best[3],1)])
    return res
def serr(e):
    tr=e.get('truth') or {}; s=e.get('src') or {}; best=None
    for k,v in tr.items():
        d=math.hypot(v['x']-s['x'],v['y']-s['y'])
        if best is None or d<best[0]: best=(d,k,s['x']-v['x'],s['y']-v['y'])
    return best and [round(best[0],1),best[1],round(best[2],1),round(best[3],1)]
rows=[{'recipe':e['recipe'],'special':e['special'],'err':err(e),'srcErr':serr(e),'nTruth':len(e.get('truth') or {})} for e in lg]
for r in rows: print(json.dumps(r))
json.dump({'log':lg,'rows':rows},open(f'{OUT}/lt-{what}-{phase}-{W}.json','w'))
print(errs[:4])
c.close(); b.close(); p.stop()
