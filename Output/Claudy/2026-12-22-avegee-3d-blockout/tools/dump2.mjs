import {writeFileSync} from 'node:fs';
const [,,zone,out]=process.argv;
const T=await import(process.cwd()+'/src/town-layout.js');const B=await import(process.cwd()+'/src/route-blockout/town-baked.js');
T.applyTownZoneLayout(zone,undefined,true);
const W=1920,H=1280,b=Buffer.alloc(W*H);
for(let y=0;y<H;y++)for(let x=0;x<W;x++)b[y*W+x]=T.townContains(x*2+1,y*2+1)?255:0;
writeFileSync(out+'/walk-'+zone+'.raw',b);
writeFileSync(out+'/cuts-'+zone+'.json',JSON.stringify(zone==='th'?B.cuts:[]));
