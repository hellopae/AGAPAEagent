#!/usr/bin/env python3
"""Dale merge6: facing check (idle -> attack/heavy/group -> back to idle, and KO) by video frames cropped to the foe.
usage: m6-facing.py <setup> <arg> <mode attack|ko|skill:<kind>> <tag>   e.g.  m6-facing.py col 10 attack col10"""
import importlib.util, os, sys, json, subprocess, shutil, time
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
os.environ.setdefault('BASE','http://127.0.0.1:8942/index.html'); os.environ['CH']='chromium'
spec=importlib.util.spec_from_file_location('m6','/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge6/m6-ingame-evidence.py'); m6=importlib.util.module_from_spec(spec); spec.loader.exec_module(m6)
ev=m6.ev; OUT=m6.OUT
VID=Path('/private/tmp/claude-501/s/353884098017/scratchpad/vid6')
TL = """()=>{window.__tl=[];window.__tlstop=false;const t0=performance.now();window.__wall0=Date.now();const f=()=>{
 const fs=[...document.querySelectorAll('.fig.foe')];const x=fs[0];let r=null;if(x){const b=x.getBoundingClientRect();r=[Math.round(b.x),Math.round(b.y),Math.round(b.width),Math.round(b.height)]}
 window.__tl.push([Math.round(performance.now()-t0),x?((x.dataset.poseMode||'-')+'/'+(x.dataset.poseFrame||'')+(x.classList.contains('down')?'/down':'')):'',r,!!document.querySelector('[data-fin]'),G.battle?(G.battle.over||''):'nob',x?(x.dataset.poseKey||''):'',x?[...x.querySelectorAll('img,canvas,div')].map(e=>e.className+':'+getComputedStyle(e).transform).filter(s=>/matrix/.test(s)).join('|'):'']);
 if(!window.__tlstop)requestAnimationFrame(f)};requestAnimationFrame(f)}"""
SETUPS={'col':(m6.COLB,'west'),'lupin':(m6.LUPIN,None),'phantom':(m6.PHANTOM,None),'zbcyber':(m6.ZB_CYBER,'cyberhell'),'practice':(m6.PRACT,'th')}
def run(kind,arg,mode,tag):
    shutil.rmtree(VID,ignore_errors=True); VID.mkdir(parents=True)
    setup,zone=SETUPS[kind]; args=[int(arg)] if kind=='col' else []
    with sync_playwright() as p:
        b,c,pg,errs,t0=ev.boot(p,1440,900,1,False,VID)
        bad=[]; pg.on('response',lambda r: bad.append((r.status,r.url)) if r.status>=400 else None)
        if zone: ev.to_zone(pg,zone)
        pg.evaluate("()=>{G.level=5;G.hpMax=G.hp=400;if(!G.crew.some(c=>c.k==='taan'))G.hire('taan');G.onChange()}")
        r=pg.evaluate(setup,args) if args else pg.evaluate(setup); print(tag,'setup',r)
        pg.wait_for_timeout(1000); pg.evaluate("()=>document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        pg.evaluate(m6.OPENB); pg.wait_for_timeout(3000)
        for i in range(3):
            pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
        pg.evaluate("()=>document.querySelector('[data-prep-go]')?.click()"); pg.wait_for_timeout(1500)
        print('foes',pg.evaluate("()=>G.battle.foes.map(f=>[f.sp,f.hp,f.maxHp,!!f.boss])"))
        if mode.startswith('skill:'):
            sk=pg.evaluate("(k)=>{const s=(G.battle.foes[0].skills||[]).find(s=>s.kind===k);return s?s.id:null}",mode[6:]); print('skill',sk)
            pg.evaluate("(sk)=>{const f=G.battle.foes[0];f.sk={turns:4,pending:sk,pendingLabel:null,pendingAt:1,used:{},lastUse:{},spawned:0};G.battle.youHp=G.battle.youMax}",sk)
        elif mode=='ko': pg.evaluate("()=>{for(const f of G.battle.foes)f.hp=1}")
        else: pg.evaluate("()=>{G.battle.youHp=G.battle.youMax}")
        pg.evaluate(TL)
        if mode=='ko':
            for i in range(200):
                pg.evaluate(m6.SKIPSTORY); pg.evaluate(m6.ATK); pg.wait_for_timeout(120)
                if pg.evaluate('()=>!G.battle||!!G.battle.over'): break
            pg.wait_for_timeout(3000)
        else:
            for i in range(160):
                pg.evaluate(m6.SKIPSTORY); pg.evaluate(m6.DEF); pg.wait_for_timeout(100)
                if pg.evaluate('()=>!!document.querySelector(".fig.foe[data-pose-mode]:not([data-pose-mode=idle])")'): break
            pg.wait_for_timeout(2200)
        wall0=pg.evaluate('()=>window.__wall0'); pg.evaluate('()=>{window.__tlstop=true}'); tl=pg.evaluate('()=>window.__tl')
        c.close(); b.close()
    # timeline
    def mode_of(e): return e[1].split('/')[0] if e[1] else ''
    if mode=='ko': t_s=next((e[0] for e in tl if '/down' in e[1] or e[1].startswith('ko')),None)
    else: t_s=next((e[0] for e in tl if mode_of(e) not in ('idle','-','')),None)
    print('start ms',t_s,'pose keys',sorted({e[5] for e in tl if e[5]}))
    last=None;lines=[]
    for e in tl:
        k=(e[1],e[5],e[6])
        if k!=last: lines.append(e[:2]+[e[5],e[6]]); last=k
    for l in lines[:40]: print('  ',l)
    vf=sorted(VID.glob('*.webm'))[-1]; base=wall0/1000-t0
    if t_s is None: print('NO START'); return
    offs=[-250+90*i for i in range(14)] if mode!='ko' else [-150+170*i for i in range(14)]
    ims=[]
    for o in offs:
        T=t_s+o; e=min(tl,key=lambda x:abs(x[0]-T))
        fp=VID/f'f{o+1000}.png'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{max(0,base+T/1000):.3f}','-i',str(vf),'-frames:v','1',str(fp)],check=True)
        im=Image.open(fp).convert('RGB'); x,y,w,h=e[2] or [0,0,200,200]; pad=40
        cr=im.crop((max(0,x-pad),max(0,y-pad),min(1440,x+w+pad),min(900,y+h+pad)))
        cr=cr.resize((cr.width*2,cr.height*2),Image.LANCZOS); cr.thumbnail((330,330)); ims.append((f'{o:+d}ms {e[1]}',cr))
    cols=7; tw=334; th=max(i.height for _,i in ims)+20; rows=(len(ims)+cols-1)//cols
    sh=Image.new('RGB',(cols*tw,rows*th),(20,20,20)); d=ImageDraw.Draw(sh)
    for n,(lab,im) in enumerate(ims):
        X,Y=(n%cols)*tw,(n//cols)*th; sh.paste(im,(X,Y)); d.text((X+4,Y+im.height+3),lab,fill=(255,220,120))
    sh.save(OUT/f'{tag}-facing.jpg',quality=85)
    (OUT/f'{tag}-facing.timeline.json').write_text(json.dumps({'setup':r,'start_ms':t_s,'errors':errs[:10],'bad':bad[:10],'timeline':lines},ensure_ascii=False))
    print('errors',errs[:5],'http>=400',bad[:5])
if __name__=='__main__': run(*sys.argv[1:5])
