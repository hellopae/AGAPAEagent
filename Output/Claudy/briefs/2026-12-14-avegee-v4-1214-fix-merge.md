# ใบงาน Dale — แก้ FIX LIST + merge + push `codex/avegee-v4-1214`

วันที่: 14 ธ.ค. 2569 · เจ้าของงาน: Dale · ผู้สั่ง: Claudy
ผลรีวิวรอบแรก: `Output/Dale/2026-12-14-avegee-v4-1214-review.md` (FIX LIST: เทสต์ตกใหม่ 5 ข้อ, import map, 4a)

**คุณเป้อนุญาต 14 ธ.ค.: "ถ้าไม่ชนกัน ก็ push ได้เลย"** → ถ้าแก้แล้วเทสต์เต็มผ่าน merge + push main ได้เลย

## คำตัดสินของ Claudy (ไม่ต้องถามอีก)
- **4a ห้อง krata/lokan ที่มีวิญญาณ** → คืนป้าย "ระดับ · N วิ" + แถบความคืบหน้า + วงจุดฝึกหลบ ให้ผู้เล่นเห็นเหมือนเดิม
  (ส่วนที่ Codex เพิ่ม — ท่า hurt, ชื่อใต้ตัว, วางวิญญาณ — เก็บไว้) ตัด `return;` ก่อนกำหนด/เงื่อนไขซ่อนวงฝึกออก ให้ป้ายวาดทับหลังวิญญาณ
  ถ้าป้ายทับตัววิญญาณจนอ่านไม่ออก เลื่อนตำแหน่งป้ายได้ แต่ห้ามซ่อน
- **p6 แดงกะพริบใน pot-souls.js** → คืนแอมพลิจูด 0.58 ตามสเปกเจ้าของ P6 (ไม่แก้เกณฑ์เทสต์)
- **4b CHASE.speed** → ไม่แก้ (เส้นทาง legacy ไม่ถูกใช้) จดไว้ในบันทึกเท่านั้น

## ขั้นตอน
1. clone ของเรา `/Users/agapae/agapae-work/AVEGEE` (tree สะอาด) · ทำบน branch ใหม่ `dale/av4-fix` จาก `codex/avegee-v4-1214` ใน `git worktree` พาธไม่มีช่องว่าง (ห้าม checkout สลับใน clone หลัก)
2. แก้:
   - 2a เพิ่ม `summon-motion.js` ใน import map ของ index.html (cache id `-av4dec14` แบบเดียวกับไฟล์อื่นของ branch)
   - 2b คืน cache id `combat-sprites.js` เป็น `fc9956a95c` ทั้ง 2 จุดใน import map
   - 4a / p6 ตามคำตัดสินข้างบน (bump `?v=` ของไฟล์ที่แตะ ถ้า branch ใช้ `-av4dec14` อยู่แล้วให้คงไว้หรือ bump เป็น `-av4dec14b` ทั้ง import map และไฟล์ที่อ้าง ให้สอดคล้องกัน)
   - เทสต์ที่ regex เก่า: `n1-harbour-krajok`, `t1b-crowd`, `tw2-enemy-walk-vertical` → ปรับ regex ให้ตรวจพฤติกรรมเดิม (ห้ามลดเกณฑ์ ห้ามลบข้อ)
   - เพิ่มข้อเทสต์ใน `tests/av4-stage.test.mjs`: ห้อง krata/lokan ที่มีวิญญาณยังวาดป้ายเวลา/แถบ/วงฝึก
3. เทสต์เต็ม `node --test tests/*.test.mjs > log 2>&1` (ห้าม pipe tail) → ต้อง **fail 0** (เป้าราว 3019–3020 ข้อ)
4. ผ่าน → ใน clone หลัก: `git checkout main && git merge --no-ff dale/av4-fix -m "AV4: merge codex/avegee-v4-1214 + review fixes - Dale review PASS"` → `git push origin main`
   ไม่ผ่าน → หยุด ไม่ merge รายงานข้อที่ตก
5. ลบ worktree ตรวจ · เขียนบันทึกต่อท้าย `Output/Dale/2026-12-14-avegee-v4-1214-review.md` (commit hash, ตัวเลขเทสต์, push สำเร็จไหม)

## ข้อห้าม
- ห้ามแตะ clone ของ Codex `/Users/agapae/Documents/Work PAE/Claude/AVEGEE`
- ห้ามแก้นอกขอบเขตรายการข้างบน
- ไม่ต้อง deploy เพิ่มนอกจาก push main (Pages ล้มเพราะขนาด ไม่ถือว่างานตก — แจ้งในรายงานพอ)

## เกณฑ์รับงาน
1. เทสต์เต็ม fail 0 (ระบุตัวเลข)
2. import map มี summon-motion, combat-sprites กลับเป็น fc9956a95c, ?v= สอดคล้อง
3. 4a ป้ายเวลา/แถบ/วงฝึกกลับมา + มีเทสต์คุม · p6 = 0.58
4. merge + push main สำเร็จ (ระบุ hash)
