#!/usr/bin/env python3
"""Toby FA2f: Van Helsing (return-gate fight, west) idle vs attack facing, DPR 3 close-ups.  BASE=http://127.0.0.1:8982/index.html fa2f-facing.py [tag]
Clips the foe figure `crew:west:guard` while it plays idle (before it moves), then every new attack frame, then ko.  Writes guard-west-facing-<tag>.png (labelled sheet)."""
import importlib.util, sys, time, io
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('fe', HERE / 'fa2f-evidence.py'); fe = importlib.util.module_from_spec(spec); spec.loader.exec_module(fe)
ev = fe.ev
from playwright.sync_api import sync_playwright
POS = """()=>{const r=[...document.querySelectorAll('.fig.foe')].find(x=>(x.dataset.poseKey||'')==='crew:west:guard');if(!r)return null;const b=r.getBoundingClientRect();
 return {mode:r.dataset.poseMode,frame:r.dataset.poseFrame,box:[b.x,b.y,b.width,b.height]}}"""
def run(tag):
    shots = []; seen = set()
    with sync_playwright() as p:
        b, c, pg, errs, t0 = ev.boot(p, 1440, 900, 3, False, None)
        ev.to_zone(pg, 'west'); pg.evaluate(fe.PREP); print(pg.evaluate(fe.GUARD, ['west']))
        pg.wait_for_timeout(1000); pg.evaluate("()=>document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        pg.evaluate(fe.OPENB); pg.wait_for_timeout(2500)
        for i in range(6):
            pg.evaluate(fe.SKIPSTORY); pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(400)
        pg.evaluate("()=>document.querySelector('[data-prep-go]')?.click()"); pg.wait_for_timeout(1500)
        def clip(label):
            s = pg.evaluate(POS)
            if not s: return False
            bx, by, bw, bh = s['box']; cx = bx + bw / 2
            im = Image.open(io.BytesIO(pg.screenshot(clip={'x': max(0, cx - 110), 'y': max(0, by - 20), 'width': 220, 'height': bh + 20}))).convert('RGB')
            shots.append((f"{label}: {s['mode']} f{s['frame']}", im)); return True
        for _ in range(40):
            s = pg.evaluate(POS)
            if s and s['mode'] == 'idle': clip('idle'); break
            pg.wait_for_timeout(100)
        start = time.time()
        while time.time() - start < 60 and len(shots) < 9:
            pg.evaluate(fe.SKIPSTORY); pg.evaluate(fe.ATK)
            for _ in range(14):
                s = pg.evaluate(POS)
                if s and (s['mode'], s['frame']) not in seen and s['mode'] in ('attack', 'idle', 'ko') and (s['mode'] != 'idle' or ('idle2' not in seen)):
                    seen.add((s['mode'], s['frame']))
                    if s['mode'] == 'idle': seen.add('idle2')
                    clip('later')
                pg.wait_for_timeout(60)
            if pg.evaluate('()=>!G.battle||!!G.battle.over'): break
        c.close(); b.close()
    W = sum(i.width for _, i in shots); H = max(i.height for _, i in shots) + 24
    sh = Image.new('RGB', (W, H), (24, 26, 36)); d = ImageDraw.Draw(sh); x = 0
    for lab, im in shots: sh.paste(im, (x, 0)); d.text((x + 6, im.height + 4), lab, fill=(255, 220, 120)); x += im.width
    sh.save(HERE / f'guard-west-facing-{tag}.png'); print('shots', len(shots), sh.size)
run(sys.argv[1] if len(sys.argv) > 1 else 'x')
