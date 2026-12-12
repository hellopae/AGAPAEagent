import { createCanvas,Image as Bitmap } from '@napi-rs/canvas';
import { readFileSync,writeFileSync,existsSync } from 'node:fs';
import {drawWorker} from '../../../src/workers.js';
const file=path=>new URL('../../../'+path,import.meta.url);
globalThis.fetch=async path=>({ok:true,json:async()=>JSON.parse(readFileSync(file(path)))});
globalThis.Image=class extends Bitmap {
 set src(path) {
  this.path=path;
  if(existsSync(file(path)))super.src=readFileSync(file(path));
 }
};
const c=createCanvas(552,260),ctx=c.getContext('2d'),zones=['th','asia','west','cyberhell'];
 const painter=ctx.drawImage.bind(ctx);
 let count=0;
 ctx.drawImage=(im,...args)=>{if(im.path.includes('-carry-side-'))count++; painter(im,...args)};
 function frame(k){
  ctx.fillStyle='#304251';ctx.fillRect(0,0,c.width,c.height);
  ctx.font='bold 12px Arial';ctx.textAlign='center';ctx.fillStyle='#eee4cf';
  count=0;
  for(let i=0;i<4;i++){
   const homeZone=zones[i];
   ctx.fillStyle='#d1deeb';ctx.textAlign='right';ctx.fillText(homeZone.toUpperCase(),85,56+i*57);
   for(let j=0;j<3;j++){
    let x=96+151*j,y=25+57*i;
    ctx.textAlign='center';ctx.fillStyle='#f1d6a3';ctx.fillText(['RICE','THORNS','SHARDS'][j],x+74,17);
    ctx.fillStyle=(i+j)%2?'#536476':'#617483';ctx.fillRect(x,y,149,55);
    let scale=!i&&!j?1.041:1;
    for(const face of [1,-1]){
     const w={homeZone,x:x+(face==1?38:112),y:y+52,moving:true,face,heading:'side',walkDistance:(k+.1)*24*48*scale/320,meal:!j,cargo:[null,'ngiwWood','dabShards'][j]};
     drawWorker(ctx,w,0,48);
    }
   }
  }
 }
 for(let i=0;i<200;i++){frame(0);if(count===24)break;await new Promise(r=>setTimeout(r,50))}

for(let i=0;i<8;i++){
 frame(i);
 if(count!==24)throw Error(count+' atlas calls');
 writeFileSync('canvas'+i+'.png',c.toBuffer('image/png'));
}
