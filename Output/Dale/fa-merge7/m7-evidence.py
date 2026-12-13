#!/usr/bin/env python3
"""Dale merge7 in-game evidence on main (8942). usage: m7-evidence.py <scenario> [w h]
Plays the fight, polls every foe's drawn pose (data-pose-key/mode/frame) ~every 60 ms, keeps up to N frames per (key,mode) as crops (x2), logs timeline,
and measures how long the KO lies there before the arena closes / story overlay opens."""
import importlib.util, os, sys, json, time, io
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
os.environ['BASE'] = 'http://127.0.0.1:8942/index.html'; os.environ['CH'] = 'chromium'
spec = importlib.util.spec_from_file_location('ev', '/Users/agapae/agapae-work/AVEGEE/scripts/scene-fx-evidence.py')
ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
OUT = Path('/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge7')
exec(open('/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fa2e/fa2e-evidence.py').read().split("SC = {")[0].split("os.environ['CH'] = 'chromium'")[1].split("OUT = ")[0] if False else "")
src = open('/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fa2e/fa2e-evidence.py').read()
# reuse Toby's JS snippets verbatim
ns = {}
start = src.index('PREP = '); end = src.index('SC = {')
exec(src[start:end], ns)
PREP, EVT, GUARD, OPENB, SKIPSTORY, ATK, POLL = (ns[k] for k in ['PREP','EVT','GUARD','OPENB','SKIPSTORY','ATK','POLL'])
SC = {
 'signal-th-boss':   (EVT, ['th', 'signalTh', 2], 'th'),
 'signal-asia-boss': (EVT, ['asia', 'signalAsia', 2], 'asia'),
 'signal-west-boss': (EVT, ['west', 'signalWest', 2], 'west'),
 'west4':       (EVT, ['west', 'westVampireBreach', 4], 'west'),
 'guard-west':  (GUARD, ['west'], 'west'),
 'guard-asia':  (GUARD, ['asia'], 'asia'),
}
def font(sz):
    for p in ['/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Helvetica.ttc']:
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()
def sheet(shots, path, cols=4, tw=520):
    if not shots: return
    ims = []
    for lab, im in shots:
        im = im.copy(); im.thumbnail((tw, 9999)); ims.append((lab, im))
    h = max(i.height for _, i in ims) + 22; rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (cols * tw, rows * h), (20, 20, 20)); d = ImageDraw.Draw(sh); f = font(14)
    for n, (lab, im) in enumerate(ims):
        x, y = (n % cols) * tw, (n // cols) * h
        sh.paste(im, (x, y)); d.text((x + 6, y + im.height + 3), lab, fill=(255, 220, 120), font=f)
    sh.save(path, quality=80)

DPR = int(os.environ.get('DPR','1'))
PER = int(os.environ.get('PER', '3'))
def run(name, w=1440, h=900, boss_hp=None, dur=90):
    setup, args, zone = SC[name]
    with sync_playwright() as p:
        b, c, pg, errs, t0 = ev.boot(p, w, h, DPR, False, None)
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
        foes = pg.evaluate("()=>G.battle.foes.map(f=>[f.id,f.sp,f.hp,f.maxHp,!!f.boss])"); print('foes', foes)
        if os.environ.get('BOSSHP'): pg.evaluate('(n)=>{for(const f of G.battle.foes){f.hp=f.maxHp=n}}', int(os.environ['BOSSHP']))
        if os.environ.get('BOSSLOW'): pg.evaluate('()=>{const f=G.battle.foes[0];f.hp=Math.round(f.maxHp*.4)}')
        wave0 = pg.evaluate('()=>G.battle.wave'); shots, log, cnt = [], [], {}; start = time.time(); ko_t = None; closed_t = None; story_t = None; last_ko_seen = None
        timeline = []
        while time.time() - start < dur:
            pg.evaluate(SKIPSTORY); pg.evaluate(ATK)
            for _ in range(10):
                st = pg.evaluate(POLL); now = time.time() - start
                if not st:
                    if ko_t and closed_t is None: closed_t = now
                    break
                for s in st:
                    if s['wave'] != wave0: continue
                    timeline.append((round(now, 2), s['who'], s['key'], s['mode'], s['frame'], s['down']))
                    if s['mode'] == 'ko' and ko_t is None: ko_t = now
                    kk = (s['key'], s['mode'])
                    if s['mode'] in ('attack', 'hurt', 'ko', 'group', 'heavy', 'idle') and cnt.get(kk, 0) < (PER if s['mode'] != 'idle' else 1) and (kk, s['frame']) not in cnt:
                        cnt[(kk, s['frame'])] = 1; cnt[kk] = cnt.get(kk, 0) + 1
                        bx, by, bw, bh = s['box']; cx = bx + bw / 2
                        clip = {'x': max(0, cx - 190), 'y': max(0, by - 40), 'width': 380, 'height': min(h - max(0, by - 40), bh + 90)}
                        try: im = Image.open(io.BytesIO(pg.screenshot(clip=clip, timeout=2000))).convert('RGB'); im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS) if DPR == 1 else im
                        except Exception: continue
                        shots.append((f"{s['who']} | {s['key']} {s['mode']} f{s['frame']} | ctl={s['ctl'] or '-'} green={s['look']} t={now:.1f}s", im)); log.append(s)
                if pg.evaluate("()=>!!document.querySelector('.story-battle-overlay,.story-overlay,.story-dlg')") and ko_t and story_t is None: story_t = now
                pg.wait_for_timeout(50)
            if ko_t is None and time.time() - start > float(os.environ.get('KOAFTER', '10')):
                pg.evaluate("()=>{for(const f of G.battle.foes)f.hp=Math.min(f.hp,1)}")
            if ko_t and (closed_t or story_t or pg.evaluate('()=>!G.battle||!!G.battle.over')):
                pg.wait_for_timeout(2500); break
        final = pg.evaluate(POLL); print('final', [(f['who'], f['key'], f['mode'], f['down']) for f in final])
        kos = [t for t in timeline if t[3] == 'ko']
        print('KO first seen', ko_t, 'last ko sample', kos[-1][0] if kos else None, 'story/closed', story_t, closed_t)
        sheet(shots, OUT / f'{name}{os.environ.get("SUF","")}-{w}.jpg')
        (OUT / f'{name}{os.environ.get("SUF","")}-{w}.json').write_text(json.dumps({'setup': r, 'foes': foes, 'ko_first': ko_t, 'ko_last_sample': kos[-1][0] if kos else None, 'story': story_t, 'closed': closed_t,
            'keys_modes': sorted({f"{t[2]}:{t[3]}" for t in timeline}), 'final': final, 'errors': errs[:10], 'http>=400': bad[:10], 'timeline_len': len(timeline)}, ensure_ascii=False, indent=1))
        print('shots', len(shots), 'modes seen', sorted({f"{t[2]}:{t[3]}" for t in timeline}), 'errors', errs[:6], 'http>=400', bad[:6])
        c.close(); b.close()
if __name__ == '__main__':
    run(sys.argv[1], *(int(x) for x in sys.argv[2:4]))
