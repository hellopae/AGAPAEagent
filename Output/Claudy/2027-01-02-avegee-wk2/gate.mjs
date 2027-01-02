globalThis.location={search:'?blockout=1',protocol:'file:',href:'file:///'};
const R='/Users/agapae/agapae-work/.toby-worktrees/perf53/src/';
const V=await import(R+'dungeon-view.js');
for(const id of ['th:asia','asia:west','west:cyberhell']){
 const nav=V.dungeonNavigation(id),cps=V.dungeonCheckpointProgress(id),C=nav.cols||1672,Rr=nav.rows||941,cells=nav.cells,pr=nav.cellProgress;
 cps.forEach((cp,k)=>{const lim=cp-V.DUNGEON_GATE_GAP,a=V.dungeonPoint(cp,id);let n=0,far=0,mx=0,box=[1e9,1e9,0,0];
  // reachable from route start under the limit
  const seen=new Uint8Array(cells.length),q=[];const s=nav.index(V.dungeonPoint(0,id));if(cells[s]){seen[s]=1;q.push(s);}
  for(let h=0;h<q.length;h++){const i=q[h],x=i%C;for(const j of [x?i-1:-1,x<C-1?i+1:-1,i-C,i+C])if(j>=0&&j<cells.length&&cells[j]&&!seen[j]&&pr[j]<=lim){seen[j]=1;q.push(j);}}
  for(const i of q){const x=i%C,y=(i/C)|0;let b=false;for(const j of [i-1,i+1,i-C,i+C])if(cells[j]&&pr[j]>lim)b=true;if(!b)continue;n++;const d=Math.hypot((x+.5)/C-a[0],(y+.5)/Rr-a[1]);mx=Math.max(mx,d);if(d>.06){far++;box=[Math.min(box[0],x),Math.min(box[1],y),Math.max(box[2],x),Math.max(box[3],y)];}}
  console.log(id,'CP'+(k+1),'post',a.map((v,i)=>Math.round(v*[C,Rr][i])),'gate edge cells',n,'out of fight reach',far,'max d',mx.toFixed(3),far?'box '+box:'');
 });
}
