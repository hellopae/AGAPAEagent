import json, sys
def bins(draws, dpr, step=50):
    t0=min(d['t'] for d in draws); out={}
    for d in draws:
        k=int((d['t']-t0)//step); wgt=d['a']*d['w']*d['h']/(dpr*dpr)
        o=out.setdefault(k,[0,0,0]); o[0]+=wgt; o[1]+=wgt*d['X']/dpr; o[2]+=wgt*d['Y']/dpr
    return {k*step:(v[1]/v[0], v[2]/v[0], v[0]) for k,v in sorted(out.items()) if v[0]>0}
if __name__=='__main__':
    d=json.load(open(sys.argv[1])); dpr=float(sys.argv[2]) if len(sys.argv)>2 else 1
    for k,(x,y,w) in bins(d,dpr).items(): print(k, round(x,1), round(y,1), int(w))
