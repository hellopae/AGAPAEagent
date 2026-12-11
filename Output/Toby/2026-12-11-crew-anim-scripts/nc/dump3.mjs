import fs from 'fs';
const R='/Users/agapae/agapae-work/AVEGEE/src/';
const out={};
const {YAMA_POSES}=await import(R+'yama-pose-assets.js'); out.yama=YAMA_POSES;
const {WORKER_RIGS}=await import(R+'worker-rig-assets.js'); out.workerRigs=WORKER_RIGS;
const {SWORD_RIGS}=await import(R+'yama-sword-rig-assets.js'); out.sword=SWORD_RIGS;
const {WORKER_REGION_RIGS}=await import(R+'worker-region-rig-assets.js'); out.region=WORKER_REGION_RIGS;
const wm=await import(R+'worker-meal-rig-assets.js'); out.thMeal={src:wm.WORKER_MEAL_SRC,parts:wm.WORKER_MEAL_PARTS,walkSrc:wm.TH_WALK_SRC,walk:wm.TH_WALK_PARTS};
const {NIRA_RIG_WALK}=await import(R+'nira-rig-assets.js');
let sv2; try{ sv2=await import(R+'yama-sword-v2-assets.js'); out.swordSheets=sv2.SWORD_SHEETS;}catch(e){console.log('sv2 fail',e.message)}
try{const w=await import(R+'workers.js'); out.workerV2=w.WORKER_SHEETS_V2;}catch(e){console.log('workers import fail',e.message)}
fs.writeFileSync('rigs.json',JSON.stringify(out));
console.log(Object.keys(out), out.swordSheets&&Object.entries(out.swordSheets).map(([k,v])=>k+':'+v.bodyHeight+','+v.size));
console.log(out.workerV2&&Object.keys(out.workerV2));
console.log(JSON.stringify(out.region.asia.meal).slice(0,300), Object.keys(out.region.asia), Object.keys(out.region.west));
