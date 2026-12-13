#!/usr/bin/env python3
"""Dale merge9 T11b: open real fights on 8942 (1440x900), record foe hp/atk (after T11b multipliers), screenshot the arena, count console errors.
usage: m9-evidence.py <name>   (names: hanuman wukong arunadet westsiege)"""
import importlib.util, os, sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright
os.environ.setdefault('BASE', 'http://127.0.0.1:8942/index.html'); os.environ['CH'] = 'chromium'
spec = importlib.util.spec_from_file_location('fe', '/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge8/fa2f-evidence.py')
fe = importlib.util.module_from_spec(spec); spec.loader.exec_module(fe)
ev = fe.ev; OUT = Path(__file__).parent
SC = {'hanuman': (fe.EVT, ['th', 'sitaHanuman', 1], 'th'), 'wukong': (fe.EVT, ['asia', 'asiaWukong', 1], 'asia'),
      'arunadet': (fe.EVT, ['th', 'devaTest', 1], 'th'), 'westsiege': (fe.EVT, ['west', 'westVampireBreach', 5], 'west')}
MEM = {'hanuman':3,'wukong':3,'arunadet':2,'westsiege':3}
name = sys.argv[1]; setup, args, zone = SC[name]
with sync_playwright() as p:
    b, c, pg, errs, t0 = ev.boot(p, 1440, 900, 1, False, None)
    bad = []; pg.on('response', lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    ev.to_zone(pg, zone); pg.evaluate(fe.PREP)
    pg.evaluate("n=>{const ks=G.crew.map(c=>c.k).filter(k=>k!=='guide');G.party.members=ks.slice(0,n);G.onChange()}", MEM[name])
    print(name, 'setup', pg.evaluate(setup, args))
    pg.wait_for_timeout(1000); pg.evaluate("()=>document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
    pg.evaluate(fe.OPENB); pg.wait_for_timeout(2500)
    for i in range(6):
        pg.evaluate(fe.SKIPSTORY); pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(400)
    pg.evaluate("()=>document.querySelector('[data-prep-go]')?.click()"); pg.wait_for_timeout(1500)
    info = pg.evaluate("()=>({kind:G.battle.kind,wave:G.battle.wave,party:G.battle.balance&&G.battle.balance.partySize,bal:G.battle.balance,foes:G.battle.foes.map(f=>({sp:f.sp,boss:!!f.boss,hp:f.hp,maxHp:f.maxHp,atk:f.atk}))})")
    print(json.dumps(info, ensure_ascii=False))
    pg.screenshot(path=str(OUT / f'{name}-1440.jpg'), type='jpeg', quality=82)
    # play 3 rounds of attacks so the fight is really running
    for _ in range(6):
        pg.evaluate(fe.SKIPSTORY); pg.evaluate(fe.ATK); pg.wait_for_timeout(1800)
    after = pg.evaluate("()=>G.battle?({turn:G.battle.turn,over:G.battle.over,foes:G.battle.foes.map(f=>f.hp)}):null")
    print('after', after); print('errors', len(errs), errs[:5]); print('http>=400', bad[:5])
    (OUT / f'{name}.json').write_text(json.dumps({'info': info, 'after': after, 'errors': errs, 'http_bad': bad}, ensure_ascii=False, indent=1))
    c.close(); b.close()
