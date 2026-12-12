import {WORKER_RIGS} from '/Users/agapae/agapae-work/AVEGEE/src/worker-rig-assets.js';
import {WORKER_REGION_RIGS} from '/Users/agapae/agapae-work/AVEGEE/src/worker-region-rig-assets.js';
import {TH_WALK_PARTS,TH_WALK_SRC} from '/Users/agapae/agapae-work/AVEGEE/src/worker-meal-rig-assets.js';
const out={};
for(const z of Object.keys(WORKER_RIGS)){
  for(const [pageName,page] of Object.entries(WORKER_RIGS[z])){
    for(const [row,frames] of Object.entries(page.rows)){
      frames.forEach((parts,i)=>{ const p=parts[0]; out[`${page.src.split('/').pop()}|${p[0]},${p[1]},${p[2]},${p[3]}`]=`rig:${z}:row${row}:f${i}`; });
    }
  }
}
for(const [z,r] of Object.entries(WORKER_REGION_RIGS)){
  r.walk.forEach((p,i)=>{out[`${r.walkSrc.split('/').pop()}|${p[0]},${p[1]},${p[2]},${p[3]}`]=`regionwalk:${z}:f${i}`;});
}
TH_WALK_PARTS.forEach((p,i)=>{out[`${TH_WALK_SRC.split('/').pop()}|${p[0]},${p[1]},${p[2]},${p[3]}`]=`thwalk:f${i}`;});
console.log(JSON.stringify(out));
