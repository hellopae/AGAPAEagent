# ใบงาน Dale: รีวิว + merge แก้ท่าเดินข้างไทยแบกมัดหนาม (TW1n)

## บริบท
- **repo ที่ใช้:** `/Users/agapae/agapae-work/AVEGEE` (main `e66fadb1`) **ห้ามใช้หรือ push จาก `Documents/.../AVEGEE`**
- **คุณเป้ดูภาพแล้ว (13 ธ.ค.):** "โอเคแล้วครับ push ได้เลย"
- **branch:** `codex/20261212T160631Z-559d0e0c` commit `67728528` (ต่อจาก main ตรง)
  - worktree `/Users/agapae/agapae-work/.codex-worktrees/20261212T160631Z-559d0e0c`
  - รายงาน: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Codex/runs/20261212T160631Z-559d0e0c/report.md`
- **สิ่งที่เปลี่ยน:**
  - `worker-th-carry-side-v1` → `v2` (webp + json) โดยแก้เฉพาะ set `thorns` ส่วน carry และ shards ไม่เปลี่ยน
  - `workerCarryFiles()` ใน `src/workers.js` ให้ th side ใช้ v2
  - แท็ก `?v=` ของ workers.js ใน `index.html`
  - `img/preload-catalog.json`
  - เทสต์
  - `.gitignore`

## ขั้นตอน
1. **รีวิว diff `e66fadb1..67728528`:**
   - แตะเฉพาะไฟล์ตามรายการบน
   - ไม่มี `output/` ติดมา
   - ไม่มีที่ไหนยังอ้าง `worker-th-carry-side-v1` (ตรวจด้วย grep ทั้ง repo)
2. **merge** แบบ `--no-ff` ชื่อ commit ขึ้นต้นด้วย `TW1n:`
3. **รันเทสต์เต็ม** `node --test --test-concurrency=6 tests/*.test.mjs` ต้อง 0 fail
4. **ตรวจในเกม** ที่ `http://127.0.0.1:8942` (ห้าม kill เซิร์ฟเวอร์)
   - โซนไทย: ดูอสูรผู้ช่วยแบกมัดหนาม ถาดข้าว และตะกร้าเศษ เดินข้างซ้ายและขวา
   - ต้องโหลด `worker-th-carry-side-v2` จริง ไม่มี 404 หรือ error ใน console
   - ไม้ต่อเนื่องถึงมัดหนาม ลำตัวตรงขา
   - เก็บภาพไว้ที่ `Output/Dale/evidence-tw1n/`
5. **push main** แล้วตาม deploy Pages จนผ่าน และ `version.json` บนเว็บเป็น commit ใหม่
6. **ห้ามลบ worktree** TW1n และห้ามลบ branch (คุณเป้ยังไม่ได้ดูบนเว็บ)
7. **เขียน build note** ไว้ที่ `Output/Dale/2026-12-13-avegee-merge-tw1n.md`

## ข้อห้าม
- ไม่เขียนประวัติใหม่ ไม่ force push
- ถ้าเจอปัญหาในเกม **ห้าม push** ให้ส่ง FIX LIST แทน

## เกณฑ์รับงาน
ตอบ **PASS** หรือ **FIX LIST** เรียงเลขตามขั้น 1–7
