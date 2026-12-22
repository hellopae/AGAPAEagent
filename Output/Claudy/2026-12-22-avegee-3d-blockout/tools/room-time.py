"""Frame timing of rooms mounted as in the game (.st-room, backdrop canvas), real GPU, DPR 2.
  room-time.py <zone> "?blockout=1" <port> room ...   prints late frames out of 145
"""
import sys,os,json
T='/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-22-avegee-3d-blockout/tools/room-gpu.py'
zone,q,port=sys.argv[1:4];rooms=sys.argv[4:]
os.environ['ROOMZONE']=zone;s=open(T).read();exec(s[:s.index('with sync_playwright()')].replace('__file__',"T"))
css=''.join('<style>'+(R/f).read_text()+'</style>' for f in ('src/compact-ui.css',) if (R/f).exists())
HTML=HTML.replace('<canvas id="cv"',css+'<div class="st-room" style="position:relative;width:1440px;height:900px"><canvas id="cv"').replace('</canvas>','</canvas></div>')
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=2)
    pg.route('**/index.html*',lambda r:r.fulfill(body=HTML,content_type='text/html'));pg.goto(f'http://127.0.0.1:{port}/index.html'+q);o=[]
    for k in rooms:
        pg.evaluate(MOUNT,[k,.5,.7,0]);pg.wait_for_timeout(1500)
        r=pg.evaluate("()=>new Promise(d=>{const o=[];let l=performance.now();const f=n=>{o.push(n-l);l=n;if(o.length<150)requestAnimationFrame(f);else{const s=o.slice(5).sort((a,b)=>a-b);d([s[72],s[137],s.filter(v=>v>20).length])}};requestAnimationFrame(f)})")
        o.append((k,r[2],pg.evaluate("()=>document.querySelectorAll('.st-room canvas').length")))
    print(zone,q,'late/145',o,flush=True);b.close()
