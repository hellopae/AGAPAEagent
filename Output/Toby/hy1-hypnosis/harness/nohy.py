import sys, os
os.environ['PORT']='8991'
from hk import *
p,b,c,pg,errs=boot(390,844)
reqs=[]
pg.on('request', lambda r: reqs.append(r.url.split('/')[-1].split('?')[0]) if 'tsubunova' in r.url else None)
pg.evaluate("""async () => { G.zone='th'; G.level=5; G.hpMax=G.hp=900; G.mpMax=G.mp=99; G.abilities.hypno=false; G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama'; G.onChange(); }""")
pg.wait_for_timeout(2500)
pg.evaluate("()=>{ G.battle.kind = 'soul' }")
for _ in range(3): pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
pg.wait_for_timeout(4000)
print('abilities.hypno',pg.evaluate("()=>G.abilities.hypno"),'crew',pg.evaluate("()=>G.battleCrew().map(c=>c.k)"),'tsubunova requests',reqs,errs[:2])
c.close(); b.close(); p.stop()
