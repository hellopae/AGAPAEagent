# ใบงาน Dale: รีวิว + merge ท่าเดินข้างมือเปล่าอสูรผู้ช่วย 4 โซน (TW3c + TW3d + TW3e)

## บริบท
- **repo ที่ใช้:** `/Users/agapae/agapae-work/AVEGEE` (main `ffae1b58`) **ห้ามใช้หรือ push จาก `Documents/.../AVEGEE`**
- **คุณเป้ผ่านท่าเดินทั้ง 4 โซนแล้ว (12 ธ.ค.)** และสั่งให้ทำต่อ
- **branch ที่จะ merge:** `codex/20261212T093107Z-6a320ee9` commit `dbb055f3` (ต่อสายจาก main ตรง ไม่ต้อง rebase)
  - **TW3c** `7acc46bc`: worktree `/Users/agapae/agapae-work/.codex-worktrees/20261212T055450Z-d89cd53a` (branch `codex/20261212T055450Z-d89cd53a`)
  - **TW3d** `bc76ef8a`: worktree `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261212T063738Z-4a5ab00b` (branch `codex/20261212T063738Z-4a5ab00b`)
  - **TW3e** `dbb055f3`: worktree `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/.codex-worktrees/20261212T093107Z-6a320ee9`
- **ใบงานต้นทาง:** `Output/Claudy/briefs/2026-12-12-avegee-tw3{c,d,e}-*.md`
- **หลักฐาน Codex (ไม่ commit):** อยู่ใน `output/coordination/2026-12-12-tw3{c,d,e}/` ของแต่ละ worktree
  - สคริปต์ `verify.py` ของ TW3e ใช้ตรวจว่าไฟล์ 3 ชุดตรงกันได้
- **ไฟล์ที่เกมใช้วาดท่าเดินข้าง:** `drawWorkerWalk()` ใน `src/worker-meal-rig.js`
  - atlas หลัก: `worker-th-side-walk-v3.webp` และ `worker-<asia|west|cyberhell>-walk-meal-v4.webp`
  - fallback: `worker-<zone>-sheet-v2.webp` แถว 1/12 และ `img/worker-rig-v1/<zone>-walk.webp`

## ขั้นตอน
1. **รีวิว diff `ffae1b58..dbb055f3`**
   - แตะเฉพาะภาพเดินข้างมือเปล่า 4 โซน (ไฟล์ 3 ชุดต่อโซน) แท็ก `?v=` ใน `index.html`/`src/asset-preload.js` เทสต์ที่ตรวจแท็ก และ `.gitignore`
   - ไม่มี `output/` ติดเข้ามา
   - ไม่แตะไฟล์ carry ท่าทำงาน แถวขึ้นลง หรือโค้ดเลือกเฟรม
2. **ลบเศษหมึก 4 จุด** ที่ Claudy เห็นตอนขยาย 2× เป็นขีดหรือจุดดำเล็กที่หลุดอยู่นอกตัวละคร ติดขอบสะโพก
   - **จุดที่เห็น:**
     - ไทย F2 ข้างสะโพกซ้าย
     - ไทย F4 ข้างขอบกางเกงซ้าย
     - ตะวันตก F3 ขีดสั้นขวาของสะโพก
     - ตะวันตก F7 ข้างสะโพกซ้ายและขวา
   - ภาพอ้างอิง: `Output/Review/2026-12-12-tw3e/claudy-6-frames-tw3d-vs-tw3e.jpg` และ `compare-2x/`
   - **วิธีลบ:** ใช้ Pillow ลบเฉพาะกลุ่มพิกเซลเล็กที่ไม่ต่อกับตัว (หรือติ่งบางไม่กี่ px) ให้โปร่งใส
   - **ไฟล์ที่ต้องแก้:** atlas, sheet-v2 และ rig-v1 ให้ตรงกัน
   - **ห้ามแตะ:** ตัวละคร เส้นขอบหลัก และเฟรมอื่น
   - เข้ารหัส lossless แบบเดิม แล้ว bump `?v=` ถ้าไฟล์เปลี่ยน
   - commit แยกบน main หลัง merge ชื่อขึ้นต้นด้วย `TW3e-fix:`
   - เก็บภาพขยายก่อน/หลังไว้ที่ `Output/Dale/evidence-tw3cde/`
3. **merge** แบบ `--no-ff` เข้า main ชื่อ commit ขึ้นต้นด้วย `TW3cde:` (ทำก่อนขั้น 2 เพื่อให้แก้บน main)
4. **รันเทสต์เต็ม** `node --test --test-concurrency=6 tests/*.test.mjs` บน main ต้อง 0 fail
5. **ตรวจในเกม** ที่ `http://127.0.0.1:8942` (ห้าม kill เซิร์ฟเวอร์ ใช้ skill `avegee-preview` ถ้าเป็นงานเก่า)
   - ดูอสูรผู้ช่วยเดินมือเปล่าด้านข้างทั้งซ้ายและขวา ใน 4 โซน
   - ภาพใหม่ต้องขึ้นจริง ไม่ใช่แคชเก่า
   - ขาก้าวสลับลื่น เท้าไม่ไถล ไม่กระพริบ
   - ท่าแบกของ ท่าเดินขึ้นลง และท่าทำงานยังเหมือนเดิม
   - ไม่มี 404
   - เก็บภาพไว้ที่ `Output/Dale/evidence-tw3cde/`
6. **push main** แล้วตาม deploy Pages จนผ่าน และ `version.json` บนเว็บเป็น commit ใหม่
7. **ลบ worktree และ branch** ของ TW3c, TW3d และ TW3e (local และ remote)
   - worktree ซ้อนกันอยู่ ให้ลบจากชั้นในสุดออกมา: TW3e → TW3d → TW3c
8. **เขียน build note** ไว้ที่ `Output/Dale/2026-12-12-avegee-merge-tw3cde.md`

## ข้อห้าม
- **ห้ามแตะ worktree อื่น:** TW1c `cae8dafe`, TW1d `9b57339e`, TW1e `6b533401`, TW1f `b494148e`, TW1g `79647a0a`, TW1i `56a43715`, `037dee5b` และ run TW1h/TW3d รอบแรกที่หยุดไว้
  - Claudy จะสั่งเก็บกวาดภายหลัง
- ไม่เขียนประวัติใหม่ ไม่ force push
- ถ้าเจอปัญหาในเกม **ห้าม push** ให้ส่ง FIX LIST แทน

## เกณฑ์รับงาน
ตอบ **PASS** หรือ **FIX LIST** เรียงเลขตามขั้นตอน 1–8
