# Toby — GIF ท่าเดินลูกทีมยมทูต + Guard ครบ 4 โซน (11 ธ.ค. 2569)

ใบงาน: `Output/Claudy/briefs/2026-12-11-avegee-crew-anim-preview-toby.md`

## สิ่งที่ build
- GIF รายตัว 28 ไฟล์ (`<zone>-<name>.gif` 7 ตัว × 4 โซน, 3 ท่าเรียงกัน: ข้าง / เดินลง (หน้า) / เดินขึ้น (หลัง), ป้ายชื่อในโซนใต้ภาพ), รวมรายโซน 4 ไฟล์ (`zone-<zone>-all.gif`), รวมทั้งหมด 1 ไฟล์ (`crew-guard-all.gif` 1.7 MB) + `report.md`
- ท่าข้างใช้ sheet/เฟรม/offset จริงจาก `src/crew-walk-assets.js` + `drawWalkFrame` · นิราท่าข้างใช้ rig 8 เฟรมที่เกมใช้จริง (`nira-rig-walk.js`) ไม่ใช่ sheet v2 · ท่าลง/ขึ้นใช้ `img/crew-walk-vertical/<zone>/<name>.webp` ตาม `drawVerticalWalkFrame`
- ความเร็ว 73.7 ms/เฟรม (14 หน่วย @190 u/s) · นิรา rig 36.8 ms/เฟรม · ขนาดตัวเท่าเกมบนแผนที่ (82 × characterScale) ×2 · พื้น #2a2a2e · เท้าอยู่เส้นเดียวกัน
- report.md: path ไฟล์ต่อตัว, fps, ตาราง IoU เฟรมติดกัน (ข้าง/ลง/ขึ้น + ส่วนขา) เทียบ Yama พร้อมเครื่องหมายตัวที่น่าสงสัย
- ผลตรวจ: ตัวที่ขยับน้อยผิดปกติ = **นิรา ท่าข้าง โซน 2 (asia)** IoU mean 0.926 / ขา 0.863 (Yama ข้าง ≤ 0.900 / ขา ≤ 0.809) และ **โซน 4 (cyberhell)** 0.914 · ก้ำกึ่ง: th:nira ลง, cyberhell:taan ลง, west:nira ลง, west:dam ขึ้น · ท่าข้างของ taan plerng dam kan boon guard ปกติ (ขยับเยอะกว่า Yama)

## ไฟล์ที่แตะ
- สร้างใหม่: `Output/Review/2026-12-11-crew-anim/*` (33 GIF + report.md)
- สคริปต์: `Output/Toby/2026-12-11-crew-anim-scripts/` (Python + Pillow/numpy/scipy · path ในสคริปต์ชี้ไป scratchpad ของ session นี้ ต้องแก้ถ้าจะรันซ้ำ)
- **AVEGEE: ไม่ได้แก้ ไม่ได้ commit** (`git status` สะอาดหลังจบงาน) · เซิร์ฟเวอร์ 8942 (PID 97260) ยังทำงานอยู่

## วิธีรัน/ทดสอบเอง
เปิดโฟลเดอร์ `Output/Review/2026-12-11-crew-anim/` ใน Finder/เบราว์เซอร์
1. `crew-guard-all.gif` ดูภาพรวม 4 โซน × 7 ตัว · ตัวที่ต้องดูเป็นพิเศษ: นิรา (คอลัมน์ขวาสุด) โซน 2 และ 4
2. `asia-nira.gif`, `cyberhell-nira.gif` ท่าข้าง — ขาขยับพอหรือยัง
3. `zone-<zone>-all.gif` ดูทีละโซน (ตัวละครเรียงลงมา 7 แถว)
4. อ่าน `report.md` หัวข้อ "ตัวที่น่าสงสัย"

## สเปกอาร์ตที่ต้องการเพิ่ม
- ยังไม่ขอ (เว้นแต่คุณเป้ตัดสินให้วาดท่าเดินข้างของนิรา rig โซน 2/4 ใหม่ ซึ่งต้องให้ Claudy/Vera ออกสเปก)

## สิ่งที่ยังไม่ทำ
- ไม่ได้วัดความเร็วเดินของลูกทีมแต่ละตัวในเกมจริง (ใช้ 190 หน่วย/วินาทีเท่ากันทุกตัวจาก `walk-motion.js`)
- ไม่ได้เปิดเกมจริงเทียบกับ GIF · ไม่ได้แก้ภาพหรือโค้ดใด ๆ
