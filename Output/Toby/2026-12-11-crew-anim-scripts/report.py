import json,os
from lib import *
d=json.load(open('../sheets.json')); j=json.load(open('iou.json')); j2=json.load(open('iou2.json'))
c=j['crew']; y=j['yama']; c2=j2['crew']; y2=j2['yama']
OUT='/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-11-crew-anim/'
ZONES=['th','asia','west','cyberhell']; CHO=['taan','plerng','dam','kan','boon','guard','nira']
ymax_mean=max(v['mean'] for v in y.values()); ymax_side=max(v['mean'] for k,v in y.items() if k.split(':')[1] in('left','right'))
ymax_vert=max(v['mean'] for k,v in y.items() if k.split(':')[1] in('up','down'))
ylow_vert=max(v['low_mean'] for k,v in y2.items() if k.split(':')[1] in('up','down'))
ylow_side=max(v['low_mean'] for k,v in y2.items() if k.split(':')[1] in('left','right'))
L=[]
A=L.append
A('# crew-anim report (Toby, 11 ธ.ค. 2569)\n')
A('GIF ท่าเดินของลูกทีมยมทูต + Guard ครบ 4 โซน × 7 ตัว (อ่านจาก /Users/agapae/agapae-work/AVEGEE อย่างเดียว ไม่ได้แก้/commit อะไรใน repo นั้น)\n')
A('## วิธีทำและสมมติฐาน\n')
A('- ท่าข้าง: ใช้ sheet จาก `src/crew-walk-assets.js` (`crewWalkSheet`) ตามโซน ตำแหน่งเฟรม/ox/oy/rightFacing/heightScale ตามที่ `drawWalkFrame` ใน `src/art.js` วาดจริง · วาดหันขวา (face=+1)')
A('- **นิรา ท่าข้าง** เกมไม่ใช้ sheet v2 แต่ใช้ rig 8 เฟรม (`src/nira-rig-walk.js` + `src/nira-rig-assets.js`, ภาพ `img/nira-rig-v1/<zone>/nira-<zone>-hybrid.webp`) เมื่อ `drawCrewWalk` ถูกเรียก ผมจึงประกอบเฟรมจาก rig ตามนั้น')
A('- ท่าเดินลง/ขึ้น: `img/crew-walk-vertical/<zone>/<name>.webp` 896×400 (4×2) ตาม `drawVerticalWalkFrame` (แถวบน = ลง, แถวล่าง = ขึ้น)')
A(f'- ความเร็ว: เฟรมผูกกับระยะเดิน (art.js: 14 หน่วย/เฟรม) · ความเร็วเดินบนแผนที่โซน 190 หน่วย/วินาที (ค่าจากคอมเมนต์ใน `src/walk-motion.js`) → **{TICK4:.1f} ms/เฟรม ≈ 13.6 fps** · นิรา rig 7 หน่วย/เฟรม → ~36.8 ms/เฟรม ≈ 27 fps · GIF ปัดเป็น 1/100 วินาทีแบบสะสมเศษ ค่าเฉลี่ยจึงตรง แต่ความเร็วเดินจริงของลูกทีมแต่ละตัวในเกมผมไม่ได้วัดแยก (ใช้ 190 ทุกตัว)')
A('- ขนาดตัว: เท่าเกมบนแผนที่ (CREW_H 82 × `characterScale`: guard 1.25, nira 0.95, ที่เหลือ 1.0) ขยาย 2× · เส้นฐาน (เท้า) เส้นเดียวกันทุกท่า · พื้น #2a2a2e · ไม่วาดเงา/ไม่แก้สีภาพ')
A('- ใน GIF นิราเดิน 8 เฟรม ท่าลง/ขึ้นของทุกตัวเป็น 4 เฟรม จึงขยับทุก 2 เฟรมของไฟล์นิรา')
A('- IoU = (alpha ≥128 ของเฟรม i ∩ เฟรม i+1) ÷ (∪) วัดบนผืนผ้าใบเดียวกันตามตำแหน่งที่วาดจริง วนรอบ (ท้ายสุด→เฟรมแรก) เฟรมติดกันทั้งหมด · "ล่าง" = เฉพาะ 35% ล่างของเงา (ขา) เพื่อดูว่าขาขยับจริงไหม\n')
A('## ไฟล์ที่เกมใช้ (path ต่อตัว)\n')
A('| โซน | ตัว | ชื่อ | ท่าข้าง (ไฟล์ต้นทาง) | เฟรม | ท่าลง/ขึ้น |\n|---|---|---|---|---|---|')
for z in ZONES:
    for k in CHO:
        i=d[f'{z}:{k}']
        src=i['rig']['src']+' (rig 8 เฟรม)' if i['rig'] else i['sheet']['src']
        mir='mirror' if (not i['sheet']['rightFacing']) and not i['rig'] else ''
        A(f"| {z} | {k} | {i['name']} | `{src}` | {8 if i['rig'] else 4} | `{i['vertical']}` |")
A('\n## ตาราง IoU ของเฟรมที่ติดกัน (min / mean / max)\n')
A(f'เทียบกับ Yama (`img/hero-yama-walk-4dir-v2.webp` และไฟล์ตามโซน): mean ต่อแถวช่วง **{min(v["mean"] for v in y.values()):.3f}–{ymax_mean:.3f}** (ข้าง ≤ {ymax_side:.3f}, ลง/ขึ้น ≤ {ymax_vert:.3f}) · IoU ส่วนขา ข้าง ≤ {ylow_side:.3f}, ลง/ขึ้น ≤ {ylow_vert:.3f}\n')
A('### Yama (อ้างอิง)\n\n| โซน | ทิศ | min | mean | max | ขา(35% ล่าง) mean |\n|---|---|---|---|---|---|')
for k,v in y.items():
    z,dr=k.split(':'); A(f"| {z} | {dr} | {v['min']:.3f} | {v['mean']:.3f} | {v['max']:.3f} | {y2[k]['low_mean']:.3f} |")
A('\n### ลูกทีม/Guard\n\nเครื่องหมาย: **⚠** = mean สูงกว่า Yama ทุกแถวของทิศประเภทเดียวกัน (น่าจะแทบไม่ขยับ) · **~** = ชนขอบบน (≥ ค่าสูงสุดของ Yama ภายใน 0.003 หรือ IoU ส่วนขาเกินช่วงของ Yama)\n')
A('| โซน | ตัว | ข้าง min/mean/max | ข้าง ขา | ลง min/mean/max | ลง ขา | ขึ้น min/mean/max | ขึ้น ขา | หมายเหตุ |\n|---|---|---|---|---|---|---|---|---|')
flags={}
for z in ZONES:
    for k in CHO:
        r=c[f'{z}:{k}']; r2=c2[f'{z}:{k}']; cells=[]; notes=[]
        for nm,lim,limlow in [('side',ymax_side,ylow_side),('down',ymax_vert,ylow_vert),('up',ymax_vert,ylow_vert)]:
            m=r[nm]; mark=''
            if m['mean']>lim: mark='⚠'; notes.append(f'{nm} mean สูงกว่า Yama')
            elif m['mean']>=lim-0.003 or r2[nm]['low_mean']>limlow: mark='~'; notes.append(f'{nm} ชนขอบบนของ Yama')
            cells.append((f"{m['min']:.3f}/{m['mean']:.3f}/{m['max']:.3f}{mark}",f"{r2[nm]['low_mean']:.3f}"))
        if k=='nira': notes.append(f"rig 8 เฟรม: step-2 (เทียบเท่า 4 เฟรม) mean {r2['side']['step2_mean']:.3f}, ขา {r2['side']['low_step2_mean']:.3f}")
        if sum(1 for s in r['side']['strays'] if s)>0: notes.append('มีจุดแยก (pixel ลอย) ในเฟรมข้าง')
        A(f"| {z} | {k} | {cells[0][0]} | {cells[0][1]} | {cells[1][0]} | {cells[1][1]} | {cells[2][0]} | {cells[2][1]} | {'; '.join(notes)} |")
open(OUT+'report.md','w').write('\n'.join(L)+'\n')
print(ymax_side,ymax_vert,ylow_side,ylow_vert)
