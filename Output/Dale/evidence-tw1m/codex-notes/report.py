from verify import *
import re
docs=Path('../../../docs/art-reviews/2026-12-12-tw1m')
rows=list(csv.DictReader(open('measurements.csv')))
assert len(rows)==192
def summary(log):
 s=Path(log).read_text()
 return ' · '.join(re.findall(r'^ℹ ((?:tests|pass|fail|skipped|cancelled|todo) \d+)',s,re.M)) or 'กำลังรัน'
def total(k,rs=rows):return sum(int(r[k]) for r in rs)
prompts=json.load(open('prompts.json'))
body="""# TW1m · คนงานเดินข้างแบกของ

ฐาน `d10cfe1e` ใช้ภาพขวา 12 ชุด × 8 เฟรม สะท้อนรอบจุดเท้าเพื่อวาดซ้าย ใช้ RGBA ของ asia-shards และ cyberhell-thorns จาก TW1l (`a351d85b`) ตรงกันทุกพิกเซลหลังถอด WebP

**ข้อยกเว้น** เมื่อวัด alpha ≥ 128 แบบเดียวกับ TW1l ภาพ west-carry, west-thorns และ west-shards ที่ F8 ทั้งสองทิศมีช่องว่างระหว่างขา 379 พิกเซล (ขวา x184–207, y257–298) มาสก์ช่องว่างตรงกับ walk F8 ทั้งหมด จึงไม่ผ่านเงื่อนไขไม่มีรูอย่างเคร่งครัด การปิดช่องนี้จะเปลี่ยนขานอกแถบเอว เลือกเก็บขาเดิมครบ อีก 186 ภาพไม่มีรู ทุกภาพมีตัวละครชิ้นเดียวเมื่อเชื่อมเพื่อนบ้าน 8 ทิศ และมีเท้าแตะแถว 319

## การประกอบและตรวจพิกเซล

- ใช้ ImageGen ในตัวแบบ edit กับภาพ walk F1 และอ้างอิงรูปทรงของจาก carry แถวขวา วาดท่อนบน 1 แผ่นต่อโซน แก้คอรวม 1 แผ่น แก้เอว 1 แผ่นต่อชุดใหม่ รวม 15 งาน แต่ละชุดใหม่ใช้ 3 ครั้ง รวมงานเกลี่ย ไม่มีการคัดแขน TW1c มาใช้ ไม่มี warp หรือ mesh ใช้ผลแก้คอและเอวเฉพาะในมาสก์ เกลี่ยเนื้อผ้าที่ขอบในระยะ 3 px
- ใส่หัว walk F1 โดยเก็บ RGB เดิมยกเว้นหมึกบริเวณสัมผัส เลื่อนทั้งหัว ลำตัว แขน มือ และของด้วย dx = 0 และ dy = 2 cos(π(F−1)/2) − 2 ได้ 0, −2, −4, −2 ซ้ำสองครั้ง ใช้ขาจาก TH_WALK_PARTS และ WORKER_REGION_RIGS ของเฟรมตรงกัน
- เทียบสีและเครื่องแต่งกายที่ 320 px ด้วยตา TH แขนเสื้อน้ำตาลขลิบทองสามเหลี่ยม, Asia ครามปลายแขนครีม, West น้ำเงินอมม่วงกับขนคอสีอ่อน, Cyberhell หนังเข้มและลายฟ้า ตรวจลายฟ้าชุดใหม่ 181 จุดต่อเฟรมจาก walk F1 เลื่อน (+6, 0) ก่อน bob สีและขนาดของสิ่งที่วาดใหม่ประเมินด้วยตา ไม่มีผลยืนยันว่ากรอบของและสีทุกจุดตรงชีตอ้างอิง ตรวจถาด TH ทั้งต้นฉบับและสเกล 1.041 ภาพเทียบ `<zone>-references.png` แสดงว่าไม้หนามใน TH และ Asia ดูสั้นลงเมื่อเทียบกับชีตเดิม สีทองที่ขอบแขน TH สว่างขึ้นเล็กน้อย ทั้งหมดอยู่ตำแหน่งเดิมตลอดลูปเมื่อหัก dy
- จุดสัมผัสคือขอบมาสก์หัวที่ติดชั้นรองในย่าน 3 × 3 ใช้ Y = 0.299R + 0.587G + 0.114B นับ halo เมื่อ Y หัวสูงกว่าชั้นรองเกิน 40 เทียบแขน มือ ของ และส่วนลำตัวในมาสก์คงที่หลังหัก dy เทียบขาที่เห็นนอกท่อนบนและแถบเอวกับ atlas เดินทุกเฟรม ตรวจซ้ำทั้งแถวตั้งแต่ y = 259 ลงไป ผลวัดจาก WebP lossless ที่ถอดกลับช่อง 320 ก่อนลดสี GIF
- จุดที่ควรดูซ้ำในลูป 320 px คือแนวกระเป๋า TH หนาม F3/F6, ปลายผ้า Asia F3/F7, ชายเสื้อ West F2/F6 และรอยพับใต้เข็มขัด Cyberhell F4–F6 การเปลี่ยนเงาและรอยพับในแถบเกลี่ยยังเห็นได้เมื่อขยาย

| ชุด | ImageGen ในงานนี้ | จุดสัมผัส / halo | จุดเทียบแขนและของ / ต่าง | จุดเทียบขา / ต่าง | รูที่พบ |
|---|---:|---:|---:|---:|---|
"""
for n in zones:
 rs=[r for r in rows if r['set']==n]
 body+=f"| {n} | {'0 (TW1l)' if n in approved else 3} | {total('contact',rs):,} / {total('halo',rs)} | {total('arm',rs):,} / {total('armDiff',rs)} | {total('legs',rs):,} / {total('legDiff',rs)} | {'F8 ซ้ายและขวา' if total('holes',rs) else 'ไม่มี'} |\n"
body+="""
## สะโพกและจังหวะ

ใช้ y แรกที่เข้าเกณฑ์สีของเข็มขัดหรือผ้าคาดในสองแถบ แล้วเฉลี่ยตาม TW1l คอลัมน์สุดท้ายคือค่าเฉลี่ย F1/F5 ลบค่าเฉลี่ย F3/F7 เทียบกับระยะยกที่กำหนด 4 px ตัวเลขนี้เป็นการประมาณจากเครื่องแต่งกาย แขนที่ทับเข็มขัดมีผลต่อการวัด โดยเฉพาะ West F3/F7 ซึ่งค่ากลับทิศ คงสูตร 4 px ทุกโซนตามใบงาน

| ชุด | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | ระยะวัด (px) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
"""
for z in order:
 vals,delta=measure(z)
 for t in types:body+='| '+z+'-'+t+' | '+' | '.join(f'{v:g}' for v in vals+[delta])+' |\n'
body+="""
| โซน | ช่วง x สองแถบ รวมปลาย | y เริ่มถึง 224 | เกณฑ์สี RGB |
|---|---|---:|---|
| TH | 128–131, 130–133 | 193 | R > 122, R−G > 30, G−B > 21 |
| Asia | 155–159, 160–164 | 180 | R−G > 35, G < 70 |
| West | 154–157, 158–161 | 193 | R > 81, R−G > 23, G−B > 6 |
| Cyberhell | 157–160, 160–163 | 194 | R > 110, R−G > 34 |

## Atlas และการวาดในเกม

หนึ่ง WebP ต่อโซน เก็บเฉพาะหันขวา 24 กรอบ มีพื้นที่โปร่ง 3 px รอบแต่ละกรอบ JSON เรียงค่าเป็น x, y, width, height, offsetX, offsetY ในช่อง 320 × 320 จุดเท้า (160,320) เรียก thaiSideWalkFrame ด้วยระยะสะสมและความสูงหลังคูณสเกล ทุก 24 px ต้นฉบับเลื่อนหนึ่งเฟรม หยุดที่ F1 แถว 2/3 กับกรณี atlas ไม่พร้อมยังเรียก drawStrip บนชีตเดิม

| ไฟล์ใน img/workers | ขนาด (px) | WebP (ไบต์) | JSON (ไบต์) |
|---|---|---:|---:|
"""
size=0
for z in order:
 p=filename(z)
 w,h=Image.open(p.with_suffix('.webp')).size
 a,b=[p.with_suffix('.'+e).stat().st_size for e in ['webp','json']]
 size+=a+b
 body+=f'| {p.name} | {w} × {h} | {a:,} | {b:,} |\n'
body+=f"""
รวม **{size:,} ไบต์** จากงบ 5,000,000 ไบต์ รัน `node scripts/make-preload-catalog.mjs` โดยใช้สำเนา index ชั่วคราวเพื่อให้สคริปต์เห็นไฟล์ใหม่ สคริปต์สร้างรายการอื่นเพิ่มและเรียงรายการเดิมใหม่ด้วย จึงใช้เฉพาะ 4 รายการที่สร้างในโซนถูกต้อง รักษารายการและลำดับเดิมที่เหลือ

## ผลทดสอบ

- `node --test tests/*.test.mjs` — {summary('tests.log')}
- ชุดเฉพาะ TW1, TW1m, worker-walk-a3, worker-rig-live และ worker-meal-motion — {summary('focused.log')}
- ตรวจ Canvas โดยเรียก drawWorker กับ @napi-rs/canvas ที่ 48 px วาดจาก atlas 24 ครั้งต่อเฟรม × 8 เฟรม Chromium เริ่มทำงานไม่ได้ใน sandbox จึงยังไม่มีผลจากเบราว์เซอร์จริง
- เทียบภาพ Canvas ที่ขนาดต้นฉบับกับภาพ WebP เต็มช่องแยกเฟรมโดยใช้เงาและจุดเท้าเดียวกัน ทั้ง 192 ภาพต่าง 0 ช่องสี เมื่อใช้ PNG เป็นภาพเทียบแทน ค่า alpha และสีส่วนทึบตรงกัน แต่ RGB ส่วนกึ่งโปร่งใสมีผลต่างสูงสุด 1.993 จาก 255 เมื่อถ่วงด้วย alpha บน Node Canvas ผลต่างนี้ไม่พบเมื่อใช้ WebP ทั้งสองฝั่ง
- การรันทั้งโครงการครั้งแรกมี 1 รายการอ่านส่วนหัว WebP ว่างระหว่างแพ็กซ้ำ เก็บ log แยกใน `tests-during-pack.log` ผลด้านบนมาจากการรันหลังปิดไฟล์ครบ
- ตรวจ 30 ไฟล์เทียบกับ `d10cfe1e` รวมชีต carry เดิมและ JSON 24 ไฟล์ ภาพเดิน 4 ไฟล์และตาราง rig 2 ไฟล์ ตรงกันทุกไบต์ เก็บ SHA-256 ใน `unchanged.json`
- หลักฐานอยู่ใน `output/coordination/2026-12-12-tw1m/` เฉพาะ worktree มีภาพรวม `all-12-sets-48px.gif` ภาพเรียงเฟรมและ GIF 320 px รายชุด ผลวัด `measurements.csv` และ prompt เต็มใน `metrics.md` กับ `prompts.json`
"""
(docs/'metrics.md').write_text(body)
body+='\n## Prompt ที่ใช้ต่อชุด\n\n'
for n in zones:
 keys=[] if n in approved else [zone(n),'neck',n+'-hip']
 body+=f"- {n} — "+(', '.join(keys) if keys else 'ใช้ TW1l เดิม ไม่มีการ generate เพิ่ม')+'\n'
for key,data in prompts.items():
 body+=f"\n### {key}\n\n"+' · '.join('inputs/'+i+'.png' for i in data['inputs'])+'\n\n'+data['prompt']+'\n'
body+='\n## Prompt จากต้นแบบ TW1l และ TW1j F1 ที่ใช้เดิม\n'
for item in json.loads((J/'prompts.json').read_text()):
 if item['frames'][0]==1:body+='\n### '+item['name']+' · TW1j\n\n'+item['prompt']+'\n'
for item in json.loads((L/'prompts.json').read_text())['jobs']:body+='\n### TW1l · '+item['usage']+'\n\n'+item['prompt']+'\n'
Path('metrics.md').write_text(body)
