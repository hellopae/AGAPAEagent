"""Share of Yama hidden by solid front pieces at every reachable foot point of a border.
  cover.py route query out.jpg"""
import sys,json,io
T='/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-22-avegee-3d-blockout/tools'
route,q,out=sys.argv[1:4];argv=sys.argv;sys.argv=['x','none']
exec(open(T+'/border-gpu.py').read().split("if sys.argv[1]=='photo'")[0].replace('Path(__file__).parent',f"Path('{T}')"))
JS="""async route=>{
 const v=await import('./src/dungeon-view.js'),S=await import('./src/route-scenery.js'),J=await import('./src/route-blockout/layout.js'),G=await import('./src/route-geometry.js'),M=await import('./src/frontier-view-metrics.js');
 await v.prepareDungeonRoute?.(route);let row=G.routeRow(route);
 if(route==='th:asia')row=J.junctionLayout(row,location.search);
 else if(new URLSearchParams(location.search).get('blockout')==='1'){const W=await import('./src/route-blockout/asia-west-view.js');row=(await W.prepareWest(row,v.dungeonNavigation(route))).layout;}
 const nav=v.dungeonNavigation(route),sc=await S.loadRouteScenery(row.scenery);
 const W=1672,H=941,k=2,h=M.frontierActorHeight('yama',1,route)*k,c=document.createElement('canvas');c.width=W*k;c.height=H*k;const x=c.getContext('2d',{willReadFrequently:true});
 const out=[];let walk=0;const map={x:0,y:0,w:W*k,h:H*k},vp={width:W*k,height:H*k};
 for(let y=4;y<H;y+=3){const xs=[];for(let i=2;i<W;i+=3)if(nav.walkable([(i+.5)/W,(y+.5)/H]))xs.push(i);if(!xs.length)continue;walk+=xs.length;
  x.clearRect(0,0,c.width,c.height);const actors=xs.map(i=>({p:[(i+.5)/W,(y+.5)/H]}));
  for(const p of S.visibleScenery(sc,actors,map,vp))if(!p.tree&&p.depth>(y+.5)/H&&p.y*H<y&&(p.y+p.h)*H>y-h/k)S.drawSceneryPiece(x,p,map,vp);
  const top=Math.max(0,Math.floor(y*k-h)),hh=Math.max(1,Math.floor(y*k)-top),d=x.getImageData(0,top,c.width,hh).data;
  const col=i=>{let face=0,fn=0,all=0,n=0;for(let a=Math.round(i*k-h*.14);a<=i*k+h*.14;a+=2)for(let b=0;b<hh;b+=2){const o=d[(b*c.width+a)*4+3]>128;n++;all+=o;const u=(y*k-top-b)/h;if(u>.42&&u<.75){fn++;face+=o;}}return [all/n,face/(fn||1)];};
  for(const i of xs){const [a,f]=col(i);if(a>.36)out.push([i,y,+a.toFixed(2),+f.toFixed(2)]);}}
 return {walk,h:h/k,out,ids:sc.foreground.length}}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chromium',args=['--use-angle=metal','--ignore-gpu-blocklist']);pg=page(b,q,1);r=pg.evaluate(JS,route);b.close()
o=r['out'];print(route,q,'hero',round(r['h'],1),'pts',r['walk'],'>36%:',len(o),'face>10%:',sum(f>.1 for *_,f in o),'face>50%:',sum(f>.5 for *_,f in o))
json.dump(o,open(out+'.json','w'))
im=Image.new('RGB',(1672,941),'#223');d=ImageDraw.Draw(im)
cl={}
for x,y,a,f in o:
    d.rectangle((x-1,y-1,x+1,y+1),fill='red' if f>.1 else 'orange')
    if f>.1:cl.setdefault((x//50*50,y//50*50),[]).append((f,x,y))
for c,v in sorted(cl.items()):print(c,len(v),max(v))
im.save(out)
