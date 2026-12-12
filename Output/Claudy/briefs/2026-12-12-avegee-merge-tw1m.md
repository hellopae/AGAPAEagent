# ใบงาน Dale: รีวิว + merge ท่าเดินข้างแบกของ 12 ชุด (TW1m)

## บริบท
- **repo ที่ใช้:** `/Users/agapae/agapae-work/AVEGEE` (main `d10cfe1e`) **ห้ามใช้หรือ push จาก `Documents/.../AVEGEE`**
- คุณเป้ผ่านต้นแบบ TW1l แล้ว และสั่งให้ทำครบ 12 ชุดพร้อมต่อเข้าเกม (12 ธ.ค.)
- Claudy ดู contact sheet ทั้ง 12 ชุดแล้ว: ภาพดี แขนตรงกับท่าเดินมือเปล่าทุกโซน หัวนิ่ง
- **branch:** `codex/20261212T133211Z-2ffcf629` commit `4fe88181` (ต่อจาก main ตรง)
  - worktree `/Users/agapae/agapae-work/.codex-worktrees/20261212T133211Z-2ffcf629`
  - รายงาน Codex: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Codex/runs/20261212T133211Z-2ffcf629/report.md`
  - หลักฐาน (ไม่ commit): `output/coordination/2026-12-12-tw1m/` ใน worktree
- ใบงานต้นทาง: `Output/Claudy/briefs/2026-12-12-avegee-tw1m-carry-side-12-sets-integrate-codex.md`
- **โค้ดที่เปลี่ยน:** `drawCarrySide()` และ `carrySideArt()` ใน `src/workers.js`
  - แถวข้างของท่าแบกของ worker ใช้ `img/workers/worker-<zone>-carry-side-v1.webp/.json`
  - เลือกเฟรมตามระยะเดินด้วย `thaiSideWalkFrame`
  - ขึ้น/ลงยังใช้ชีต carry เดิม
  - ถ้า atlas ยังไม่พร้อม ใช้ชีตเดิม

## ขั้นตอน
1. **รีวิว diff `d10cfe1e..4fe88181`:**
   - แตะเฉพาะ atlas ใหม่ 4 โซน, `src/workers.js` ทาง carry ของ worker, เทสต์ใหม่, `img/preload-catalog.json` (+4), `.gitignore`, และ `docs/art-reviews/2026-12-12-tw1m/`
   - ไม่มี `output/` ติดมา
   - ไม่แตะ Dam, cook, ท่าเดินมือเปล่า และชีต carry เดิม
   - **จุดที่ควรดู:**
     - เงาวงรีที่ `drawCarrySide` วาดเอง ซ้อนหรือต่างจากเงาของ `drawStrip`/ท่าเดินมือเปล่าไหม
     - ขนาดตัวตอนเปลี่ยนจากเดินข้าง (atlas ใหม่) ไปขึ้น/ลง (ชีตเดิม) กระโดดไหม
     - th ถาดใช้สเกล 1.041 ถูกไหม
2. **merge** แบบ `--no-ff` เข้า main ชื่อ commit ขึ้นต้นด้วย `TW1m:`
3. **รันเทสต์เต็ม** `node --test --test-concurrency=6 tests/*.test.mjs` บน main ต้อง 0 fail
4. **ตรวจในเกม** ที่ `http://127.0.0.1:8942` (ห้าม kill เซิร์ฟเวอร์ ใช้ skill `avegee-preview` ถ้าเป็นงานเก่า)
   - ดูอสูรผู้ช่วยแบกของเดินด้านข้าง ซ้ายและขวา ใน 4 โซน ให้ได้มากชนิดที่สุด (ถาดอาหาร, มัดหนาม, ตะกร้าเศษ)
   - ภาพใหม่ต้องขึ้นจริง (เช็ก network ว่าโหลด `-carry-side-v1`)
   - ขาก้าวตามระยะเดิน เท้าไม่ไถล ไม่กระพริบ
   - หยุดเดินแล้วยืนนิ่ง
   - เปลี่ยนเดินข้าง ↔ ขึ้น/ลง ไม่กระโดดขนาดหรือตำแหน่งมากผิดปกติ
   - ท่าเดินมือเปล่า ท่าทำงาน Dam และคนทำอาหารยังเหมือนเดิม
   - ไม่มี 404 หรือ error ใน console
   - เก็บภาพไว้ที่ `Output/Dale/evidence-tw1m/`
5. **push main** แล้วตาม deploy Pages จนผ่าน และ `version.json` บนเว็บเป็น commit ใหม่
   - deploy ล้มเพราะขนาด Pages ไม่ถือว่างานตก ให้รายงาน
6. **เก็บกวาด worktree ชุด TW1** (หลัง push สำเร็จเท่านั้น):
   - ลบ worktree และ branch local ของ: TW1c `cae8dafe`, TW1d `9b57339e`, TW1e `6b533401`, TW1f `b494148e`, TW1g `79647a0a`, TW1h (run ที่หยุดไว้ หาใน `git worktree list`), TW1i `56a43715`, TW1j `4ba64c72`, TW1k `c962309e`, TW1l `d28ebf1f`, TW1m `2ffcf629`
   - worktree ซ้อนกัน ให้ลบจากชั้นในสุดออกมา
   - **เก็บ branch บน remote ไว้** (ไม่ลบ remote) ยกเว้น TW1m ที่ merge แล้วลบได้
   - ห้ามใช้ `--force` กับ worktree ที่มีไฟล์ tracked ค้างแก้ ให้รายงานแทน (ไฟล์ใน `output/` ที่ ignore ไว้ลบได้)
   - **ห้ามแตะ** `037dee5b`, `85e928d4`, `5604ca1f` และ run TW3d รอบแรก: แค่รายงานสถานะ (branch, commit ล่าสุด, มีของค้างไหม)
7. **เขียน build note** ไว้ที่ `Output/Dale/2026-12-12-avegee-merge-tw1m.md`

## ข้อห้าม
- ไม่เขียนประวัติใหม่ ไม่ force push
- ถ้าเจอปัญหาในเกม **ห้าม push** ให้ส่ง FIX LIST แทน
- ข้อเล็ก (เช่น เงาซ้อน) แก้เองได้บน main เป็น commit แยกขึ้นต้นด้วย `TW1m-fix:` พร้อมเทสต์

## เกณฑ์รับงาน
ตอบ **PASS** หรือ **FIX LIST** เรียงเลขตามขั้นตอน 1–7
