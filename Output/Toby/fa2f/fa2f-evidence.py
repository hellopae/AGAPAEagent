#!/usr/bin/env python3
"""Toby FA2f in-game evidence (1440x900 by default). usage: BASE=http://127.0.0.1:8982/index.html fa2e-evidence.py <scenario> [w h]
Plays a controlled-crew fight, polls every foe's drawn pose (data-pose-key / mode / frame) and takes an arena screenshot whenever a foe shows a NEW attack / hurt / ko frame.
Writes <scenario>.jpg (sheet), <scenario>.json (pose log, errors) into Output/Toby/fa2f/."""
import importlib.util, os, sys, json, time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
os.environ.setdefault('BASE', 'http://127.0.0.1:8982/index.html'); os.environ['CH'] = 'chromium'
spec = importlib.util.spec_from_file_location('ev', '/Users/agapae/agapae-work/.toby-worktrees/fa2f/scripts/scene-fx-evidence.py')
ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
OUT = Path('/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fa2f')

PREP = "()=>{G.level=5;G.hpMax=G.hp=400;G.mpMax=G.mp=80;for(const k of ['taan','plerng','kan'])if(!G.crew.some(c=>c.k===k))G.hire(k);G.onChange()}"
EVT = """async([zone,key,wave])=>{const d=await import('./src/data.js');const E=d.ZONE_EVENTS;G.zone=zone;
 G.zoneEvents[zone]=Object.fromEntries(E[zone].map(e=>[e.k,'cleared']));G.zoneEvents[zone][key]='pending';
 const sa=Object.assign({},await import('./src/seized-keys.js'),await import('./src/signal-arc.js'));const se=E[zone].find(e=>e.k===key);
 if(se&&se.signal){G.zoneEvents.cyberhell=Object.fromEntries(E.cyberhell.map(e=>[e.k,'cleared']));for(const z of ['th','asia','west'])G.zoneEvents[z]=Object.assign(G.zoneEvents[z]||{},Object.fromEntries(E[z].map(e=>[e.k,e.k===key?'pending':'cleared'])));G.zoneEvents[zone][key]='pending';
  for(const k of Object.keys(sa.Z4G_KEYS.guardFreed||{}))G.storySeen[sa.Z4G_KEYS.guardFreed[k]]=true;G.storySeen[sa.signalStory?sa.signalStory(key,'open'):'']=true;G.signalChoices[key]='rush';}
 const r=G.startZoneEvent(key,'rush');if(!r)return 'fail';
 if(wave>1){const b=G.battle;for(let w=1;w<wave;w++){b.foes.forEach(f=>f.hp=0);b.pendingWave=b.wave+1;G.advanceZoneEventWave(true)}}
 return 'ok:'+G.battle.kind+':w'+G.battle.wave+':'+G.battle.foes.map(f=>f.sp+'/hyp='+!!f.hypno+'/ctl='+!!f.controlled+'/boss='+!!f.boss).join(',')}"""
GUARD = """async([zone])=>{const d=await import('./src/data.js');const sa=await import('./src/seized-keys.js');const E=d.ZONE_EVENTS;G.zone=zone;const ev=E[zone].find(e=>e.returnGuard);
 G.returnGuardAtGate=()=>true;G.zoneEvents[zone]=Object.fromEntries(E[zone].map(e=>[e.k,'cleared']));G.zoneEvents[zone][ev.k]='pending';G.storySeen[sa.Z4G_KEYS.guardStory[zone]]=true;
 const r=G.startZoneEvent(ev.k);return r?'ok:'+G.battle.kind+':'+G.battle.foes.map(f=>f.sp+'/hyp='+!!f.hypno).join(','):'fail'}"""
OPENB = """async()=>{const ui=await import('./src/ui.js');ui.openBattle(()=>{});return !!G.battle}"""
SKIPSTORY = """()=>{const o=document.querySelector('.story-battle-overlay');if(!o)return false;const bs=[...o.querySelectorAll('button')];const s=bs.find(b=>/ข้ามฉาก/.test(b.textContent))||bs.at(-1);s&&s.click();return true}"""
ATK = """()=>{if(G.battle&&G.battle.over)return;document.querySelector('[data-prep-go]')?.click();const b=G.battle;if(b&&!b.over){b.youHp=b.youMax;for(const a of G.battleActors())if(a.id!=='you')a.morale=100}const f=[...document.querySelectorAll('dialog[open] .actor-segment')].find(e=>e.offsetParent&&e.textContent.trim().startsWith('โจมตี'));f&&f.click();setTimeout(()=>document.querySelector('dialog[open] .cam-world [data-foe-id]:not(.down)')?.click(),250);const ex=document.querySelector('dialog[open] [data-execute]');ex&&ex.click()}"""
POLL = """()=>[...document.querySelectorAll('.fig.foe')].map(x=>({id:x.dataset.foeId,who:(x.querySelector('.plate b')||{}).textContent,ctl:x.dataset.controlled||'',look:x.classList.contains('signal-controlled'),key:x.dataset.poseKey||'',mode:x.dataset.poseMode||'',frame:x.dataset.poseFrame||'',down:x.classList.contains('down'),box:(()=>{const r=x.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})(),wave:G.battle?G.battle.wave:0}))"""
SC = {  # name: (setup js, args, zone, extra foe hp tweak, shortHp)
 'west4':       (EVT, ['west', 'westVampireBreach', 4], 'west'),
 'signal-asia': (EVT, ['asia', 'signalAsia', 1], 'asia'),
 'signal-th':   (EVT, ['th', 'signalTh', 1], 'th'),
 'guard-west':  (GUARD, ['west'], 'west'),
 'guard-asia':  (GUARD, ['asia'], 'asia'),
 'guard-th':    (GUARD, ['th'], 'th'),
 'signal-west': (EVT, ['west', 'signalWest', 1], 'west'),
}
def font(sz):
    for p in ['/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Helvetica.ttc']:
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()
def sheet(shots, path, cols=3, tw=640):
    if not shots: return
    ims = []
    for lab, im in shots:
        im = im.copy(); im.thumbnail((tw, 9999)); ims.append((lab, im))
    h = max(i.height for _, i in ims) + 22; rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (cols * tw, rows * h), (20, 20, 20)); d = ImageDraw.Draw(sh); f = font(15)
    for n, (lab, im) in enumerate(ims):
        x, y = (n % cols) * tw, (n // cols) * h
        sh.paste(im, (x, y)); d.text((x + 6, y + im.height + 3), lab, fill=(255, 220, 120), font=f)
    sh.save(path, quality=82)

def run(name, w=1440, h=900, max_shots=24, ko_after=6.0):
    setup, args, zone = SC[name]
    with sync_playwright() as p:
        b, c, pg, errs, t0 = ev.boot(p, w, h, 1, False, None)
        bad = []; pg.on('response', lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
        ev.to_zone(pg, zone)
        pg.evaluate(PREP)
        r = pg.evaluate(setup, args); print(name, 'setup', r)
        pg.wait_for_timeout(1000)
        pg.evaluate("()=>document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        print('openBattle', pg.evaluate(OPENB)); pg.wait_for_timeout(2500)
        for i in range(6):
            pg.evaluate(SKIPSTORY); pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(400)
        pg.evaluate("()=>document.querySelector('[data-prep-go]')?.click()"); pg.wait_for_timeout(1200)
        foes = pg.evaluate("()=>G.battle.foes.map(f=>[f.id,f.sp,f.hp,f.maxHp])"); print('foes', foes)
        arena = pg.locator('.combat-arena').first
        wave0 = pg.evaluate('()=>G.battle.wave'); shots, log, seen = [], [], set(); start = time.time(); ko_phase = False
        while time.time() - start < 70 and len(shots) < max_shots:
            pg.evaluate(SKIPSTORY); pg.evaluate(ATK)
            for _ in range(12):
                st = pg.evaluate(POLL)
                if not st: break
                for s in st:
                    k = (s['id'], s['mode'], s['frame'], s['down'])
                    if s['mode'] in ('attack', 'hurt', 'ko') and k not in seen and len(shots) < max_shots:
                        seen.add(k)
                        if wave0 is not None and s['wave'] != wave0: continue
                        bx, by, bw, bh = s['box']; cx = bx + bw / 2
                        clip = {'x': max(0, cx - 170), 'y': max(0, by - 40), 'width': 340, 'height': min(h - max(0, by - 40), bh + 90)}
                        try: im = Image.open(__import__('io').BytesIO(pg.screenshot(clip=clip, timeout=2000))).convert('RGB'); im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
                        except Exception: continue
                        shots.append((f"{s['who']} | {s['key']} {s['mode']} f{s['frame']} | ctl={s['ctl'] or '-'} greenLook={s['look']}", im)); log.append(s)
                pg.wait_for_timeout(70)
            if not ko_phase and time.time() - start > ko_after:      # let the team beat them down so a KO shows too
                pg.evaluate("()=>{for(const f of G.battle.foes)f.hp=Math.min(f.hp,1)}"); ko_phase = True
            if pg.evaluate('()=>!G.battle||!!G.battle.over') and pg.evaluate("()=>!document.querySelector('.fig.foe:not(.down)')"): 
                pg.wait_for_timeout(2500)
                for s in pg.evaluate(POLL):
                    k = (s['id'], s['mode'], s['frame'], s['down'])
                    if s['mode'] == 'ko' and k not in seen:
                        seen.add(k); bx, by, bw, bh = s['box']; cx = bx + bw / 2; im = Image.open(__import__('io').BytesIO(pg.screenshot(clip={'x': max(0, cx - 170), 'y': max(0, by - 40), 'width': 340, 'height': min(h - max(0, by - 40), bh + 90)}))).convert('RGB'); shots.append((f"{s['who']} | {s['key']} {s['mode']} f{s['frame']} (lying)", im.resize((im.width * 2, im.height * 2), Image.LANCZOS))); log.append(s)
                break
        final = pg.evaluate(POLL); print('final', final)
        sheet(shots, OUT / f'{name}-{w}.jpg', cols=4, tw=680)
        (OUT / f'{name}-{w}.json').write_text(json.dumps({'setup': r, 'foes': foes, 'final': final, 'poses': log, 'errors': errs[:10], 'http>=400': bad[:10]}, ensure_ascii=False, indent=1))
        print('shots', len(shots), 'errors', errs[:6], 'http>=400', bad[:6])
        c.close(); b.close()
if __name__ == '__main__':
    run(sys.argv[1], *(int(x) for x in sys.argv[2:4]))
