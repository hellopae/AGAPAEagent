# Toby — GIF/ภาพรวมตัวละครที่วาดใหม่ตั้งแต่ 1 ธ.ค. 2569

ใบงาน: `Output/Claudy/briefs/2026-12-11-avegee-all-new-char-anim-preview-toby.md`

## สิ่งที่ build
- ไฟล์ภาพ 475 ไฟล์ที่เปลี่ยนใน `img/` ตั้งแต่ 1 ธ.ค. → คัดเหลือตัวละครที่โค้ดโหลดจริง → **149 GIF รายท่า + 22 GIF ภาพรวมตระกูลท่า + 4 PNG ภาพรวมภาพนิ่ง + report.md** ที่ `Output/Review/2026-12-11-new-chars/` แยกโฟลเดอร์:
  - `01-yama-rig` (book walk/idle 4 ทิศ, combat idle/hurt, tea sit/sleep/hop/wake, sword slash ×2 อาวุธ × 4 โซน)
  - `02-nira-rig` (idle ของ hybrid — ข้อมูลเสริม เกมไม่ได้โหลดท่านี้)
  - `03-worker-rig` (ท่าเดินข้าง, กินข้าว, แถว rig down/up/build/escort/chop/collect/repair/supervise × 4 โซน)
  - `04-combat-atlas` (plerng-idle, zone-boss-v2, boss-tester-v2, guard asia idle/thrust, guard cyberhell attack)
  - `05-story-walk` (zone-boss ×4, char-musashi-asia, char-home67: ท่าข้าง + ลง + ขึ้น)
  - `06-minigames` (lan carry/lift, lokan jump/rope, mirror reach, meditate)
  - `07-ko-foes-stills`, `08-souls-stills` (ภาพนิ่งตาราง PNG + ค่าหมอกต่อภาพ)
- report.md: รายการไฟล์ที่ตรวจ + โค้ดที่โหลด, ตารางข้าม (พร้อมเหตุผล), ตาราง IoU (ท่าวนซ้ำทั้งหมด), ค่าหมอก far/edge (เทียบโครงกระดูก far 0.0825), รายชื่อ "น่าสงสัย"
- เปิดดูภาพรวมด้วยตาแล้ว: combat, worker-side-walk, yama-sword, yama-book-walk, story-vertical, minigame, ko-foes, souls Z3/Z4 + GIF รายตัวตัวอย่าง (worker-side-walk-west, yama-tea-hop-th)

## ไฟล์ที่แตะ
- สร้างใหม่: `Output/Review/2026-12-11-new-chars/*`
- สคริปต์: `Output/Toby/2026-12-11-crew-anim-scripts/nc/` (`run.py` GIF+metrics, `stills.py`, `report2.py`)
- เพิ่มหมายเหตุท้าย `Output/Review/2026-12-11-crew-anim/report.md` (ท่าเดิน Yama ที่เกมใช้จริงตอนนี้คือ rig 8 เฟรม)
- **AVEGEE: ไม่ได้แก้/commit** · เซิร์ฟเวอร์ 8942 ยังทำงานอยู่

## วิธีรัน/ทดสอบเอง
เปิดโฟลเดอร์ `2026-12-11-new-chars/` — ไล่ดูไฟล์ `_overview-*.gif` ในแต่ละโฟลเดอร์ก่อน แล้วอ่าน `report.md` ส่วน "สรุปผล / น่าสงสัย" · ตัวที่ควรดู: `03-worker-rig/worker-side-walk-west.gif`, `01-yama-rig/_overview-yama-sword.gif` (รัศมีรอบดาบ), `07-ko-foes-stills/_overview-ko-foes.png` (เงาพื้นติดภาพ)

## สเปกอาร์ตที่ต้องการเพิ่ม
- ยังไม่ขอ · ถ้าคุณเป้ไม่ต้องการ (1) รัศมี/ประกายรอบดาบของ Yama หรือ (2) เงาพื้นอ่อนที่วาดติดมากับท่าล้มของ pop/pret/tanee ต้องให้ Mind/Kittanate ตัดสินก่อนค่อยออกสเปกภาพใหม่

## สิ่งที่ยังไม่ทำ
- ท่า minigame เลือกเฟรมตามสถานะเกม ไม่ใช่ลูปเวลา → ความเร็ว GIF เป็นค่าสมมติ (ระบุในรายงาน)
- ไม่ได้ทำ GIF ของ: `worker-*-carry*` (Codex กำลังวาด), `enemy-walk-vertical` (ทำแล้ว), crew vertical 7 ตัว (อยู่ใน crew-anim), `crew-nira-*-walk-v3` กับ `nira-th-poses/wake-frames/nira-th.*` (โค้ดไม่โหลด), `hero-yama-fire-cast` (RGB ภาพ portrait) · รายละเอียดเหตุผลในตาราง "ไฟล์ที่ข้าม" ของรายงาน
- ไม่ได้เปิดเกมจริงเทียบกับ GIF
