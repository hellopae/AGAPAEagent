import json, sys, math, os
def match(tg, truth):
    best=None
    for k,v in (truth or {}).items():
        if abs(v['h']-tg['h'])>0.12: continue
        d=math.hypot(v['x']-tg['x'],v['y']-tg['y'])
        if best is None or d<best[0]: best=(d,k,v)
    return best
def rows(path, want):
    j=json.load(open(path)); out=[]
    for e in j['log']:
        name=e['special'] or e['recipe']
        if name not in want: continue
        for t in e['tg'][:1]:
            m=match(t,e['truth'])
            if not m: out.append((name,None)); continue
            _,k,v=m
            out.append((name,k,round(t['x']-v['x'],1),round(t['y']-v['y'],1)))
    return out
if __name__=='__main__':
    for p in sys.argv[2:]:
        if not os.path.exists(p): print(p,'missing'); continue
        print(p, rows(p, sys.argv[1].split(',')))
