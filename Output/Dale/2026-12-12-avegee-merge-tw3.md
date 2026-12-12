# Dale — AVEGEE merge TW3 + TW3b (ท่าเดินมือเปล่าอสูรผู้ช่วย 4 โซน) — 2026-12-12

ผล: **PASS ครบข้อ 1–9** · merge `cafabe3c` เข้า main ที่ `45b5b6b7` · push แล้ว (`45b5b6b7..cafabe3c`)

## อะไรเปลี่ยน
- merge `--no-ff` ชื่อ "TW3:" ของ branch TW3b (`17f8cdea`, รวม TW3 `237945d4` ไว้แล้ว)
- ภาพ: `img/workers/worker-{th,asia,west,cyberhell}-sheet-v2.webp` (เพิ่มแถว 12 เก็บเฟรมเดินข้าง 5–8 → 13 แถว) · `worker-{asia,west,cyberhell}-walk-meal-v4.webp` และ `worker-th-side-walk-v3.webp` (ชุดเดินข้างเป็น 8 เฟรม) · `img/worker-rig-v1/*-walk.webp` (แถว 1 เดินข้าง 8 เฟรม, แถว 4/5 เดินหน้า/หลังวาดใหม่)
- โค้ด: `src/workers.js` (เฟรมเดินข้างผูกกับระยะเดินจริง `walkDistance` สะสมเฉพาะแกน x, ตกไปใช้แถว 12 ของ sheet-v2) · `src/worker-meal-rig.js` (`thaiSideWalkFrame(time,distance,height)` ก้าวละ `height*24/320`) · `src/room.js` (ส่ง `walkDistance` ตอนเดินเข้าห้องน้ำชา) · ตารางพิกัด `worker-rig-assets.js` `worker-region-rig-assets.js` `worker-meal-rig-assets.js` · สคริปต์ส่งออก `scripts/art/export-worker-canvas.py` `rig-worker-meal.py` `worker-region-approved-walk.json` · เทสต์ 6 ไฟล์ปรับให้ตรงของใหม่ · cache tag ใน `index.html` (`20261212-tw3-tw3b`, `…-tw3b`)
- ไฟล์ carry (`worker-*-carry*`) ไม่ถูกแตะ (ไม่อยู่ใน diff) · atlas `*-work.webp` ไม่ถูกแตะ
- ถอดออกจาก tree: `output/coordination/2026-12-12-tw3b/{metrics.md,pixel-hashes.json}` (ไฟล์ยังอยู่ในเครื่อง ไม่เข้า git) + `.gitignore` เพิ่ม `/output/coordination/2026-12-12-tw3/` และ `/output/coordination/2026-12-12-tw3b/` ทั้งโฟลเดอร์ (แก้ชน `.gitignore` กับ sr1b/sr2/sr2b ที่ main เพิ่มไว้ รักษาของทั้งสองฝั่ง; `index.html` รวมอัตโนมัติ ไม่ชน)

## ทำไม
ท่าเดินเปล่าของอสูรผู้ช่วยเดิมวาดคนละสไตล์กับชุดใหม่ และจังหวะขาไถล — Codex วาดใหม่ทั้ง 4 โซน คุณเป้ผ่านแล้ว (12 ธ.ค.) มีรอยต่อเล็กที่ Cyberhell เฟรม 4 / Asia เฟรม 7 ที่รับได้

## ผลตรวจ
1. รีวิวโค้ด: พิกัดเฟรมทุกตารางอยู่ในขอบภาพ ไม่มีเฟรมว่าง · สูตรเฟรมเดินข้าง = `floor(walkDistance / (h*24/320)) % 8` ตรงกับที่วาดจริง 100% (th 231/231, asia 30/30, west 2387/2387 เฟรมที่จดไว้) · แถวท่า idle/แบกหนาม/แบกเศษ (แถว 0,10,11) พิกเซลเหมือนเดิมทุกเฟรมทุกโซน (เทียบกับ `1e5c7a68`) · แถว 1/4/5 เปลี่ยนตามงาน
2. เส้นเท้า 8 เฟรมเดินข้างเท่ากันหมด (y=320 ในช่อง 320) หัวขยับ ≤ 21px/320 (cyberhell สูงสุด)
3. carry ไม่ถูกแก้
4. merge `cafabe3c`
5. เทสต์ชุดเต็ม `node --test tests/*.test.mjs`: **2942 pass / 0 fail** (576 วินาที)
6. ในเกม (Chromium headless + Playwright, `http://127.0.0.1:8942` จาก `/Users/agapae/agapae-work/AVEGEE` ที่ merge แล้ว, ไม่แตะเซิร์ฟเวอร์เดิม): จ้างผู้ช่วย 6 คนต่อโซน ปล่อยเดินกลับจุดยืน → ไม่มี pageerror ไม่มี HTTP ≥400 · เฟรมว่างที่จดได้ = 0 · ท่าทำงาน 12 สถานะ (idle เดินข้าง/หน้า/หลัง สร้าง ซ่อม ดูแล ตัดหนาม เก็บเศษ แบกหนาม แบกเศษ ทำอาหาร) วาดครบ 4 โซน ไม่ว่าง (`work-poses-4-zones.png`)
7. push main สำเร็จ · Deploy Pages รัน `48924644658` **ล้ม** ที่ guard "artifact over 1 GB" (staged 1,015,694,558 bytes) — ตามที่ใบงานบอก ไม่ถือว่าตก งาน DR1 กำลังแก้ · Pages บนเว็บจริงจึงยังเป็นรุ่นก่อนหน้า
8. ลบ worktree + branch ทั้ง 2 run แล้ว ทั้ง local และ remote (`a8d1b3c0`, `ad423eff`) · ไม่แตะ TW1c `cae8dafe`, TW1d `9b57339e`, `037dee5b` หรือ run ที่กำลังทำอยู่

## ข้อจำกัดของการตรวจ (บอกตามจริง)
- headless render ช้า (~6–8 เฟรม/วินาที ตอนมีภาพหน้าจอ) จึงวัด "เฟรมต่อเฟรมติดกัน" ที่ 60 fps ไม่ได้ — ใช้วิธีเทียบเฟรมที่วาดกับสูตรระยะเดินแทน (ตรง 100%) กับดูภาพจริง
- ใน Cyberhell คนงานเดินไม่บ่อยในช่วงที่จด (จดได้แค่ 2 draw ที่ผ่าน spy) ตัวเลขเลยมีน้อย — ภาพหน้าจอเดินข้าง/หน้า/หลังได้ครบ และตารางเฟรม 8 ชุดตรวจแบบ static แล้ว · West ไม่ได้ภาพเดินหน้า/หลังในรอบนี้ (มีเดินข้างซ้าย/ขวา) · ภาพในเกมแต่ละชุด 3 ช็อตอาจเป็นคนงานคนละตัว เป็นหลักฐานว่าเรนเดอร์ปกติ ไม่ใช่ลำดับเฟรมต่อเนื่อง — ลำดับเฟรมต่อเนื่องดูที่ `side-walk-8-frames-4-zones.png`
- ไม่ได้ตรวจท่ายกอาหาร/กินข้าว (`meal`) ในเกมโดยตรง: ไฟล์/พิกัด meal ไม่ถูกแตะ (`worker-*-meal-v*.webp`, `meal` ใน region rig เหมือนเดิม) + เทสต์ `worker-meal-motion` ผ่าน
- ต้องตั้ง state ตรง: ปลดล็อกจ้างคนงาน (`bossCleared.th`), ข้ามเหตุการณ์ช่วยตัวประกัน west/cyberhell (`westHypnotized`/`cyberRescue` = cleared) เพราะระหว่างนั้นเกมซ่อนคนงานอยู่

## หลักฐาน
`Output/Dale/evidence-tw3/` — `side-walk-8-frames-4-zones.png` (8 เฟรมเดินข้าง 4 โซน) · `work-poses-4-zones.png` · `<โซน>-{side-left,side-right,down,up}-{0,1,2}.png` (ภาพในเกม) · `*-sideseq.json` `report.json` (ข้อมูลดิบ) · สคริปต์ตรวจ `evidence-tw3/scripts/` (`check_tw3.py` เดินในเกม, `poses.py` ท่าทำงาน, `analyze2.py`; ต้องเปิดเซิร์ฟเวอร์ 8942 ก่อน) หลักการ: ครอบ `drawWorker` ผ่าน `page.route` + spy `drawImage`

## ตรวจซ้ำ (Chris / คุณเป้)
เปิด http://127.0.0.1:8942/index.html กด Cmd+Shift+R → จ้างอสูรผู้ช่วย → ปล่อยให้เดินข้างซ้าย/ขวา ขึ้น/ลง ในโซน 1–4 (เซิร์ฟเวอร์ PID 97260 รันจาก `/Users/agapae/agapae-work/AVEGEE` ซึ่งตอนนี้คือ main `cafabe3c`) · ดูว่าขาไม่ไถล ไม่มีเฟรมกระโดด

## Rollback
`git revert -m 1 cafabe3c` บน main แล้ว push (รวมไฟล์ภาพ ~13 ไฟล์ + โค้ด 13 ไฟล์) · branch ของ Codex ถูกลบแล้ว กู้ได้จาก commit `17f8cdea` / `237945d4` (ยังอยู่ใน history ของ main)
