import fs from 'fs';
const R='/Users/agapae/agapae-work/AVEGEE/src/';
const {crewWalkSheet}=await import(R+'crew-walk-assets.js');
const {NIRA_RIG_WALK}=await import(R+'nira-rig-assets.js');
const {CREW,crewName,guardName}=await import(R+'data.js');
const {characterScale}=await import(R+'character-scale.js');
const out={};
const names=['taan','plerng','dam','kan','boon','guard','nira'];
for(const z of ['th','asia','west','cyberhell']){
 for(const n of names){
  out[z+':'+n]={zone:z,k:n,
   name: n==='guard'?guardName(z).trim():crewName(CREW.find(c=>c.k===n),z),
   sheet:crewWalkSheet('crew-'+n,z),
   rig: n==='nira'?NIRA_RIG_WALK[z]:null,
   scale:characterScale('crew-'+n),
   vertical:`img/crew-walk-vertical/${z}/${n}.webp`};
 }}
fs.writeFileSync('sheets.json',JSON.stringify(out));
console.log(Object.keys(out).length);
for(const k in out){const o=out[k];console.log(k,o.name,o.sheet.src,o.sheet.rightFacing,o.sheet.frames.length,o.sheet.heightScale,o.sheet.footOffset,o.rig?o.rig.src+' rf='+o.rig.rightFacing+' clips='+Object.keys(o.rig.clips):'', o.scale)}
