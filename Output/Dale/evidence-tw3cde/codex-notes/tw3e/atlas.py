from data import *
rig=json.loads(Path('rigs.json').read_text())
def pages(z):
 yield reg[z]['walkSrc'],reg[z]['walk']
 yield f'img/workers/worker-{z}-sheet-v2.webp',[(i%4*320,320*(1 if i<4 else 12),320,320,0,0) for i in range(8)]
 yield rig[z]['walk']['src'],[r[0] for r in rig[z]['walk']['rows']['1']]
if __name__=='__main__':
 for z in zones[:2]:
  for f,rs in pages(z):
   a=base(f)
   print(f,a.size,(root/f).stat().st_size,[(np.array(frame(a,r))!=np.array(ref(z,i))).any(axis=2).sum().item() for i,r in enumerate(rs,1)])
   if 'rig' in f:print(rs)
