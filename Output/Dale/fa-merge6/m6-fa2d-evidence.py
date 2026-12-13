#!/usr/bin/env python3
"""Dale merge6 (FA2d on main) in-game evidence. usage: BASE=http://127.0.0.1:8942/index.html [TAG=after] fa2d-evidence.py <scenario>
Plays a won fight to the last blow, then takes a screenshot of the whole page every ~100 ms and labels each with ms since the boss's KO began (DOM: .fig.foe .down / data-pose-mode=ko)."""
import importlib.util, os, sys, time, json
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
os.environ.setdefault('BASE', 'http://127.0.0.1:8942/index.html'); os.environ['CH'] = 'chromium'
TAG = os.environ.get('TAG', 'after')
spec = importlib.util.spec_from_file_location('ev', '/Users/agapae/agapae-work/AVEGEE/scripts/scene-fx-evidence.py')
ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
OUT = Path('/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge6')

ZBOSS = """()=>{G.hpMax=G.hp=400;G.level=5;G.bossReady=()=>true;const r=G.startZoneBoss(false);return r?'ok:'+G.battle.kind+':'+G.battle.foes.map(f=>f.sp+'/boss='+!!f.boss).join(','):'fail'}"""
EVT = """async([zone,key])=>{const d=await import('./src/data.js');const E=d.ZONE_EVENTS;
 G.zone=zone;G.level=3;G.hpMax=G.hp=130;G.mpMax=G.mp=60;
 if(!G.crew.some(c=>c.k==='taan'))G.hire('taan');G.zoneEvents[zone]=Object.fromEntries(E[zone].map(e=>[e.k,'cleared']));G.zoneEvents[zone][key]='pending';
 return G.startZoneEvent(key)?'ok:'+G.battle.kind+':'+G.battle.foes.map(f=>f.sp+'/boss='+!!f.boss).join(','):'fail'}"""
OPENB = """async()=>{const ui=await import('./src/ui.js');ui.openBattle(()=>{});return !!G.battle}"""
TL = """()=>{window.__tl=[];window.__tlstop=false;const t0=performance.now();window.__t0=t0;window.__wall0=Date.now();const f=()=>{
 const fs=[...document.querySelectorAll('.fig.foe')];
 window.__tl.push([Math.round(performance.now()-t0),fs.map(x=>(x.dataset.poseMode||'-')+'/'+(x.dataset.poseFrame||'')+(x.classList.contains('down')?'/down':'')).join(' | '),
  !!document.querySelector('.story-battle-overlay,.story-overlay,.story-dlg'),!!document.querySelector('[data-fin]'),G.battle?(G.battle.over||''):'nob',!!document.querySelector('.combat-arena')]);
 const o=window.__clk;if(o){const ko=window.__ko!=null?window.__ko:(fs.some(x=>x.classList.contains('down'))?(window.__ko=performance.now()):null);o.textContent=ko!=null?('KO +'+Math.round(performance.now()-ko)+' ms'):'before KO'}
 if(!window.__tlstop)requestAnimationFrame(f)};
 const c=document.createElement('div');c.setAttribute('popover','manual');c.style.cssText='position:fixed;inset:auto auto 6px 6px;margin:0;border:0;background:#000;color:#ffd24a;font:700 30px monospace;padding:4px 12px;pointer-events:none';document.body.appendChild(c);c.showPopover();window.__clk=c;window.__ko=null;
 requestAnimationFrame(f)}"""
SKIPSTORY = """()=>{const o=document.querySelector('.story-battle-overlay');if(!o)return false;const bs=[...o.querySelectorAll('button')];const s=bs.find(b=>/ข้ามฉาก/.test(b.textContent))||bs.at(-1);s&&s.click();return true}"""
ATK = """()=>{if(G.battle&&G.battle.over)return;document.querySelector('[data-prep-go]')?.click();const b=G.battle;if(b&&!b.over){b.youHp=b.youMax;for(const a of G.battleActors())if(a.id!=='you')a.morale=100}const f=[...document.querySelectorAll('dialog[open] .actor-segment')].find(e=>e.offsetParent&&e.textContent.trim().startsWith('โจมตี'));f&&f.click();setTimeout(()=>document.querySelector('dialog[open] .cam-world [data-foe-id]:not(.down)')?.click(),250);const ex=document.querySelector('dialog[open] [data-execute]');ex&&ex.click()}"""
KOSEEN = """()=>!!document.querySelector('.fig.foe.down,.fig.foe[data-pose-mode=ko]')"""
SC = {  # name: (setup, args, zone for to_zone or None)
 'yomathat-th': (ZBOSS, [], 'th'),
 'zboss-asia': (ZBOSS, [], 'asia'),
 'zboss-west': (ZBOSS, [], 'west'),
 'zboss-cyber': (ZBOSS, [], 'cyberhell'),
 'yomathat-border': (EVT, ['th', 'thBorderBoss'], None),
}
def font(sz):
    for p in ['/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Helvetica.ttc']:
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()
def sheet(shots, path, cols=3, tw=640):
    ims = []
    for ms, im in shots:
        im = im.copy(); im.thumbnail((tw, 9999)); ims.append((ms, im))
    h = max(i.height for _, i in ims) + 22; rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (cols * tw, rows * h), (20, 20, 20)); d = ImageDraw.Draw(sh); f = font(16)
    for n, (lab, im) in enumerate(ims):
        x, y = (n % cols) * tw, (n // cols) * h
        sh.paste(im, (x, y)); d.text((x + 6, y + im.height + 2), lab, fill=(255, 220, 120), font=f)
    sh.save(path)

import subprocess, shutil
VID = Path('/private/tmp/claude-501/s/353884098017/scratchpad/vid6b'); 
def run(name, w=1440, h=900):
    shutil.rmtree(VID, ignore_errors=True); VID.mkdir(parents=True)
    setup, args, zone = SC[name]
    with sync_playwright() as p:
        b, c, pg, errs, t0 = ev.boot(p, w, h, 1, False, VID)
        bad = []; pg.on('response', lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
        dbg = []; pg.on('console', lambda m: dbg.append(m.text) if m.text.startswith('[DBG]') else None)
        if zone: ev.to_zone(pg, zone)
        pg.evaluate("()=>{G.level=5;G.hpMax=G.hp=400;if(!G.crew.some(c=>c.k==='taan'))G.hire('taan');G.onChange()}")
        r = pg.evaluate(setup, args) if args else pg.evaluate(setup)
        print(name, 'setup', r)
        pg.wait_for_timeout(1000)
        pg.evaluate("()=>document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        print('openBattle', pg.evaluate(OPENB)); pg.wait_for_timeout(3000)
        for i in range(3):
            pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
        pg.evaluate("()=>document.querySelector('[data-prep-go]')?.click()"); pg.wait_for_timeout(1500)
        print('foes', pg.evaluate("()=>G.battle.foes.map(f=>[f.sp,f.hp,f.maxHp,!!f.boss])"))
        pg.evaluate("()=>{for(const f of G.battle.foes)f.hp=1}")
        pg.evaluate(TL)
        for i in range(200):
            pg.evaluate(SKIPSTORY); pg.evaluate(ATK); pg.wait_for_timeout(100)
            if pg.evaluate(KOSEEN) or pg.evaluate('()=>!G.battle'): break
        pg.wait_for_timeout(4500)
        wall0 = pg.evaluate('()=>window.__wall0')
        pg.evaluate("()=>{window.__tlstop=true}")
        tl = pg.evaluate("()=>window.__tl")
        ko = next((r_[0] for r_ in tl if '/down' in r_[1] or r_[1].startswith('ko')), None)
        close = next((r_[0] for r_ in tl if ko is not None and r_[0] > ko and not r_[5]), None)      # arena gone
        fin = next((r_[0] for r_ in tl if r_[3]), None)
        story = next((r_[0] for r_ in tl if ko is not None and r_[0] > ko and r_[2]), None)
        print(f'KO start {ko} ms | arena closed {close} ms (+{None if ko is None or close is None else close-ko}) | story overlay {story} | result button {fin} (+{None if ko is None or fin is None else fin-ko})')
        lines = []; last = None
        for r_ in tl:
            k = tuple(r_[1:])
            if k != last: lines.append(r_); last = k
        for r_ in lines[:40]: print('  ', r_)
        c.close(); b.close()
        vf = sorted(VID.glob('*.webm'))[-1]
        vt0 = (wall0 + ko) / 1000 - t0          # video second of the KO start (video clock starts at page creation)
        offs = [-400 + 280 * i for i in range(12)]
        shots = []
        for i, o in enumerate(offs):
            fp = VID / f'f{o + 1000}.png'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{max(0, vt0 + o / 1000):.3f}', '-i', str(vf), '-frames:v', '1', str(fp)], check=True)
            shots.append((f'frame {i + 1}  (video {vt0 + o / 1000:.2f}s; real clock = yellow box bottom-left)', Image.open(fp).convert('RGB')))
        sheet(shots, OUT / f'{name}-{TAG}.jpg')
        (OUT / f'{name}-{TAG}.timeline.json').write_text(json.dumps({'setup': r, 'ko_ms': ko, 'arena_closed_ms': close, 'story_ms': story, 'fin_ms': fin, 'errors': errs[:10], 'bad': bad[:10], 'timeline': lines}, ensure_ascii=False))
        print('errors', errs[:6], 'http>=400', bad[:6])
        for d_ in dbg[-25:]: print(d_)
if __name__ == '__main__':
    run(sys.argv[1], *(int(x) for x in sys.argv[2:4]))
