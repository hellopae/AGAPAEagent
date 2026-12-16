---
name: map-markup-extract
description: แปลงภาพที่คุณเป้วาดทับ screenshot แผนที่เกม AVEGEE (ทาแดง = เดินไม่ได้, วาดไอคอนต้นไม้/ของตกแต่ง) ให้เป็นข้อมูลที่โค้ดใช้ได้ — walk mask PNG ขนาดภาพจริง + รายการตำแหน่ง JSON — แล้วเขียนใบงาน Codex ล้างของบนทาง ใช้เมื่อคุณเป้ส่งรูป "เส้นทางที่เดินได้" หรือ "ตำแหน่งวางต้นไม้" ของแผนที่เมือง/ชายแดน
---

# map-markup-extract — จากภาพวาดทับ → mask + ตำแหน่ง

ต้นแบบ: ชายแดน 1–2 วันที่ 23 ต.ค. 2569 (`Output/Claudy/frontier12/`, ใบงาน `briefs/2026-10-23-avegee-f12-*`)

## 1. จับคู่ screenshot กับภาพพื้นหลังจริง (ห้ามข้าม)
ภาพของคุณเป้คือ screenshot (มี minimap, ป้าย, ตัวละคร, ขนาดไม่ตรงภาพ) — **อย่าเดา scale เอง**
- ORB 5000 จุด + BFMatcher(Hamming, crossCheck) 800 คู่ที่ดีสุด → `cv2.estimateAffinePartial2D(..., ransacReprojThreshold=3)`
- ผ่านเมื่อ inliers ≥ ~150 และ scale ใกล้ ภาพจริง/screenshot (ชายแดน 1–2: 0.6704, offset y ≈ +4.5)
- inliers ≤ 10 = ไม่ใช่ภาพเดียวกัน (เช่น ภาพธีมคนละรุ่น) → ถามคุณเป้ว่าวาดบนภาพไหน

## 2. Walk mask จากการทาแดง
- แดง = `R − max(G,B) > 90` และ `R > 180` · ตัดมุม minimap ทิ้ง
- warp ด้วย affine (INTER_NEAREST) → open 5×5, close 7×7 → เก็บ component > 3000 px
- ตรวจ: ต้องได้ **ผืนเดียว** (ถ้าได้หลายผืน = ทางขาด รายงานคุณเป้) · ทำ overlay มืดนอก mask แล้ว **Read ดูเอง**

## 3. ตำแหน่งไอคอนที่วาด (ต้นไม้ ฯลฯ) — `trees_match.py <threshold>`
- stroke = (diff กับภาพจริงที่ warp กลับ > 110) & สีอิ่ม · แดง H≤6/≥175, เขียว H 30–75 (เขียวอ่อน median H≈43, เขียว ≈64)
- template = ไอคอนที่อยู่โดดๆ 1 ตัว (crop จาก stroke) → `matchTemplate` TM_CCOEFF_NORMED บนภาพ blur σ3, NMS 0.4 เท่าไอคอน
- **กับดัก:** พื้นที่ว่างได้คะแนน 1.00 (NaN/หารศูนย์) → `nan_to_num` + กรอง **coverage < 0.4** (TM_CCORR ของ stroke ดิบ / T.sum()) ไม่งั้นได้ 150 แทน 80
- ไอคอนที่วาดใหญ่กว่า template จะหลุด → ดูภาพกล่องแล้วเติมเอง (`big:true`)
- พิกัด = **โคนต้น** (กลางล่างของกล่อง) แปลงด้วย affine → 0–1 ของภาพจริง
- โคนที่ตกใน mask → ดันไปจุดนอก mask ที่ใกล้สุด + 6px, เก็บ `moved_from` แล้วแจ้งคุณเป้

## 4. ใบงาน Codex
- เก็บ input ใน `Output/Claudy/<slug>/` (mask png + json + overlay jpg) แล้ว commit — Codex อ่านพาธนอก worktree ได้
- **โค้ด:** mask เป็นคอลัมน์ข้อมูลต่อ route/zone · route ไม่มี mask ใช้ mask ที่สร้างจากระบบเดิม (กันพฤติกรรมเปลี่ยน)
- **ภาพล้างของบนทาง — กับดักที่เสียไป 1 รอบ:** อย่าสั่ง "นอก mask ห้ามเปลี่ยนสักพิกเซล" — เสา/ต้นไม้สูงมียอดยื่นออกนอกทาง จะลบได้แค่หินเล็ก ให้สั่งแบบ **ลบทั้งชิ้นตามรายการเลข, แก้ได้ภายในกรอบ silhouette + 12px, นอกกรอบห้ามเปลี่ยน, เก็บราว/บันได/น้ำ** ตั้งแต่รอบแรก (ดู `briefs/2026-10-23-avegee-f12-art2-clear-path.md`)
- ภาพกับโค้ดรันขนานได้: ให้รันโค้ดคง `background` เดิม แล้ว Claudy สลับชื่อไฟล์ภาพตอน merge

## ห้อง/อาคาร (ภายใน) — ตั้งแต่ 10 ธ.ค. 2569 (SL1 ศาลาน้ำชาโซน 1)
คุณเป้ส่งภาพหน้าจอห้อง 2 ใบ: ใบ "walk" (ส่วนสว่าง = เดินได้, ที่เหลือทำมืด) + ใบ "layer" (ทาแดง = ชั้นบนยามา) · แดงที่ทับ HUD ไม่ใช่ของฉาก
- เก็บใน `Output/Claudy/<date>-<room>-walk/input/` + .gitignore ทันที → ใบงาน Codex ตามแบบ `briefs/2026-12-10-avegee-sala-th-walk-front-codex.md`
- AVEGEE มี `scripts/room-markup-extract.py` แล้ว: ต้องใส่ `--reference <ภาพเกมก่อนทาสี ขนาดเดียวกัน>` · `walk.json` ที่ได้เป็นร่างหยาบ ต้องเกลา polygon ก่อนใส่ `room.walk` (src/room.js) · ชั้นหน้า = `img/rooms-wide/<room>-front-vN.webp` (+ เฟอร์นิเจอร์กลางห้องแยกไฟล์ y-sort ตามเส้นฐาน)
- ตั้งแต่ 12 ธ.ค. มีใบที่ 3 "build" (ทาแดง = สิ่งกีดขวาง y-sort เดินผ่านไม่ได้ + เจาะ hole ใน walk) · ใบงานล่าสุด `briefs/2026-12-16-avegee-sl5-lan-walk-codex.md`
- **กับดักเงาเมฆสี่เหลี่ยม:** `src/room-open-areas.js` ห้องที่ไม่มี OVERRIDES ของตัวเองตกไปใช้ `WIDE.floor` (คางหมูอันเดียว) → เงาเมฆเป็นแผ่นสี่เหลี่ยม · ทุกครั้งที่ทำห้องใหม่ ให้ใบงานสั่ง `cloud` ตามรูปอาคารของภาพนั้นด้วย (ต้นแบบ `th-tarang-v2`, `KRATA_TH`) · งานกวาดทุกห้อง = `briefs/2026-12-16-avegee-rs1-room-weather-codex.md`
- เรียก Codex: `openai-worker.py --task <พาธไฟล์ใบงาน>` — ส่ง **พาธ** ไม่ใช่เนื้อหา (`"$(cat brief)"` พังด้วย File name too long)
