import {writeFileSync} from 'node:fs';
const T=await import(process.cwd()+'/src/town-layout.js');
T.applyTownZoneLayout('th',undefined,true);
const W=1920,H=1280,b=Buffer.alloc(W*H);
for(let y=0;y<H;y++)for(let x=0;x<W;x++)b[y*W+x]=T.townContains(x*2+1,y*2+1)?255:0;
writeFileSync(process.argv[2]+'/walk.raw',b);
writeFileSync(process.argv[2]+'/sites.json',JSON.stringify({houses:T.TOWN_HOUSE_SITES,rects:T.TOWN_HOUSES,props:T.TOWN_PROP_SITES,stations:T.TOWN_STATION_SITES,spots:T.TOWN_SPOTS,dais:T.TOWN_DAIS,cell:T.TOWN_WALK_CELL}));
console.log(T.TOWN_WALK_CELL,T.TOWN_PROP_SITES.length);
