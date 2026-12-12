import { createCanvas, Image as Bitmap, loadImage } from '@napi-rs/canvas';
import { readFileSync } from 'node:fs';
import { drawWorker } from '../../../src/workers.js';
import assert from 'node:assert/strict';
const file = path => new URL('../../../'+path,import.meta.url);
globalThis.fetch=async path=>({ok:true,json:async()=>JSON.parse(readFileSync(file(path)))});
globalThis.Image=class extends Bitmap {
  set src(path) {
    this.path=path;
    super.src=readFileSync(file(path));
  }
};
const live=createCanvas(320,320).getContext('2d');
const expected=createCanvas(320,320).getContext('2d');
const painter=live.drawImage.bind(live);
let usingAtlas=false;
live.drawImage=(im,...args)=>{
  usingAtlas=im.path.includes('-carry-side-');
  painter(im,...args);
};
let checked=0, mismatches=0, worst=0;
for(const homeZone of ['th','asia','west','cyberhell']){
 for(const [kind,state] of [['carry',{meal:true}],['thorns',{cargo:'ngiwWood'}],['shards',{cargo:'dabShards'}]]){
  const w={...state,homeZone,x:160,y:320,moving:true,heading:'side',walkDistance:0,face:1};
  const scale=homeZone==='th'&&kind==='carry'?1.041:1,height=320/scale;
  for(let i=0;i<200;i++){
    usingAtlas=false;
    drawWorker(live,w,0,height);
    if(usingAtlas)break;
    await new Promise(resolve=>setTimeout(resolve,20));
  }
  assert.ok(usingAtlas);
  for(let i=1;i<=8;i++)for(const face of [1,-1]){
    const name=homeZone+'-'+kind+'-'+(face===1?'right':'left')+'-F'+i;
    const src=await loadImage(readFileSync('rgba/'+name+'.png'));
    live.clearRect(0,0,320,320);
    expected.clearRect(0,0,320,320);
    usingAtlas=false;
    drawWorker(live,{...w,face,walkDistance:(i-1)*24+.001},991,height);
    assert.ok(usingAtlas);
    expected.fillStyle='rgba(14,8,18,.28)';
    expected.beginPath();expected.ellipse(w.x,w.y-2,height*.22,height*.065,0,0,Math.PI*2);expected.fill();
    expected.drawImage(src,0,0);
    const a=live.getImageData(0,0,320,320).data,b=expected.getImageData(0,0,320,320).data;
    let differing=0, alpha=0, opaque=0, visible=0;
    for(let k=0;k<a.length;k++)if(a[k]!==b[k]){
      differing++;if(k%4===3)alpha++;else if(a[(k&~3)+3]===255)opaque++;else if(a[(k&~3)+3]>127)visible++;
      worst=Math.max(worst,Math.abs(a[k]-b[k]));
    }
    if(differing)console.log(name,differing,alpha,opaque,visible);
    mismatches+=differing;checked++;
  }
 }
}
console.log({checked,mismatches,worst});
assert.equal(checked,192);
assert.equal(mismatches,0);
