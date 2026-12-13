#!/usr/bin/env python3
"""Dale merge6 in-game evidence: 8942, 1440x900. usage: m6.py <scenario>"""
import importlib.util, os, sys, time, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
os.environ.setdefault('BASE','http://127.0.0.1:8942/index.html'); SUF=os.environ.get('SUF','')
os.environ['CH'] = 'chromium'
spec = importlib.util.spec_from_file_location('ev', '/Users/agapae/agapae-work/AVEGEE/scripts/scene-fx-evidence.py')
ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
OUT = Path('/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge6'); OUT.mkdir(parents=True, exist_ok=True)

EVT = """async([zone,key])=>{const d=await import('./src/data.js');const E=d.ZONE_EVENTS;if(key==='returnWaterCave'){const e0=E.west.find(e=>e.k===key);e0.returnCave=false}   // test only: skip the story prerequisites of the cave fight
 G.zone=zone;G.level=3;G.hpMax=G.hp=130;G.mpMax=G.mp=60;
 if(!G.crew.some(c=>c.k==='taan'))G.hire('taan');G.zoneEvents[zone]=Object.fromEntries(E[zone].map(e=>[e.k,'cleared']));G.zoneEvents[zone][key]='pending';
 return G.startZoneEvent(key)?'ok:'+G.battle.foes.map(f=>f.sp).join(','):'fail'}"""
SOUL = """([sp])=>{while(!G.queue.some(s=>s.resist))G.spawnSoul();const s=G.queue.find(s=>s.resist);G.hpMax=G.hp=130;if(!G.startBattle(s))return 'fail';
 return 'ok:'+G.battle.foes.map(f=>f.sp).join(',')+' who='+G.battle.who}"""
MOB = """([kind])=>{G.hpMax=G.hp=130;G.mobs.push({id:901,x:G.player.x,y:G.player.y,hp:30,kind});return G.startMobBattle(G.mobs.length-1)?'ok:'+G.battle.foes.map(f=>f.sp).join(','):'fail'}"""
ZBOSS = """()=>{G.hpMax=G.hp=130;G.level=5;G.bossReady=()=>true;const r=G.startZoneBoss('alert');return r?'ok:'+G.battle.foes.map(f=>f.sp).join(','):'fail'}"""
OPENB = """async()=>{const ui=await import('./src/ui.js');ui.openBattle(()=>{});return !!G.battle}"""
TL = """()=>{window.__tl=[];window.__tlstop=false;const t0=performance.now();const f=()=>{
 const fs=[...document.querySelectorAll('.fig.foe')];const foe=fs[0];
 window.__tl.push([Math.round(performance.now()-t0),fs.map(x=>(x.dataset.poseMode||'-')+'/'+(x.dataset.poseFrame||'')+(x.classList.contains('down')?'/down':'')).join(' | '),
  foe?(foe.dataset.poseKey||''):'',!!document.querySelector('.action-cutscene'),!!document.querySelector('[data-fin]'),G.battle?(G.battle.over||''):'nob']);
 if(!window.__tlstop)requestAnimationFrame(f)};requestAnimationFrame(f)}"""
SKIPSTORY = """()=>{const o=document.querySelector('.story-battle-overlay');if(!o)return false;const bs=[...o.querySelectorAll('button')];const s=bs.find(b=>/ข้ามฉาก/.test(b.textContent))||bs.at(-1);s&&s.click();return true}"""
ATK = """()=>{if(G.battle&&G.battle.over)return;document.querySelector('[data-prep-go]')?.click();const b=G.battle;if(b&&!b.over){b.youHp=b.youMax;for(const a of G.battleActors())if(a.id!=='you')a.morale=100}const f=[...document.querySelectorAll('dialog[open] .actor-segment')].find(e=>e.offsetParent&&e.textContent.trim().startsWith('โจมตี'));f&&f.click();setTimeout(()=>document.querySelector('dialog[open] .cam-world [data-foe-id]:not(.down)')?.click(),250);const ex=document.querySelector('dialog[open] [data-execute]');ex&&ex.click()}"""
DEF = """()=>{document.querySelector('[data-prep-go]')?.click();const b=G.battle;if(b){b.youHp=b.youMax;for(const a of G.battleActors())if(a.id!=='you')a.morale=100}const def=[...document.querySelectorAll('dialog[open] .actor-segment')].find(e=>e.offsetParent&&e.textContent.trim().startsWith('ป้องกัน'));def&&def.click()}"""

ZB_WEST = """()=>{G.zoneEvents.west={westJorm:'cleared'};G.hpMax=G.hp=130;G.level=5;G.bossReady=()=>true;const r=G.startZoneBoss('alert');return r?'ok:'+G.battle.foes.map(f=>f.sp).join(','):'fail'}"""
MOBK = """async([zone,img])=>{const d=await import('./src/data.js');const idx=d.MOB.kinds.findIndex(k=>k.img===img);if(idx<0)return 'nokind';G.zone=zone;G.hpMax=G.hp=130;G.mobs.push({id:901,x:G.player.x,y:G.player.y,hp:30,kind:idx});return G.startMobBattle(G.mobs.length-1)?'ok:'+G.battle.foes.map(f=>f.sp).join(',')+' idx='+idx:'fail'}"""
SOULZ = """async([zone])=>{G.zone=zone;G.hpMax=G.hp=130;let n=0;while(!G.queue.some(s=>s.resist)&&n++<400)G.spawnSoul();const s=G.queue.find(s=>s.resist);if(!s||!G.startBattle(s))return 'fail';
 return 'ok:'+G.battle.foes.map(f=>f.sp).join(',')+' who='+G.battle.who}"""
COLB = """async([n])=>{const d=await import('./src/data.js');const E=d.ZONE_EVENTS;const key='colS'+n;
 G.zone='west';G.level=5;G.hpMax=G.hp=400;G.mpMax=G.mp=60;
 if(!G.crew.some(c=>c.k==='taan'))G.hire('taan');G.zoneEvents.west=Object.fromEntries(E.west.map(e=>[e.k,'cleared']));G.zoneEvents.west[key]='pending';
 return G.startZoneEvent(key)?'ok:'+G.battle.foes.map(f=>f.sp+'/skills='+(f.skills||[]).map(s=>s.id+':'+s.kind).join('+')).join(','):'fail'}"""
PRACT = """()=>{G.hpMax=G.hp=400;if(!G.stations.some(s=>s.def.k==='dab'))G.stations.push({def:{k:'dab'}});return G.startSwordPractice()?'ok:'+G.battle.foes.map(f=>f.sp).join(','):'fail'}"""
LUPIN = """async()=>{const d=await import('./src/data.js');const E=d.ZONE_EVENTS;G.zone='cyberhell';G.level=5;G.hpMax=G.hp=400;if(!G.crew.some(c=>c.k==='taan'))G.hire('taan');
 G.zoneEvents.cyberhell=Object.fromEntries(E.cyberhell.map(e=>[e.k,'cleared']));G.zoneEvents.cyberhell.z4Lupin='pending';return G.startZoneEvent('z4Lupin')?'ok:'+G.battle.foes.map(f=>f.sp+'/skills='+(f.skills||[]).map(s=>s.id+':'+s.kind).join('+')).join(','):'fail'}"""
PHANTOM = """async()=>{const d=await import('./src/data.js');const E=d.ZONE_EVENTS;G.zone='cyberhell';G.level=5;G.hpMax=G.hp=400;G.inventory.luciferEye=1;if(!G.crew.some(c=>c.k==='taan'))G.hire('taan');
 const k=E.cyberhell.find(e=>e.foe&&e.foe.sp==='boss-phantom404-cyberhell').k;G.zoneEvents.cyberhell=Object.fromEntries(E.cyberhell.map(e=>[e.k,'cleared']));G.zoneEvents.cyberhell[k]='pending';return G.startZoneEvent(k)?'ok:'+k+':'+G.battle.foes.map(f=>f.sp).join(','):'fail'}"""
ZB_CYBER = """()=>{G.hpMax=G.hp=400;G.level=5;G.bossReady=()=>true;const r=G.startZoneBoss(false);return r?'ok:'+G.battle.kind+':'+G.battle.foes.map(f=>f.sp+'/boss='+!!f.boss).join(','):'fail'}"""
SC = {}
for n in range(1,11):
    SC[f'col{n}-attack'] = (COLB, [n], 'attack', None, 'west')
    SC[f'col{n}-ko'] = (COLB, [n], 'ko', None, 'west')
for n in (2,3,10): SC[f'col{n}-heavy'] = (COLB, [n], 'skill', 'KIND:heavyHit', 'west')
for n in (5,6,9): SC[f'col{n}-group'] = (COLB, [n], 'skill', 'KIND:groupHit', 'west')
SC['practice-ko'] = (PRACT, [], 'ko', None, 'th')
SC['practice-attack'] = (PRACT, [], 'attack', None, 'th')
SC['lupin-attack'] = (LUPIN, [], 'attack', None, None)
SC['lupin-ko'] = (LUPIN, [], 'ko', None, None)
SC['lupin-heavy'] = (LUPIN, [], 'skill', 'KIND:heavyHit', None)
SC['phantom-group'] = (PHANTOM, [], 'skill', 'KIND:groupHit', None)
SC['phantom-heavy'] = (PHANTOM, [], 'skill', 'KIND:heavyHit', None)
SC['phantom-ko'] = (PHANTOM, [], 'ko', None, None)
SC['zboss-cyber-ko'] = (ZB_CYBER, [], 'ko', None, 'cyberhell')
SC['zboss-cyber-group'] = (ZB_CYBER, [], 'skill', 'KIND:groupHit', 'cyberhell')

def font(sz):
    for p in ['/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Helvetica.ttc']:
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()

def sheet(shots, path, cols=3, tw=int(os.environ.get('TW','640'))):
    """shots: [(ms, PIL image)] -> contact sheet with ms label under each frame"""
    if not shots: return
    ims = []
    for ms, im in shots:
        im = im.copy(); im.thumbnail((tw, 9999)); ims.append((ms, im))
    h = max(i.height for _, i in ims) + 22; rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (cols * tw, rows * h), (20, 20, 20)); d = ImageDraw.Draw(sh); f = font(16)
    for n, (ms, im) in enumerate(ims):
        x, y = (n % cols) * tw, (n // cols) * h
        sh.paste(im, (x, y)); d.text((x + 6, y + im.height + 2), f'{ms} ms', fill=(255, 220, 120), font=f)
    sh.save(path)

def crop_arena(pg, raw):
    from io import BytesIO
    im = Image.open(BytesIO(raw)).convert('RGB')
    if os.environ.get('CROP'):
        w,h=im.size; im=im.crop((int(.08*w),int(.40*h),int(.92*w),int(.84*h)))
    return im

def run(name):
    setup, args, mode, skill, zone_ = SC[name]
    with sync_playwright() as p:
        b, c, pg, errs, t0 = ev.boot(p, 1440, 900, int(os.environ.get('DPR','1')), False, None)
        bad = []
        pg.on('response', lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
        zone = zone_
        if os.environ.get('OLD'):
            for m in ('attack','heavy'):
                rel='img/foe-combat-v1/boss-hanuman-th/%s.webp'%m
                old=__import__('subprocess').check_output(['git','-C','/Users/agapae/agapae-work/AVEGEE','show','0b908229:'+rel])
                pg.route('**/boss-hanuman-th/%s.webp*'%m, lambda r,q=None,old=old: r.fulfill(status=200,body=old,content_type='image/webp'))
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
        print('foes', pg.evaluate("()=>G.battle.foes.map(f=>[f.sp,f.hp,f.maxHp])"))
        if mode == 'skill':
            if str(skill).startswith('KIND:'):
                skill = pg.evaluate("(k)=>{const s=(G.battle.foes[0].skills||[]).find(s=>s.kind===k);return s?s.id:null}", skill[5:])
                print('skill chosen', skill)
            pg.evaluate("(sk)=>{const f=G.battle.foes[0];f.sk={turns:4,pending:sk,pendingLabel:null,pendingAt:1,used:{},lastUse:{},spawned:0};G.battle.youHp=G.battle.youMax}", skill)
        elif mode == 'ko':
            pg.evaluate("()=>{for(const f of G.battle.foes)f.hp=1}")
        else:
            pg.evaluate("()=>{G.battle.youHp=G.battle.youMax}")
        pg.evaluate("()=>{const o=G.endBattle.bind(G);G.endBattle=function(){window.__endStack=new Error().stack;return o()}}")
        pg.evaluate(TL); pg.evaluate('()=>{window.__FIGCROP=true}')
        shots = []; ts = time.time()
        def snap():
            rc = pg.evaluate("()=>{const e=document.querySelector('.fig.foe');if(e&&window.__FIGCROP){const r=e.getBoundingClientRect();const p=45;return {x:Math.max(0,r.x-p),y:Math.max(0,r.y-p),width:r.width+2*p,height:r.height+2*p}}return null}") if os.environ.get('FIG') else None
            if not rc: rc = pg.evaluate("()=>{const e=document.querySelector('.combat-arena');if(!e)return null;const r=e.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}}")
            raw = pg.screenshot(type='jpeg', quality=85, clip=rc) if rc and rc['width']>0 else pg.screenshot(type='jpeg', quality=85)
            shots.append((round((time.time() - ts) * 1000), crop_arena(pg, raw)))
        if mode in ('skill','attack'):
            snap()   # idle before the move (label = ms since setup)
            for i in range(160):
                pg.evaluate(SKIPSTORY); pg.evaluate(DEF); pg.wait_for_timeout(120)
                if pg.evaluate('()=>!!document.querySelector(".fig.foe[data-pose-mode]:not([data-pose-mode=idle])")'): break
            ts = time.time()
            for i in range(int(os.environ.get('NSNAP','18'))): snap(); pg.wait_for_timeout(int(os.environ.get('SNAPWAIT','60')))
            end = pg.evaluate("()=>document.querySelector('.fig.foe')?.dataset.poseMode")
        elif mode == 'ko':
            go = False
            for i in range(200):
                pg.evaluate(SKIPSTORY)
                pg.evaluate(ATK); pg.wait_for_timeout(150)
                if pg.evaluate("()=>!!document.querySelector('.fig.foe.down,.fig.foe[data-pose-mode=ko]')||(G.battle&&G.battle.over)") and (len(pg.evaluate('()=>G.battle?G.battle.foes.filter(f=>f.hp>0).length:0'))==0 if False else pg.evaluate('()=>!G.battle||!!G.battle.over')): break
            ts = time.time()
            for i in range(16): snap(); pg.wait_for_timeout(50)
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{window.__tlstop=true}")
        tl = pg.evaluate("()=>window.__tl")
        # compact timeline
        last = None; lines = []
        for r_ in tl:
            k = tuple(r_[1:])
            if k != last: lines.append(r_); last = k
        ko = next((r_[0] for r_ in tl if '/down' in r_[1] or r_[1].startswith('ko')), None)
        fin = next((r_[0] for r_ in tl if r_[4]), None)
        print('KO start ms', ko, '| result button ms', fin, '| gap', None if ko is None or fin is None else fin - ko)
        keys = sorted({r_[2] for r_ in tl if r_[2]})
        print('pose keys seen', keys)
        for r_ in lines[:60]: print('  ', r_)
        if mode in ('skill','attack'):
            # when did the foe leave its drawn move for idle again?
            first = next((r_[0] for r_ in tl if r_[1].split('/')[0] not in ('idle', '-', '')), None)
            back = next((r_[0] for r_ in tl if first is not None and r_[0] > first and r_[1].split('/')[0] in ('idle', '-')), None)
            print('move start ms', first, '| back to idle ms', back, '| held', None if first is None or back is None else back - first)
        sheet(shots, OUT / f'{name}{SUF}.png', cols=int(os.environ.get('COLS','3')))
        print('endBattle stack', (pg.evaluate('()=>window.__endStack')or '')[:6000])
        pg.screenshot(path=str(OUT / f'{name}{SUF}-end.png'))
        print('errors', errs[:6]); print('http>=400', bad[:6])
        (OUT / f'{name}{SUF}.timeline.json').write_text(json.dumps({'setup': r, 'keys': keys, 'ko_ms': ko, 'fin_ms': fin, 'errors': errs[:10], 'bad': bad[:10], 'timeline': lines}, ensure_ascii=False))
        c.close(); b.close()

if __name__ == '__main__':
    run(sys.argv[1])
