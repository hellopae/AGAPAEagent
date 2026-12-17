import sys, json, time
from hk import *
W=int(sys.argv[1]); H=int(sys.argv[2]); tag=sys.argv[3]; big=len(sys.argv)>4 and sys.argv[4]=='big'
SETUP = """async ([zone,big]) => {
  G.zone=zone; G.level = 5; G.hpMax = G.hp = 900; G.mpMax = G.mp = 99; if(big) G.abilities.bigFire=true;
  G.spawnSoul(); const s = G.queue[0]; s.resist = true; s.back=null; s.pure=false;
  const b = G.startBattle(s); if (!b) return 'nobattle'; b.kind='yama'; for(const f of b.foes){f.hp=f.maxHp=9999;} G.onChange(); return 'ok'; }"""
p,b,c,pg,errs=boot(W,H)
print(pg.evaluate(SETUP,['th',big])); pg.wait_for_timeout(2500)
pg.evaluate("()=>{ G.battle.kind = 'soul' }")
for _ in range(3): pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
pg.wait_for_timeout(1500)
pg.evaluate("()=>{const f=[...document.querySelectorAll('dialog[open] [data-foe-id]')].find(e=>e.getAttribute('aria-disabled')!=='true');if(f)f.click()}"); pg.wait_for_timeout(400)
pg.evaluate("()=>{const b=[...document.querySelectorAll('dialog[open] .actor-segment')].find(e=>e.textContent.includes('พลัง'));b.click()}"); pg.wait_for_timeout(500)
pg.evaluate("()=>{const b=[...document.querySelectorAll('dialog[open] .orb-choice')].find(e=>e.textContent.includes('ลูกไฟ'));b.click()}"); pg.wait_for_timeout(400)
if big: print(pg.evaluate("async()=>{const d=await import('./src/data.js');d.BATTLE.fireDmg=45;return G.controlledFireDamage(d.BATTLE.fireDmg+(G.abilities.bigFire?20:0)+8)}"))
pg.evaluate("()=>{window.__fxh.draws.length=0;window.__fxlog.length=0}")
pg.evaluate("()=>{const f=[...document.querySelectorAll('dialog[open] [data-foe-id]')].find(e=>e.getAttribute('aria-disabled')!=='true');f.click()}")
pg.wait_for_timeout(5200)
d=pg.evaluate("()=>window.__fxh.draws"); lg=pg.evaluate("()=>window.__fxlog")
print(len(d), json.dumps(pg.evaluate(STATE)))
json.dump({'draws':d,'log':lg,'state':pg.evaluate(STATE)},open(f'sc1-{tag}.json','w'))
for e in lg: print(json.dumps(e)[:600])
print(errs[:5])
c.close(); b.close(); p.stop()
