from source import *
import hashlib
def gitread(s):return subprocess.check_output(['git','show','d10cfe1e:'+s])
def same(s):
 data=Path('../../../'+s).read_bytes()
 assert data==gitread(s)
 return hashlib.sha256(data).hexdigest()
files=[f'img/workers/{stem(n)}.{ext}' for n in zones for ext in ['webp','json']]+[rig[z]['walkSrc'] for z in order]+['src/worker-meal-rig-assets.js','src/worker-region-rig-assets.js']
record={s:same(s) for s in files}
Path('unchanged.json').write_text(json.dumps(record,indent=2))
p='img/preload-catalog.json'
a=json.loads(gitread(p));b=json.loads(Path('../../../'+p).read_text());g=json.load(open('generated.json'))
for z in order:
 item=f'img/workers/worker-{z}-carry-side-v1.webp'
 assert g['zones'][z].count(item)==1
 b['zones'][z].remove(item)
assert a==b
print('unchanged files:',len(files),'catalog delta: +4 new zone atlases')
