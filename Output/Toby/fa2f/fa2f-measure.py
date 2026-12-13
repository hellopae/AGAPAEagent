#!/usr/bin/env python3
"""Toby FA2f: on-screen size of every controlled teammate, standing vs each drawn pose.  usage: BASE=http://127.0.0.1:8982/index.html fa2f-measure.py <scenario> [tag]
For each foe figure (and the allied Van Helsing when he fights beside Yama) it polls the pose canvas (.combat-pose-atlas): visible alpha box (CSS px) of the drawn frame, next to the
standing picture's own visible box (battleSpriteRect = the `foot` mountCombatSprites scales from).  Writes <scenario>-<tag>-measure.json and prints a table."""
import importlib.util, os, sys, json, time
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('fe', HERE / 'fa2f-evidence.py'); fe = importlib.util.module_from_spec(spec); spec.loader.exec_module(fe)
ev = fe.ev
MEAS = """async()=>{const bs=await import('./src/battle-scale.js');const out=[];
 for(const root of document.querySelectorAll('.fig.foe, .battle-squad [data-crew-pick]:not(.battle-portrait)')){
  const img=root.querySelector(':scope > img:not(.fx)');const cv=root.querySelector(':scope > canvas.combat-pose-atlas');if(!img)continue;
  const side=root.classList.contains('foe')?'foe':'team';
  let foot=null;try{const r=await bs.battleSpriteRect(img);if(r)foot={h:r.b-r.t,b:r.b,w:r.r-r.l,x:(r.l+r.r)/2}}catch(e){}
  let vis=null;
  if(cv&&cv.width&&cv.style.height&&root.dataset.poseMode){const c=cv.getContext('2d');const d=c.getImageData(0,0,cv.width,cv.height).data;let t=cv.height,b=-1,l=cv.width,r=-1;
   for(let y=0;y<cv.height;y++)for(let x=0;x<cv.width;x++)if(d[(y*cv.width+x)*4+3]>40){if(y<t)t=y;if(y>b)b=y;if(x<l)l=x;if(x>r)r=x}
   if(b>=0){const s=parseFloat(cv.style.height)/cv.height;const cr=cv.getBoundingClientRect();const st=cv.getBoundingClientRect();
    vis={h:(b+1-t)*s,w:(r+1-l)*s,bottom:cr.top+(b+1)*s}}}
  out.push({side,id:root.dataset.foeId||root.dataset.crewPick||'',key:root.dataset.poseKey||'',mode:root.dataset.poseMode||'',frame:root.dataset.poseFrame||'',foot,vis,down:root.classList.contains('down')})}
 return out}"""
def run(name, tag='x', w=1440, h=900, secs=60):
    setup, args, zone = fe.SC[name]
    rows = []
    with sync_playwright() as p:
        b, c, pg, errs, t0 = ev.boot(p, w, h, 1, False, None)
        ev.to_zone(pg, zone); pg.evaluate(fe.PREP)
        print(name, pg.evaluate(setup, args))
        pg.wait_for_timeout(1000); pg.evaluate("()=>document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        pg.evaluate(fe.OPENB); pg.wait_for_timeout(2500)
        for i in range(6):
            pg.evaluate(fe.SKIPSTORY); pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(400)
        pg.evaluate("()=>document.querySelector('[data-prep-go]')?.click()"); pg.wait_for_timeout(1200)
        wave0 = pg.evaluate('()=>G.battle.wave'); start = time.time(); ko = False; seen = set()
        while time.time() - start < secs:
            pg.evaluate(fe.SKIPSTORY); pg.evaluate(fe.ATK)
            for _ in range(10):
                if pg.evaluate('()=>G.battle?G.battle.wave:0') != wave0: break
                for r in pg.evaluate(MEAS):
                    k = (r['side'], r['id'], r['key'], r['mode'], r['frame'])
                    if r['vis'] and r['foot'] and k not in seen: seen.add(k); rows.append(r)
                pg.wait_for_timeout(60)
            if not ko and time.time() - start > 6: pg.evaluate("()=>{for(const f of G.battle.foes)f.hp=Math.min(f.hp,1)}"); ko = True
            if pg.evaluate('()=>!G.battle||!!G.battle.over||G.battle.wave!=%d' % wave0): break
        pg.wait_for_timeout(2500)
        for r in pg.evaluate(MEAS):
            k = (r['side'], r['id'], r['key'], r['mode'], r['frame'])
            if r['vis'] and r['foot'] and k not in seen: seen.add(k); rows.append(r)
        c.close(); b.close()
    (HERE / f'{name}-{tag}-measure.json').write_text(json.dumps(rows, indent=1))
    by = {}
    for r in rows: by.setdefault((r['side'], r['key']), []).append(r)
    print('side key | standing foot.h | per mode: visible h (ratio to foot.h)  [ko: w]')
    for (side, key), L in sorted(by.items()):
        foot = L[0]['foot']['h']; cells = {}
        for r in L: cells.setdefault(r['mode'], []).append(r['vis'])
        a0 = [r for r in L if r['mode'] == 'attack' and r['frame'] in ('0', '6', '12', '18')]   # first frame of the attack sheet (a ready pose, ~standing)
        txt = ' | '.join(f"{m}: " + (f"w{max(v['w'] for v in vs):.0f}/{foot:.0f}={max(v['w'] for v in vs)/foot:.2f} h{max(v['h'] for v in vs):.0f}" if m == 'ko' else f"h{min(v['h'] for v in vs):.0f}-{max(v['h'] for v in vs):.0f} ({min(v['h'] for v in vs)/foot:.2f}-{max(v['h'] for v in vs)/foot:.2f})") for m, vs in cells.items())
        print(f'{side} {key} | foot.h {foot:.0f} | {txt}')
if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'x')
