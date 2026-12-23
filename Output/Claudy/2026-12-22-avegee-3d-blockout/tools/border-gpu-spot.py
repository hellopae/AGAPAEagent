import sys,json
T='/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-22-avegee-3d-blockout/tools'
sys.argv=['x','none'];exec(open(T+'/border-gpu.py').read().split("if sys.argv[1]=='photo'")[0].replace('Path(__file__).parent',f"Path('{T}')"))
JS="""()=>new Promise(d=>{const o=[];let l=performance.now();const f=n=>{o.push(n-l);l=n;if(o.length<200)requestAnimationFrame(f);else{const s=o.slice(10).sort((a,b)=>a-b);d({dropped:s.filter(v=>v>25).length,of:s.length,max:+s.at(-1).toFixed(0)})}};requestAnimationFrame(f)})"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist'])
    for tag in ('old','new','new','old','old','new'):
        pg=page(b,'?blockout='+str(int(tag=='new')),2);pg.evaluate(MOUNT,['west:cyberhell',1060,360]);pg.wait_for_function("document.querySelector('.dungeon-load')?.hidden",timeout=20000);pg.wait_for_timeout(1500)
        still=pg.evaluate(JS)
        for k in ('ArrowRight','ArrowDown'):pg.keyboard.down(k)
        print(tag,'still',still['dropped'],'walk',json.dumps(pg.evaluate(JS)),flush=True);pg.close()
    b.close()
