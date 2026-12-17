import sys, json, time
from hk import *
W=int(sys.argv[1]); H=int(sys.argv[2]); tag=sys.argv[3]
SETUP = """async () => {
  const r=await import('./src/roster.js');
  G.zone='west'; G.level = 5; G.hpMax = G.hp = 9000; G.mpMax = G.mp = 99;
  G.crew.push(r.actorFromLegacy({k:'boon',morale:100},'west')); r.syncRoster(G); if(!G.party.members.includes('boon'))G.party.members.push('boon');
  G.spawnSoul(); const s = G.queue[0]; s.resist = true; s.back=null; s.pure=false;
  const b = G.startBattle(s); if (!b) return 'nobattle'; b.kind='yama';
  for(const f of b.foes){f.hp=f.maxHp=99999; f.atk=[0,0];}
  G.onChange(); return G.battleActors().map(a=>a.id); }"""
p,b,c,pg,errs=boot(W,H)
print(pg.evaluate(SETUP)); pg.wait_for_timeout(2500)
pg.evaluate("()=>{ G.battle.kind = 'soul' }")
for _ in range(3): pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
pg.wait_for_timeout(1500)
pg.evaluate("()=>{window.__fxh.draws.length=0;window.__fxlog.length=0}")
for turn in range(30):
    a=pg.evaluate("()=>G.battle?.actorId")
    if a=='west:boon' and pg.evaluate("()=>!!document.querySelector('dialog[open] .actor-segment')"): break
    pg.evaluate("()=>{const e=[...document.querySelectorAll('dialog[open] button, dialog[open] .actor-segment')].find(x=>x.offsetParent&&x.textContent.trim().startsWith('ป้องกัน'));e&&e.click()}")
    pg.wait_for_timeout(1200)
pg.evaluate("()=>{G.battle.youHp=Math.floor(G.battle.youMax*.4); G.onChange()}"); pg.wait_for_timeout(300)
pg.evaluate("()=>{[...document.querySelectorAll('dialog[open] .actor-segment')].find(e=>e.textContent.includes('พลัง')).click()}"); pg.wait_for_timeout(500)
print(pg.evaluate("()=>[...document.querySelectorAll('dialog[open] .orb-choice')].map(x=>[x.dataset.act,x.textContent.trim().slice(0,14),x.disabled])"))
pg.evaluate("()=>{window.__fxh.draws.length=0;window.__fxlog.length=0}")
pg.evaluate("()=>{const b=document.querySelector('dialog[open] .orb-choice[data-act=\"crew:boon\"]')||document.querySelector('dialog[open] .orb-choice');b.click()}")
pg.wait_for_timeout(600)
pg.evaluate("()=>{const e=[...document.querySelectorAll('dialog[open] .battle-portrait')].find(x=>x.textContent.includes('ยามา'));e&&e.click()}")
pg.wait_for_timeout(500)
print(pg.evaluate("()=>({actor:G.battle.actorId,hp:G.battle.youHp,max:G.battle.youMax,busy:G.battle.commandBusy,btn:[...document.querySelectorAll('dialog[open] button')].filter(x=>x.offsetParent).map(x=>x.textContent.trim().slice(0,14))})"))
pg.wait_for_timeout(3500)
print(pg.evaluate("()=>({hp:G.battle.youHp,cands:G.battle.crewHp})"))
print([ (e['recipe'],e['special']) for e in pg.evaluate("()=>window.__fxlog")])
d=pg.evaluate("()=>window.__fxh.draws"); lg=pg.evaluate("()=>window.__fxlog")
json.dump({'draws':d,'log':lg,'state':pg.evaluate(STATE)},open(f'sc3-{tag}.json','w'))
pg.screenshot(path=f'sc3-{tag}.png')
print(errs[:5])
c.close(); b.close(); p.stop()
