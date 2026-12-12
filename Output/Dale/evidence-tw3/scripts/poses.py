import sys,io,base64,json
sys.argv=['x','/tmp/none','th']
d='/private/tmp/claude-501/s/241400620575/scratchpad/'
src=open(d+'check_tw3.py').read().split("report = {}")[0]
exec(src)
from PIL import Image
STATES=[('idle',{}),('walk-side',{'moving':True,'heading':'side'}),('walk-down',{'moving':True,'heading':'down'}),('walk-up',{'moving':True,'heading':'up'}),
 ('build',{'arrived':True,'job':{'kind':'build'}}),('repair',{'arrived':True,'job':{'kind':'repair'}}),('supervise',{'arrived':True,'job':{'kind':'supervise'}}),
 ('chop-thorns',{'arrived':True,'job':{'kind':'gather','phase':'collect','material':'ngiwWood'}}),('collect-shards',{'arrived':True,'job':{'kind':'gather','phase':'collect','material':'dabShards'}}),
 ('carry-thorns',{'moving':True,'heading':'side','cargo':'ngiwWood'}),('carry-shards',{'moving':True,'heading':'side','cargo':'dabShards'}),('cook',{'arrived':True,'job':{'kind':'cook'}})]
JS="""async([zone,states])=>{
 const m=await import('/src/workers.js');
 const cv=document.createElement('canvas');cv.width=160*states.length;cv.height=190;const ctx=cv.getContext('2d');
 const mk=(st,i)=>({id:'worker:t'+i,homeZone:zone,face:1,x:80+160*i,y:170,x0:0,moving:false,arrived:false,heading:'side',walkDistance:30,mode:'auto',...st});
 for(let pass=0;pass<14;pass++){ctx.clearRect(0,0,cv.width,cv.height);states.forEach(([n,st],i)=>m.drawWorker(ctx,mk(st,i),1234+i*40,150));await new Promise(r=>setTimeout(r,250));}
 const px=ctx.getImageData(0,0,cv.width,cv.height).data;
 const alive=states.map((s,i)=>{let n=0;for(let y=0;y<190;y++)for(let x=160*i;x<160*i+160;x++){if(px[(y*cv.width+x)*4+3]>40)n++;}return n;});
 return {alive,png:cv.toDataURL('image/png')};}"""
rows=[];res={}
with sync_playwright() as p:
    browser,pg,errs=boot(p)
    for zone in ['th','asia','west','cyberhell']:
        q5.goto_zone(pg,zone); pg.wait_for_timeout(800)
        r=pg.evaluate(JS,[zone,STATES]); res[zone]=r['alive']
        rows.append(Image.open(io.BytesIO(base64.b64decode(r['png'].split(',')[1]))).convert('RGBA'))
    print(json.dumps({'states':[s[0] for s in STATES],'alive_px':res}))
    print('errs',errs[:5])
    browser.close()
w,h=rows[0].size
sheet=Image.new('RGBA',(w,h*4),(70,60,80,255))
for i,r in enumerate(rows): sheet.alpha_composite(r,(0,i*h))
sheet.convert('RGB').save('/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/evidence-tw3/work-poses-4-zones.png')
