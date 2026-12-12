import json,sys,collections,math
S='/private/tmp/claude-501/s/241400620575/scratchpad/'
T=json.load(open(S+'tables.json'))
byrect=collections.defaultdict(list)
for k,v in T.items(): byrect[k.split('|')[1]].append(v)
def run(path,z):
    seq=json.load(open(path))
    n=ok=bad=0;steps=collections.Counter();fast=0;ex=[]
    for wid,arr in seq.items():
        prev=None
        for t,s,wd,x,face,hh in arr:
            labs=byrect.get(','.join(map(str,s)),[])
            side=[l for l in labs if (l.startswith('thwalk') and z=='th') or l.startswith(f'regionwalk:{z}')]
            if not side: prev=None; continue
            idx=int(side[0].split(':f')[-1])
            exp=math.floor(max(0,wd)/(hh*24/320))%8 if wd is not None else None
            n+=1
            if exp is not None:
                if exp==idx: ok+=1
                else: bad+=1; ex.append((wid,idx,exp,round(wd,1),hh))
            if prev and t-prev[2]<45:
                d=(idx-prev[1])%8; steps[d]+=1
            prev=(0,idx,t)
    print(z,'side-walk draws',n,'frame==formula',ok,'mismatch',bad,ex[:4],'step diffs at <45ms frame gap',dict(sorted(steps.items())))
for z,p in [(a.split('=')[0],a.split('=')[1]) for a in sys.argv[1:]]: run(p,z)
