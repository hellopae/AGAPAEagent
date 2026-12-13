#!/usr/bin/env python3
"""FA2 browser evidence: real game at 390x844, fixture records injected by a route (the repo manifest is never touched)."""
import importlib.util, json, os, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
os.environ.setdefault('BASE', 'http://127.0.0.1:8961/index.html')
spec = importlib.util.spec_from_file_location('ev', '/Users/agapae/agapae-work/AVEGEE/scripts/scene-fx-evidence.py'); ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
CASE = sys.argv[2]; FIX = sys.argv[3] == 'fix'

def fixture(real):
    s = real['sprites']
    def borrow(src, mode_from, mode, face=-1, **ex):
        r = json.loads(json.dumps(s[src])); m = r['modes'][mode_from]; m = {**m, **ex}
        return {**r, 'modes': {mode: m}, 'face': face}
    add = {}
    # mob-pret: every mode borrowed from Taan (drawn facing right -> face -1 = mirrored)
    add['foe:mob-pret:attack'] = borrow('crew:th:taan', 'attack', 'attack', contact=3)
    add['foe:mob-pret:hurt'] = borrow('crew:th:taan', 'hurt', 'hurt')
    add['foe:mob-pret:heavy'] = borrow('crew:th:kan', 'attack', 'heavy', contact=3)
    add['foe:mob-pret:group'] = borrow('crew:th:dam', 'attack', 'group', contact=4)
    add['foe:mob-pret:ko'] = borrow('crew:th:taan:ko', 'ko', 'ko')
    add['foe:soul-pol:attack'] = borrow('crew:th:boon', 'attack', 'attack', contact=3)
    add['foe:soul-pol:hurt'] = borrow('crew:th:boon', 'hurt', 'hurt')
    add['foe:soul-pol:group'] = borrow('crew:th:plerng', 'attack', 'group', contact=4)
    add['foe:soul-pol:heavy'] = borrow('crew:th:kan', 'attack', 'heavy', contact=3)
    add['foe:soul-pol:ko'] = borrow('crew:th:kan:ko', 'ko', 'ko')
    add['boss:th:zone-boss:group'] = borrow('boss:th:zone-boss', 'attack', 'group', face=1, contact=4)
    add['boss:th:zone-boss:ko'] = borrow('crew:th:guard:ko', 'ko', 'ko')
    return {**real, 'sprites': {**s, **add}}

TIMELINE = """()=>{if(window.__tl)return;window.__tl=[];const t0=performance.now();setInterval(()=>{const b=G.battle;const roots=[...document.querySelectorAll('.fig.foe')];
 window.__tl.push({t:Math.round(performance.now()-t0),foes:roots.map(r=>({id:r.dataset.foeId,mode:r.dataset.poseMode||null,key:r.dataset.poseKey||null,frame:r.dataset.poseFrame||null,down:r.classList.contains('down'),koAtlas:r.classList.contains('foe-ko-atlas'),koFallback:r.classList.contains('foe-ko-fallback'),
  img:(r.querySelector('img:not(.fx)')||{}).getAttribute&&r.querySelector('img:not(.fx)').getAttribute('src'),imgOpacity:(r.querySelector('img:not(.fx)')||{style:{}}).style.opacity,standing:r.dataset.standingSrc,canvases:r.querySelectorAll('canvas.combat-pose-atlas').length})),
  notice:b&&b.skillNotice?{id:b.skillNotice.skillId,phase:b.skillNotice.phase,foe:b.skillNotice.foeId}:null,ult:b&&b.ultimate?{skill:b.ultimate.skill||null,noCard:!!b.ultimate.noCard}:null,hp:b&&b.foes?b.foes.map(f=>Math.round(f.hp)):null,over:b&&b.over,card:!!document.querySelector('.action-cutscene'),
  fx:(window.__fxlog||[]).slice(-1)[0]||null})},50)}"""
ATK = "()=>{document.querySelector('[data-prep-go]')?.click();[...document.querySelectorAll('.actor-segment')].find(b=>b.offsetParent&&b.textContent.trim().startsWith('โจมตี'))?.click()}"
FOE = "()=>{document.querySelector('.cam-world [data-foe-id]:not(.down)')?.click()}"

def summarise(tl):
    """collapse the timeline into (mode,key) runs for each foe"""
    out = {}
    for fr in tl:
        for i, f in enumerate(fr['foes']):
            run = out.setdefault(i, [])
            tag = (f['mode'], f['key'], f['down'], f['koAtlas'], f['koFallback'], f['imgOpacity'], f['canvases'])
            if not run or run[-1][1] != tag: run.append([fr['t'], tag, fr['notice'], fr['ult'], fr['card']])
    return out

with sync_playwright() as p:
    b, c, pg, errs, t0 = ev.boot(p, 390, 844, 1, False, None)
    if FIX:
        real = json.load(open('/Users/agapae/agapae-work/.toby-worktrees/fa2/img/combat-animation-v1/manifest.json'))
        fx = json.dumps(fixture(real))
        INJ = "async(add)=>{const m=await import('./src/combat-sprites.js');await m.whenPoseCatalogReady();Object.assign(m.loadPoseCatalog(),add)}"
        FIXADD = {k:v for k,v in fixture(real)['sprites'].items() if k not in real['sprites']}
    ev.to_zone(pg, 'th')
    pg.evaluate("()=>{G.level=5;G.hpMax=G.hp=400;if(!G.crew.some(c=>c.k==='taan'))G.hire('taan');G.onChange()}")
    if CASE == 'mob':
        ev.open_battle(pg, 600, 900, '', None)
    elif CASE == 'soul':
        ev.open_trial(pg, None)
        pg.evaluate("""()=>{const s=G.queue[0];s.case='pol';s.sp='soul-pol';s.resist=true;s.beaten=false;s.pure=false;s.name='นักการเมืองใหญ่';G.onChange();document.querySelectorAll('dialog[open]').forEach(d=>d.close())}""")
        pg.wait_for_timeout(600); pg.evaluate("()=>document.querySelector('#hud-trial').click()"); pg.wait_for_timeout(2500)
        for lab in ['ที่ไหน', 'ใครคุม', 'ระดับทัณฑ์']:
            pg.evaluate("l=>{[...document.querySelectorAll('dialog[open] button')].find(b=>b.offsetParent&&b.textContent.trim().startsWith(l))?.click()}", lab); pg.wait_for_timeout(500)
            pg.evaluate("()=>{[...document.querySelectorAll('dialog[open] .orb-choice')].find(b=>b.offsetParent&&!b.disabled)?.click()}"); pg.wait_for_timeout(500)
        pg.evaluate("()=>document.querySelector('#t-go')?.click()"); pg.wait_for_timeout(2500)
    elif CASE == 'boss':
        ev.open_battle(pg, 600, 900, '', None)
        print(pg.evaluate("""async()=>{const d=await import('./src/boss-skills-data.js');const b=G.battle;const f=b.foes[0];f.sp='zone-boss';b.sp='zone-boss';b.who='ยมราชพี่ใหญ่';f.boss=true;f.who='ยมราชพี่ใหญ่';f.name='ยมราชพี่ใหญ่';f.skills=d.bossSkillsFor('yomathat');b.kind='zoneBoss';b.zone='th';G.onChange();return f.skills.map(s=>[s.id,s.kind,s.noCard])}"""))
        pg.wait_for_timeout(1500)
    pg.evaluate("()=>document.querySelectorAll('dialog[open] [data-prep-go]').forEach(b=>b.click())"); pg.wait_for_timeout(1500)
    print('battle open:', pg.evaluate("()=>!!G.battle&&G.battle.kind"), 'foes', pg.evaluate("()=>G.battle&&G.battle.foes.map(f=>[f.id,f.sp,f.hp,(f.skills||[]).map(s=>s.id)])"))
    if FIX: pg.evaluate(INJ, FIXADD)
    print('catalog has foe:mob-pret:attack:', pg.evaluate("async()=>{const m=await import('./src/combat-sprites.js');await m.whenPoseCatalogReady();const c=m.loadPoseCatalog();return c?!!c['foe:mob-pret:attack']:'nocat'}"))
    pg.evaluate("()=>{const b=G.battle;b.youHp=b.youMax=99999;for(const f of b.foes){f.maxHp=4000;f.hp=2200;f.atk=[3,5]}}")
    pg.evaluate(TIMELINE)
    pg.screenshot(path=str(OUT / f'{CASE}-{"fix" if FIX else "base"}-00-start.png'))
    shots = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    seen = set()
    pg.evaluate("()=>document.querySelector('[data-prep-go]')?.click()"); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{const b=G.battle;b.youHp=b.youMax=99999;for(const f of b.foes){f.maxHp=4000;f.hp=2200;f.atk=[3,5]}}")
    for rnd in range(shots):
        pg.evaluate(ATK); pg.wait_for_timeout(350); pg.evaluate(FOE)
        for k in range(28):
            pg.wait_for_timeout(120)
            md = pg.evaluate("()=>{const r=document.querySelector('.fig.foe');return r?r.dataset.poseMode||null:null}")
            if md and md not in seen:
                seen.add(md); pg.screenshot(path=str(OUT / f'{CASE}-{"fix" if FIX else "base"}-mode-{md}.png'))
            if k in (3, 7): pg.screenshot(path=str(OUT / f'{CASE}-{"fix" if FIX else "base"}-r{rnd:02d}-{k}.png'))
            if pg.evaluate("()=>!!document.querySelector('.actor-segment')&&![...document.querySelectorAll('.fig.foe')].some(f=>f.classList.contains('struck'))&&!document.querySelector('.action-cutscene')&&G.battle&&!G.battle.commandBusy") and k > 16: break
        if pg.evaluate("()=>!G.battle||!!G.battle.over"): break
    if os.environ.get('KILL'):
        pg.evaluate("()=>{G.battle.foes.forEach(f=>{f.hp=1})}")
        pg.evaluate(ATK); pg.wait_for_timeout(350); pg.evaluate(FOE)
        for i in range(10):
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT / f'{CASE}-{"fix" if FIX else "base"}-kill-{i}.png'))
        print('after kill:', pg.evaluate("()=>[G.battle&&G.battle.over,...[...document.querySelectorAll('.fig.foe')].map(r=>({cls:r.className,img:r.querySelector('img:not(.fx)').getAttribute('src'),op:r.querySelector('img:not(.fx)').style.opacity,standing:r.dataset.standingSrc,mode:r.dataset.poseMode,key:r.dataset.poseKey,frame:r.dataset.poseFrame}))]"))
    tl = pg.evaluate("()=>window.__tl")
    json.dump(tl, open(OUT / f'{CASE}-{"fix" if FIX else "base"}-timeline.json', 'w'))
    for i, run in summarise(tl).items():
        print('foe', i)
        for r in run: print('  ', r[0], r[1], r[2], r[3], 'card' if r[4] else '')
    print('fx recipes played:', pg.evaluate("async()=>{const m=await import('./src/battle-fx.js');return (m.fxStats().log||[])}"))
    print('errors:', [e for e in errs if 'favicon' not in e][:6])
    b.close()
