import fs from 'fs';
const {heroWalkSheet}=await import('/Users/agapae/agapae-work/AVEGEE/src/hero-walk-assets.js');
const o={};for(const z of ['th','asia','west','cyberhell'])o[z]=heroWalkSheet(z);
fs.writeFileSync('hero.json',JSON.stringify(o));
for(const z in o)console.log(z,o[z].src,o[z].heightScale,o[z].footOffset,Object.keys(o[z].directions),o[z].directions.down.length)
