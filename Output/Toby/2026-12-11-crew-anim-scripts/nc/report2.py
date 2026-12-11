import json,re,os
from core import OUT
m=json.load(open('metrics.json')); st=json.load(open('stills.json'))
yama_walk=[r for r in m if r['id'].startswith('yama-book-walk')]
y_iou_max=max(r['iou']['mean'] for r in yama_walk); y_iou_min=min(r['iou']['mean'] for r in yama_walk)
y_low_max=max(r['low'] for r in yama_walk); y_low_min=min(r['low'] for r in yama_walk)
SK_FAR=0.0825; SK_EDGE=0.225
def kind(r):
    i=r['id']
    if re.search(r'-(idle|sit|sleep)(-|$)',i) or 'meal-eat' in i or 'meditate' in i or 'rig-idle' in i: return 'idle'
    if r['loop'] is False: return 'oneshot'
    if 'walk' in i or i.startswith('story-vertical') or re.search(r'worker-rig-(down|up|escort)-',i) or 'carry-walk' in i: return 'walk'
    return 'work'
def iou_flag(r):
    k=kind(r)
    if not r['iou']: return ''
    mean=r['iou']['mean']
    if k=='walk':
        if mean>=0.95: return '⚠'
        if mean>y_iou_max-0.0005 or (r['low'] or 0)>y_low_max: return '~'
    if k=='work' and mean>=0.95: return '⚠'
    if k=='work' and mean>=0.93: return '~'
    return ''
def haze_flag(r):
    h=r['haze']
    if h['far']>=0.05 or h['edge']>=0.20: return '⚠'
    if h['far']>=0.02: return '~'
    return ''
L=[]; A=L.append
A('# new-chars report (Toby, 11 ธ.ค. 2569)\n')
A('ภาพตัวละครที่เพิ่ม/แก้ใน `img/` ตั้งแต่ 1 ธ.ค. 2569 ที่คุณเป้ยังไม่ได้ดู · อ่านจาก `/Users/agapae/agapae-work/AVEGEE` อย่างเดียว (ไม่ได้แก้/commit/แตะเซิร์ฟเวอร์ 8942) · สคริปต์อยู่ที่ `Output/Toby/2026-12-11-crew-anim-scripts/` (ชุดใหม่ `nc/`)\n')
A('## วิธีหาไฟล์\n')
A('`git log --since=2026-12-01 --diff-filter=AM --name-only -- img` ได้ 475 ไฟล์ → ตัดพื้นหลัง/แผนที่/ต้นไม้/ราวรั้ว/เรือ/ระฆัง/ไอเทม/cutscene/ภาพเรื่อง/ไกด์ออก เหลือตัวละคร → ตรวจว่าโค้ดใน `src/` โหลดไฟล์นั้นจริงหรือไม่ (grep ชื่อไฟล์ + manifest) · ไฟล์ที่ไม่ถูกโหลดข้าม\n')
A('## วิธีวัดและเกณฑ์\n')
A('- **IoU เฟรมติดกัน**: alpha ≥128 ของเฟรม i ∩ i+1 ÷ ∪ บนผืนผ้าใบเดียวกัน (ท่าวนซ้ำวนรอบท้าย→แรก, ท่าครั้งเดียวไม่วน) · "ขา" = 35% ล่างของเงา')
A(f'- **อ้างอิง**: ท่าเดิน Yama แบบ rig 8 เฟรมที่เกมใช้จริง (`yama-book-walk-*` 16 ท่า): IoU mean {y_iou_min:.3f}–{y_iou_max:.3f}, ขา {y_low_min:.3f}–{y_low_max:.3f} (ท่าเดิน 4 เฟรมของลูกทีมเทียบตรง ๆ ไม่ได้ ดูรายงาน crew-anim)')
A('- เครื่องหมาย IoU: **⚠** = ท่าเดิน/ท่าทำงาน mean ≥ 0.95 (แทบไม่ขยับ) · **~** = ชนเพดาน Yama (ท่าเดิน mean สูงกว่า Yama ทุกท่า หรือขาสูงกว่า Yama / ท่าทำงาน ≥ 0.93) · ท่ายืนนิ่ง/หายใจ/กินข้าว (idle) ค่า IoU สูงโดยตั้งใจ ไม่ติดธง')
A(f'- **ค่าหมอก/ฉากหลังติดมา**: นับพิกเซล alpha 10–200 หลังย่อให้ตัวสูง 256 px · `edge` = ทุกพิกเซลกึ่งโปร่ง ÷ พิกเซลทึบ · `far` = เฉพาะกึ่งโปร่งที่ห่างจากส่วนทึบ ≥3 px (หมอกจริง ไม่ใช่ขอบ anti-alias) ÷ พิกเซลทึบ · **ตัวอย่างไม่ผ่าน `enemy-walk-vertical/mob-skeleton.webp` = edge {SK_EDGE:.3f} / far {SK_FAR:.4f}** · ที่ผ่านทั่วไป far < 0.01 · ธง **⚠** far ≥ 0.05 หรือ edge ≥ 0.20, **~** far ≥ 0.02')
A('- ผ้าใบเดิมของแต่ละ clip ใหญ่กว่าตัวมาก (เผื่อ) แล้วตัดให้พอดีทีหลัง · "ล้นช่อง" = ศิลป์ชนขอบผ้าใบเดิม · เท้า = ขยับของแถวพิกเซลล่างสุด/จุดศูนย์กลางเท้าตามแนวนอน (ท่าก้าวธรรมดาก็ขยับ จึงเทียบกับ Yama ได้อย่างเดียว ไม่ใช่เกณฑ์ผ่าน/ไม่ผ่าน)\n')
A('## ไฟล์ที่ตรวจ\n')
groups=[('01-yama-rig','Yama rig (yama-rig-v1 / yama-sword-rig-v1)','`src/yama-animation.js` (`drawYamaBook` ท่าเดิน/ยืน, `drawYamaSwordIdle`, `drawYamaHurt`, `drawYamaTea`), `src/yama-sword.js` (`drawYamaSword`)'),
('02-nira-rig','Nira rig hybrid (ข้อมูลเสริม)','ท่าเดินข้างของ Nira ที่เกมใช้อยู่ในรายงาน crew-anim · ท่า idle ของ hybrid ไม่ถูกโหลด (ดูหัวข้อข้าม)'),
('03-worker-rig','คนงาน (worker-rig-v1, workers/ meal+walk)','`src/workers.js` (`drawWorker`), `src/worker-meal-rig.js`, `src/worker-meal-rig-assets.js`, `src/worker-region-rig-assets.js`'),
('04-combat-atlas','Combat atlas (boss-combat-v1, crew-combat-v1)','`src/combat-sprites.js` + `img/combat-animation-v1/manifest.json`'),
('05-story-walk','Story walk (zone-boss, char-musashi-asia, char-home67)','`src/crew-walk-assets.js` (`storyWalkSheet`), `src/art.js` (`drawVerticalWalkFrame`)'),
('06-minigames','Minigame sprites','`src/minigames/stone-yard.js`, `station-drills.js`, `training/mirror.js`, `training/breath.js`')]
for folder,title,code in groups:
    A(f'### {folder} — {title}\n\nโค้ดที่โหลด: {code}\n')
    A('| clip | ไฟล์ภาพ | เฟรม | เวลา/เฟรม (ms) | หมายเหตุ |\n|---|---|---|---|---|')
    for r in m:
        if r['folder']!=folder: continue
        du=r['durs']; dtxt=(f"{du[0]:.0f}" if len(set(round(x) for x in du))==1 else ','.join(f'{x:.0f}' for x in du))
        A(f"| {r['id']} | `{r['src']}` | {r['n']} | {dtxt} | {r['note']} |")
    A('')
A('### 07-ko-foes-stills — ท่าล้มของศัตรู (ภาพนิ่ง 17 ไฟล์) · `img/combat-animation-v1/manifest.json` mode `ko`\n')
A('### 08-souls-stills — วิญญาณเรื่อง Z3/Z4 (ภาพนิ่ง: เต็มตัว + `-profile`) · โหลดผ่านคีย์ใน `src/art.js` (Z3_ART_KEY / Z4_ART_KEY) + `zone-boss-guide-v2` · `src/ui.js`\n')
A('## ไฟล์ที่ข้าม (เหตุผล)\n')
A('| ไฟล์/โฟลเดอร์ | เหตุผล |\n|---|---|')
for a,b in [
 ('`img/tree-clumps/*` (106), `img/map-zone1/*`, `img/frontier-route/*`, `img/frontier-rails/*`, `img/rooms-wide/*`','พื้นหลัง/แผนที่/ต้นไม้/ราวรั้ว ไม่ใช่ตัวละคร'),
 ('`img/boat/*`','เรือ/ระฆัง'),('`img/item-magic-clock*.webp`','ไอเทม'),
 ('`img/Asia/intro-zone2-*.webp`, `img/z1-events/cut-*`, `img/z2-events/cut-*`, `img/z4-events/cut-*`','cutscene/ภาพเรื่อง'),
 ('`img/workers/worker-*-carry*` (+ .json)','Codex กำลังวาดใหม่ (ตามใบงาน) · แถว 10/11 (carryThorns/carryShards) และแถว 1 (walk เดิม) ของ `worker-rig-v1` ก็ข้ามด้วยเหตุผลเดียวกัน/ถูกแทนที่'),
 ('`img/enemy-walk-vertical/*`','ทำแล้วในงานก่อน'),
 ('`img/crew-walk-vertical/<zone>/{taan,plerng,dam,kan,boon,guard,nira}.webp`','อยู่ในงาน crew-anim (ส่วน zone-boss / char-musashi-asia / char-home67 อยู่ในรายงานนี้)'),
 ('`img/crew-nira-walk-v3.webp`, `img/{Asia,West,CyberHell}/crew-nira-*-walk-v3.webp`','**โค้ดใน `src/` ไม่ได้โหลด** (ถูกอ้างโดย `scripts/art/rig-nira-hybrid.py` เท่านั้น) — เกมใช้ rig hybrid + sheet v2'),
 ('`img/nira-rig-v1/th/nira-th-poses.*`, `wake-frames.webp`, `nira-th.webp/.json`, `*.spine.json`, `*.atlas`','**ไม่ถูกโหลดโดย `src/`** (src ใช้เฉพาะ `*-hybrid.webp` ผ่าน `nira-rig-assets.js` ท่าเดิน) · idle ของ Nira ในเกมมาจาก `img/nira-idle-v1/<zone>.webp` (ไม่ใช่ไฟล์ใหม่) · ทำ GIF idle ของ hybrid ไว้ใน `02-nira-rig/` เพื่อข้อมูลเท่านั้น ไม่นับในผลสรุป'),
 ('`img/workers/worker-{asia,cyberhell,west}-meal-v5.webp`, `worker-th-meal-rig-v1/v2.webp`, `worker-th-side-walk-v2.webp`','ไฟล์ถูกลบ/แทนที่แล้ว (ไม่มีอยู่ใน main ปัจจุบัน)'),
 ('`img/minigames/hero-yama-fire-cast.webp`','5888×414 RGB ไม่มี alpha — เป็นภาพ cutscene/portrait มีพื้นหลัง (`object-fit:cover` ใน `.g5-casting`) ไม่ใช่สไปรท์ตัวละคร'),
 ('`img/minigames/lan-gold-drop.webp`, `lan-placed-rock.webp`, `mirror-lacquer-wall.webp`, `mirror-light-glint.png`, `mirror-light-shaft.png`','พร็อพ/เอฟเฟกต์ ไม่ใช่ตัวละคร'),
 ('`*.json`, `*.atlas`, `manifest.json`, `preload-catalog.json`','ข้อมูลกำกับ ใช้อ่านเฟรม/เวลาแล้ว ไม่ใช่ภาพ')]:
    A(f'| {a} | {b} |')
A('\n## ตาราง IoU ของเฟรมที่ติดกัน (min / mean / max) · ขา · ค่าหมอก\n')
A('| clip | ชนิด | n | IoU min/mean/max | ขา | far | edge | ธง IoU | ธงหมอก | เท้า y/x (px) | ชนขอบผ้าใบเดิม |\n|---|---|---|---|---|---|---|---|---|---|---|')
for r in m:
    if r['folder']=='02-nira-rig': continue
    i=r['iou']; f=r['foot']
    A(f"| {r['id']} | {kind(r)} | {r['n']} | {('%.3f/%.3f/%.3f'%(i['min'],i['mean'],i['max'])) if i else '-'} | {('%.3f'%r['low']) if r['low'] is not None else '-'} | {r['haze']['far']:.4f} | {r['haze']['edge']:.3f} | {iou_flag(r)} | {haze_flag(r)} | {('%d/%.0f'%(f['foot_y'],f['foot_x'])) if f else '-'} | {r['border'] or ''} |")
A('\n### ภาพนิ่ง (ค่าหมอก)\n')
A('| ภาพ | ขนาด | far | edge | ธง |\n|---|---|---|---|---|')
for k in ['ko','z3','z4','misc']:
    for s in st[k]:
        fl='⚠' if (s['far']>=0.05 or s['edge']>=0.20) else '~' if s['far']>=0.02 else ''
        A(f"| `{s['src']}` | {s['w']}×{s['h']} | {s['far']:.4f} | {s['edge']:.3f} | {fl} |")
open('report_body.md','w').write('\n'.join(L)+'\n')
print(len(L))
