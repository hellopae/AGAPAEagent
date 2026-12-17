import sys, json, time
from hk import *
W=int(sys.argv[1]); H=int(sys.argv[2]); tag=sys.argv[3]; skill=sys.argv[4]; kind=sys.argv[5]  # kind: heavyHit|groupHit
SETUP = """async ([zone,skill,kind]) => {
  G.zone=zone; G.level = 5; G.hpMax = G.hp = 9000; G.mpMax = G.mp = 99;
  G.spawnSoul(); const s = G.queue[0]; s.resist = true; s.back=null; s.pure=false;
  const b = G.startBattle(s); if (!b) return 'nobattle'; b.kind='yama';
  for(const f of b.foes){f.hp=f.maxHp=99999; f.skills=[{id:skill,kind,warn:1,power:.5,name:skill,when:{firstAct:1,everyActs:1}}];}
  G.onChange(); return 'ok'; }"""
p,b,c,pg,errs=boot(W,H)
print(pg.evaluate(SETUP,[sys.argv[6] if len(sys.argv)>6 else 'cyberhell',skill,kind])); pg.wait_for_timeout(2500)
pg.evaluate("()=>{ G.battle.kind = 'soul' }")
for _ in range(3): pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
pg.wait_for_timeout(1500)
pg.evaluate("()=>{window.__fxh.draws.length=0;window.__fxlog.length=0}")
print('buttons',pg.evaluate("()=>[...document.querySelectorAll('dialog[open] button, dialog[open] .actor-segment')].filter(x=>x.offsetParent).map(x=>x.textContent.trim().slice(0,14))"))
for turn in range(4):
    pg.evaluate("()=>{const e=[...document.querySelectorAll('dialog[open] button, dialog[open] .actor-segment, dialog[open] .orb-choice')].find(x=>x.offsetParent&&x.textContent.trim().startsWith('ป้องกัน'));e&&e.click()}")
    pg.wait_for_timeout(4500)
    print(turn,[ (e['recipe'],e['special']) for e in pg.evaluate("()=>window.__fxlog")])
d=pg.evaluate("()=>window.__fxh.draws"); lg=pg.evaluate("()=>window.__fxlog")
json.dump({'draws':d,'log':lg,'state':pg.evaluate(STATE)},open(f'sc2-{tag}.json','w'))
pg.screenshot(path=f'sc2-{tag}.png')
print(errs[:5])
c.close(); b.close(); p.stop()
