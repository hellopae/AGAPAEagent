import fs from 'node:fs';
const {storyOf,storyTalkLines}=await import(process.cwd()+'/src/story.js');
const src=fs.readdirSync('src').filter(f=>f.endsWith('.js')).map(f=>fs.readFileSync('src/'+f,'utf8')).join('\n');
const ids=new Set();for(const m of src.matchAll(/['"`]([a-z][a-z0-9]*(?:-[a-z0-9]+)+)['"`]/g))ids.add(m[1]);
let n=0,talk=0,pic=0,mix=[];for(const id of ids){let s;try{s=storyOf(id)}catch{};if(!s?.pages)continue;n++;const l=storyTalkLines(s);if(l)talk++;else{const q=s.pages.filter(p=>/: ["“]/.test(p.line||'')).length;if(q){pic++;mix.push(id)}}}
console.log({stories:n,talkScene:talk,pictureWithSpeech:pic});console.log(mix.join(' '));
const N=await import(process.cwd()+'/src/z2-events.js');
