import json, sys
d=json.load(open(sys.argv[1]))
r=d['reps'][0]; lg=r['log']; dr=r['draws']; cw,cr,sw=r['cvw']; dpr=cw/sw
e=lg[0]; t=e['tg'][0]; truth=e['truth']
_,k,v=min(((abs(v['h']-t['h']),k,v) for k,v in truth.items() if k.startswith('foe')), key=lambda z:z[0])
ch=v['h']
print('target anchor (log - truth) dx %.1f dy %.1f'%(t['x']-v['x'],t['y']-v['y']))
exp={'floor disc (w 3.2ch)':(3.2*ch, v['x'], v['y']+ch/2-.05*ch), 'ring ball above head (w 1.4ch)':(1.4*ch, v['x'], v['y']-ch/2-.32*ch)}
for name,(w,ex,ey) in exp.items():
    vs=[x for x in dr if abs(x['w']/dpr-w)<0.05*w and (x['Y']/dpr-ey)**2<(0.6*ch)**2 and abs(x['X']/dpr-ex)<ch]
    if not vs: print(name,'no draws'); continue
    ox=[x['X']/dpr-ex for x in vs]; oy=[x['Y']/dpr-ey for x in vs]
    print('%s: n=%d  dx mean %.2f max|.| %.2f ; dy mean %.2f max|.| %.2f'%(name,len(vs),sum(ox)/len(ox),max(map(abs,ox)),sum(oy)/len(oy),max(map(abs,oy))))
