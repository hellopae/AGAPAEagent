# python3 -I check.py <batch> [samples] [translation file] : checks Output/Rae/en2/<batch>.json against the cut batch
import json,re,sys,random,os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')); n=sys.argv[1]
B=json.load(open(f'{R}/Output/Claudy/en2-batches/{n}.json')); E=json.load(open(sys.argv[3] if len(sys.argv)>3 else f'{R}/Output/Rae/en2/{n}.json'))
print(n,len(B),len(E),'ids match',[r['id'] for r in B]==[r['id'] for r in E])
V={'i','p','na','my'}; T=str.maketrans('๐๑๒๓๔๕๖๗๘๙','0123456789')
sl=lambda t:sorted(x for x in re.findall(r'\{([\w.]+)\}',t) if x not in V)
num=lambda t:sorted(x.replace(',','') for x in re.findall(r'\d[\d,.]*\d|\d',t.translate(T)))
for b,e in zip(B,E):
    t=e['en']; h=b['th']
    if re.search('[\u0e00-\u0e7f]',t) or not t.strip(): print('BAD',b['at'],t)
    if sl(h)!=sl(t) or re.search(r'\{(?:i|p|na|my)\}',t) or re.findall(r'\$\{[^}]*\}',h)!=re.findall(r'\$\{[^}]*\}',t): print('SLOT',b['at'],h[:90],'|',t[:90])
    if re.findall(r'<[^>]+>',h)!=re.findall(r'<[^>]+>',t): print('TAG',b['at'],h[:80],'|',t[:80])
    if num(h)!=num(t): print('NUM',b['at'],h[:120],'|',t[:140])
    if b['kind']=='name' and len(t)>36: print('LONGNAME',b['at'],h,'|',t)
random.seed(7)
for i in sorted(random.sample(range(len(B)),int(sys.argv[2]) if len(sys.argv)>2 else 16)): print('-',B[i]['kind'],B[i]['speaker'] or '',B[i]['th'][:230],'\n   =>',E[i]['en'][:300])
