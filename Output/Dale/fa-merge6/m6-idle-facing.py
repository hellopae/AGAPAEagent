#!/usr/bin/env python3
"""Dale merge6: static idle (standing) picture of the enemy as drawn in the arena, DPR 3, for col-s1..s10 -> one sheet."""
import importlib.util, os, sys, json
from io import BytesIO
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
os.environ.setdefault('BASE','http://127.0.0.1:8942/index.html'); os.environ['CH']='chromium'
spec=importlib.util.spec_from_file_location('m6','/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge6/m6-ingame-evidence.py'); m6=importlib.util.module_from_spec(spec); spec.loader.exec_module(m6)
ev=m6.ev; OUT=m6.OUT
ns=[int(x) for x in sys.argv[1:]] or list(range(1,11))
shots=[]
with sync_playwright() as p:
    for n in ns:
        b,c,pg,errs,t0=ev.boot(p,1440,900,3,False,None)
        ev.to_zone(pg,'west')
        pg.evaluate("()=>{G.level=5;G.hpMax=G.hp=400;if(!G.crew.some(c=>c.k==='taan'))G.hire('taan');G.onChange()}")
        r=pg.evaluate(m6.COLB,[n]); pg.wait_for_timeout(800); pg.evaluate("()=>document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        pg.evaluate(m6.OPENB); pg.wait_for_timeout(3000)
        for i in range(3):
            pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
        pg.evaluate("()=>document.querySelector('[data-prep-go]')?.click()"); pg.wait_for_timeout(2000)
        info=pg.evaluate("()=>{const f=document.querySelector('.fig.foe');const i=f.querySelector('img');const b=f.getBoundingClientRect();const ib=i.getBoundingClientRect();return {cls:i.className,tf:getComputedStyle(i).transform,rect:[ib.x,ib.y,ib.width,ib.height],pm:f.dataset.poseMode||'',pk:f.dataset.poseKey||''}}")
        x,y,w,h=info['rect']; pad=20
        raw=pg.screenshot(type='png',clip={'x':max(0,x-pad),'y':max(0,y-pad),'width':w+2*pad,'height':h+2*pad})
        im=Image.open(BytesIO(raw)).convert('RGB'); im.thumbnail((320,320)); shots.append((f'col-s{n}  img.class="{info["cls"]}" tf={info["tf"][:22]} pose={info["pm"]}',im)); print(n,info)
        c.close(); b.close()
cols=5; tw=330; th=max(i.height for _,i in shots)+34; rows=(len(shots)+cols-1)//cols
sh=Image.new('RGB',(cols*tw,rows*th),(20,20,20)); d=ImageDraw.Draw(sh)
for k,(lab,im) in enumerate(shots):
    X,Y=(k%cols)*tw,(k//cols)*th; sh.paste(im,(X,Y)); d.text((X+4,Y+im.height+3),lab[:50],fill=(255,220,120)); d.text((X+4,Y+im.height+17),lab[50:100],fill=(255,220,120))
sh.save(OUT/'idle-facing-col.jpg',quality=88)
