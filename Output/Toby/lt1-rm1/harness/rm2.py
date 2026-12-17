# RM1 evidence: what the camera / castLean do in a real fireball + sword turn, for each motion setting.
# usage: rm.py PORT phase W H mode      mode: normal | reduced_runtime | reduced_launch | back_to_normal | camoff_runtime
import sys, json, os
os.environ['PORT']=sys.argv[1]
from hk import *
port, phase, W, H, mode = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
OUT=os.environ.get('OUT','../data'); os.makedirs(OUT,exist_ok=True)
SETUP = """async () => { G.zone='th'; G.level=5; G.hpMax=G.hp=9000; G.mpMax=G.mp=99; G.spawnSoul(); const s=G.queue[0]; s.resist=true; s.back=null; s.pure=false; const b=G.startBattle(s); b.kind='yama';
  for(const f of b.foes){f.hp=f.maxHp=99999; f.atk=[8,8];} G.onChange(); }"""
SAMPLER = """()=>{
  window.__rm={z:[],tx:[],ty:[],lean:0,leanSeen:false,recoil:0,samples:0,flash:0,on:true};
  const tick=()=>{ if(!window.__rm.on) return; const a=window.__cam.applied(); const r=window.__rm; r.samples++; r.z.push(a.z); r.tx.push(a.tx); r.ty.push(a.ty);
    for(const an of document.getAnimations()){ const kf=an.effect?.getKeyframes?.()||[]; if(kf.some(k=>k.translate==='-5px 2px')) {r.leanSeen=true;} if(kf.length===3 && kf.some(k=>k.translate&&/^-?\\d+px -?[\\d.]+px$/.test(k.translate)&&k.offset===.28)) r.recoil++; }
    requestAnimationFrame(tick); }; requestAnimationFrame(tick); }"""
def click_text(pg,sel,t): return pg.evaluate("([s,t])=>{const e=[...document.querySelectorAll(s)].find(x=>x.offsetParent&&x.textContent.trim().startsWith(t));if(e){e.click();return true}return false}",[sel,t])
def click_act(pg,act): return pg.evaluate("(a)=>{const b=document.querySelector('dialog[open] .orb-choice[data-act=\"'+a+'\"]');if(b&&!b.disabled){b.click();return true}return false}",act)
def click_foe(pg): return pg.evaluate("()=>{const f=[...document.querySelectorAll('dialog[open] [data-foe-id]')].find(e=>e.getAttribute('aria-disabled')!=='true');if(f){f.click();return true}return false}")
GET = "()=>({enabled:window.__cam.enabled,reduced:window.__cam.reduced,motion:window.__cam.motion,mq:matchMedia('(prefers-reduced-motion: reduce)').matches,ls:localStorage.getItem('avegee.cameraFx')})"
p,b,c,pg,errs=boot(W,H)
NOCAST=bool(os.environ.get('NOCAST'))
if NOCAST: pg.route('**/hero-yama-*-cast-fire.webp*', lambda r: r.abort())   # no drawn cast pose = the T2 castLean path is the one that plays
# the camera's storage key
key=pg.evaluate("()=>Object.keys(localStorage).filter(k=>/camera/i.test(k))")
res={'phase':phase,'mode':mode,'W':W,'turns':[]}
if mode=='reduced_launch':
    pg.emulate_media(reduced_motion='reduce')
    # a camera built under reduced motion: reload so the module is built with it (state of a player whose OS setting is on at launch) - not needed: the media query is read each time now
res['getters_after_boot']=pg.evaluate(GET)
pg.evaluate(SETUP); pg.wait_for_timeout(2500)
pg.evaluate("()=>{ G.battle.kind='soul' }")
for _ in range(3): pg.evaluate("()=>{document.querySelector('dialog[open] .battle-intro, dialog[open] [data-battle-start]')?.click()}"); pg.wait_for_timeout(300)
pg.wait_for_timeout(1500)
def to_yama():
    for _ in range(10):
        if pg.evaluate("()=>G.battle?.actorId==='you' && !G.battle?.commandBusy && !!document.querySelector('dialog[open] .actor-segment')"): return
        click_text(pg,'dialog[open] button, dialog[open] .actor-segment','ป้องกัน'); pg.wait_for_timeout(3500)
def turn(name, fn, ms):
    to_yama(); pg.wait_for_timeout(600)
    pg.evaluate(SAMPLER); pg.evaluate("()=>window.__fxlog&&(window.__fxlog.length=0)")
    r0=pg.evaluate(GET); fn(); pg.wait_for_timeout(ms); r=pg.evaluate("()=>{window.__rm.on=false;const r=window.__rm;const jit=a=>{let m=0;for(let i=1;i<a.length-1;i++)m=Math.max(m,Math.abs(a[i]-(a[i-1]+a[i+1])/2));return +m.toFixed(3)};return {jitterTx:jit(r.tx),jitterTy:jit(r.ty),samples:r.samples,maxZoom:Math.max(...r.z),minZoom:Math.min(...r.z),maxAbsTx:Math.max(...r.tx.map(Math.abs)),maxAbsTy:Math.max(...r.ty.map(Math.abs)),leanSeen:r.leanSeen,recoilSeen:r.recoil>0}}")
    r['getters_at_turn_start']=r0; r['turn']=name; res['turns'].append(r); print(json.dumps(r))
def set_mode(m):
    if m=='reduced_runtime': pg.emulate_media(reduced_motion='reduce')
    elif m=='back_to_normal': pg.emulate_media(reduced_motion='no-preference')
    elif m=='camoff_runtime': pg.evaluate("()=>window.__cam.setEnabled(false)")
if mode in ('reduced_runtime','camoff_runtime'): set_mode(mode)
def fire():
    r=[click_foe(pg)]; pg.wait_for_timeout(300); r.append(click_text(pg,'dialog[open] .actor-segment','พลัง')); pg.wait_for_timeout(500); r.append(click_act(pg,'fire')); pg.wait_for_timeout(400); r.append(click_foe(pg))
    print('fire clicks',r, pg.evaluate("()=>({actor:G.battle?.actorId,mp:G.mp,busy:G.battle?.commandBusy,over:G.battle?.over,btn:[...document.querySelectorAll('dialog[open] button, dialog[open] .actor-segment')].filter(x=>x.offsetParent).map(x=>x.textContent.trim().slice(0,10))})"))
def sword():
    click_foe(pg); pg.wait_for_timeout(300); click_act(pg,'atk') or click_text(pg,'dialog[open] .orb-choice','ฟันดาบ'); pg.wait_for_timeout(400); click_foe(pg)
turn('fire',fire,6500)
if mode=='normal3':
    turn('fire-2',fire,6500); turn('fire-3',fire,6500)
elif mode=='toggle3':
    pg.emulate_media(reduced_motion='reduce'); turn('fire-2-while-reduced',fire,6500)
    pg.emulate_media(reduced_motion='no-preference'); turn('fire-3-after-reduced-off',fire,6500)
elif mode=='back_to_normal':
    # reduced first, then switched OFF without reloading
    pg.emulate_media(reduced_motion='reduce'); turn('fire-while-reduced',fire,6500)
    pg.emulate_media(reduced_motion='no-preference'); turn('fire-after-reduced-off',fire,6500)
else:
    turn('sword',sword,6000)
# the in-game checkbox reads camera.enabled when the settings box is painted
pg.evaluate("()=>document.querySelector('[data-arena-settings]')?.click()"); pg.wait_for_timeout(600)
res['settings_checkbox']=pg.evaluate("()=>{const e=document.querySelector('#s-cam');return e?{checked:e.checked,camEnabled:window.__cam.enabled,stored:localStorage.getItem(Object.keys(localStorage).find(k=>/camera/i.test(k))||'')}:null}")
print('checkbox',res['settings_checkbox'], 'key',key)
res['errs']=errs[:4]
json.dump(res,open(f'{OUT}/rm-{mode}-{phase}-{W}'+('-nocast' if NOCAST else '')+'.json','w'),indent=1)
c.close(); b.close(); p.stop()
