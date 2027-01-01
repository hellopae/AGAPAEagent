# python3 -I cut.py <repo> : cuts the untranslated rows (unique Thai) of zones 2-4 and the non-UI common rows into translation batches
import json,sys,os
R=sys.argv[1]; O=os.path.dirname(os.path.abspath(__file__))
def rows(zone,ok):
    r=json.load(open(f'{R}/tools/en2/strings-{zone}.json')); r=r if isinstance(r,list) else r['strings']
    seen=set(); out=[]
    for x in r:
        if x['status']!='missing' or not ok(x) or x['th'] in seen: continue
        seen.add(x['th']); c=x.get('context') or {}
        d=dict(id=x['id'],at=f"{x['file'].split('/',1)[-1]}:{x['line']}",kind=x['kind'],speaker=x['speaker'],th=x['th'])
        for k in('before','after'):
            if c.get(k): d[k]=c[k]
        out.append(d)
    return out
def save(name,rs,n):
    k=-(-len(rs)//n)
    for i in range(n):
        p=rs[i*k:(i+1)*k]; json.dump(p,open(f'{O}/{name}-{i+1}.json','w'),ensure_ascii=False,indent=1); print(f'{name}-{i+1}',len(p),sum(len(x['th']) for x in p))
save('z2',rows('z2',lambda x:True),3)
save('z34',rows('z3',lambda x:True)+rows('z4',lambda x:True),1)
save('common-text',rows('common',lambda x:x['kind']!='ui'),4)
