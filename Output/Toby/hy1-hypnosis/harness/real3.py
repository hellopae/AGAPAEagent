import sys, json, importlib.util, os
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
os.environ['BASE']='http://127.0.0.1:8991/index.html'
R='/Users/agapae/agapae-work/.toby-worktrees/hy1-hypnosis/'
spec=importlib.util.spec_from_file_location('ev',R+'scripts/scene-fx-evidence.py');ev=importlib.util.module_from_spec(spec);spec.loader.exec_module(ev)
OUT='/private/tmp/claude-501/s/772629698073/scratchpad/hy1/'
variants=json.loads(sys.argv[1]); outname=sys.argv[2]
W=int(sys.argv[3]) if len(sys.argv)>3 else 390
times=[0,150,300,500,700,900,1150,1450]
PLAY="""async (opts)=>{
 const m=await import('./src/battle-fx.js?v=m2'); const bs=await import('./src/battle-scale.js?v=battle-anchor-20261012-k2-l2');
 window.__m=m;
 const dlg=document.querySelector('dialog[open]');
 const stage=dlg.querySelector('.combat-arena'); const sr=stage.getBoundingClientRect();
 const rectOf=async img=>{ let r=null; try{ r=await bs.battleSpriteRect(img);}catch(e){}
   if(!r||!(r.r>r.l)){ if(m.hasBattleCamera()) return m.cameraRectOf(img); const e=img.getBoundingClientRect(); r={l:e.left,t:e.top,r:e.right,b:e.bottom}; }
   return m.hasBattleCamera()?{l:r.l,t:r.t,r:r.r,b:r.b}:{l:r.l-sr.left,t:r.t-sr.top,r:r.r-sr.left,b:r.b-sr.top}; };
 const foeImgs=[...dlg.querySelectorAll('.fig.foe img:not(.fx)')]; const heroImg=dlg.querySelector('.fig.you img:not(.fx)')||dlg.querySelector('img[src*="hero-yama"]');
 const targets=[]; for(const i of foeImgs) targets.push({rect:await rectOf(i),dmg:0});
 const src=await rectOf(heroImg);
 window.__rects={targets:targets.map(t=>t.rect),src};
 m.playBattleFx({recipe:'hypno',src,targets,side:'foe',opts});
 return window.__rects;}"""
with sync_playwright() as p:
    b,c,pg,errs,t0=ev.boot(p,390,844,2,False)
    ev.open_battle(pg,600,900,'',None)
    pg.evaluate("async()=>{const m=await import('./src/battle-fx.js?v=m2'); m.prepareFlipbooks(['hy_a','hy_c','hypno'])}")
    pg.wait_for_timeout(2500)
    rows=[]
    for label,opts in variants:
        pg.evaluate("()=>window.__m?.fxAdvance(3000)")
        r=pg.evaluate(PLAY,opts); last=0; frames=[]
        fb=pg.evaluate("()=>{const i=document.querySelector('dialog[open] .fig.foe img:not(.fx)').getBoundingClientRect();return [i.left,i.top,i.width,i.height]}")
        L,T,Wd_,Ht=fb
        crop={'x':max(0,L-60),'y':max(0,T-170),'width':Wd_+120,'height':Ht+210}
        head=(int((L-crop['x']+Wd_*.25)*2),int((T-crop['y']+Ht*.06)*2),int((L-crop['x']+Wd_*.75)*2),int((T-crop['y']+Ht*.34)*2))
        pg.evaluate('window.__m.fxAdvance(16)'); last=16
        cov=[]; keep=[]
        print('CV-skip',pg.evaluate("()=>[...document.querySelectorAll('canvas')].map(c=>c.className+':'+c.width+'x'+c.height+':'+c.offsetWidth)"))
        ART=r["targets"][0]; print("ART",ART,r["src"])
        for t in range(0,1500,50):
            pg.evaluate(f"window.__m.fxAdvance({t-last})"); last=t
            m_=pg.evaluate("""(a)=>{const cv=document.querySelector('canvas.fx-layer'); const k=cv.width/cv.offsetWidth; const h=a.b-a.t, w=a.r-a.l;
              const x=Math.round((a.l+w*.2)*k), y=Math.round(a.t*k), ww=Math.round(w*.6*k), hh=Math.round(h*.3*k);
              const d=cv.getContext('2d').getImageData(Math.max(0,x),Math.max(0,y),ww,hh).data; let n=0,s=0,m=0; for(let i=0;i<d.length;i+=4){n++; const v=Math.max(d[i],d[i+1],d[i+2])*d[i+3]/255; s+=v; if(v>90)m++;} return [s/n/255, m/n]}""",ART)
            cov.append((t,round(m_[0],2),round(m_[1],2)))
            if t in times:
                pg.screenshot(path=OUT+'f.png',clip=crop); keep.append(Image.open(OUT+'f.png').convert('RGB').copy())
        heavy=[t for t,a,sh in cov if sh>.5]
        heavy=[t for t,a,sh in cov if sh>.5]; print(label,'WASHED(max rgb>90) head box: ms with >50% washed =',heavy, 'ms>30%:',[t for t,a,sh in cov if sh>.3], '| mean alpha peak',max(a for t,a,sh in cov),'| share>.5 peak',max(sh for t,a,sh in cov))
        frames=keep
        if label!='none': rows.append((label,frames))
    print(errs[:3]); b.close()
w,h=frames[0].size; sc=0.42; Wd=int(w*sc);H=int(h*sc)
sheet=Image.new('RGB',(len(times)*Wd+60,len(rows)*H),(0,0,0)); d=ImageDraw.Draw(sheet)
for r,(label,fr) in enumerate(rows):
    d.text((4,r*H+4),label,fill=(255,230,90))
    for c,f in enumerate(fr):
        sheet.paste(f.resize((Wd,H)),(60+c*Wd,r*H)); d.text((64+c*Wd,r*H+H-14),str(times[c]),fill=(255,255,255))
sheet.save(OUT+outname); print(sheet.size)
