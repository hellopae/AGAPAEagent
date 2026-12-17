# ใบงาน Codex DM1: โครง Demo build ของ AVEGEE (route lock + Demo End + เซฟแยก)

คุณเป้อนุมัติ 17 ธ.ค.: ทำ demo "คัดฉาก" ตามที่ Astra เสนอ — แผนเต็ม (อ่านก่อนเริ่ม):
`/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-17-avegee-demo-hosting-astra-plan.md` หัวข้อ A3–A8

ชุดงาน demo: **DM1 โครง (ใบนี้)** → DM2 เส้นทางเล่น (คดีแรกที่คัด + ตัวอย่างศึกชายแดน 1 ระลอก + ทัณฑสูร + ท่าไม้ตายประสาน + กุมภัณฑ์ + Retry) → DM3 asset manifest + แพ็ก Windows demo → DM4 ภาษาอังกฤษเส้นทาง demo → DM5 ปุ่ม Wishlist ผ่าน Steam (หลังได้ AppID)
ชื่อเกมบน Steam = **AVEGEE** (คุณเป้ตัดสิน 17 ธ.ค.)

repo: `/Users/agapae/agapae-work/AVEGEE` (main `2c3876d0` หรือใหม่กว่า)

## ขอบเขต DM1
1. **ตัวเลือก build** `demo` / `full` ที่เดียว (เช่น `src/build-target.js`) อ่านได้ 2 ทาง: (ก) query `?demo=1` สำหรับตรวจที่ 8942 (ข) ค่าที่ตัวแพ็ก Electron ฝังตอน build (`BUILD_TARGET=demo`) — full เป็นค่าเริ่มต้น พฤติกรรม full ต้องไม่เปลี่ยนแม้แต่น้อย
2. **ล็อกเนื้อหานอก demo** เมื่อเป็น demo: เปลี่ยนโซน/เดินทางไปโซน 2–4 ไม่ได้ (UI + `src/zone-travel.js` + ตอนโหลดเซฟ) · ซ่อนปุ่มสร้าง/ใช้ ตะเกียง เรียกผู้ช่วย หอส่องกรรม โรงอาหาร ดงต้นงิ้ว ลานตรากตรำ โลกันตนรก ภารกิจรอง มินิเกม ระบบฝึกขั้นสูง ตามตาราง A4 · เปิดเฉพาะที่ A4 ระบุว่า "เปิด"
3. **เซฟแยก** namespace demo (`src/save-slots.js`) ไม่ปนกับเซฟเกมเต็มใน localStorage/โปรไฟล์ Electron เดียวกัน
4. **หน้า Demo End** (ยังไม่ต้องต่อเส้นทาง DM2): ฟังก์ชัน `showDemoEnd()` แสดงชื่อ AVEGEE + ข้อความ placeholder (TH/EN ผ่าน i18n) + ปุ่ม "เพิ่ม AVEGEE ใน Wishlist" (ตอนนี้ไม่ทำอะไร มี TODO DM5) · "เล่นเดโมอีกครั้ง" (ล้างเซฟ demo เริ่มใหม่) · "กลับหน้าหลัก" · และจุดเรียก: ใน demo หลังจบคิวเนื้อเรื่องของ `frontierBreach` ต้องไปหน้า Demo End แทนการกลับแผนที่ชายแดน (`src/ui.js:4422–4430`)
5. **ปิด debug** ใน demo: ไม่เปิด `window.G`/ฟังก์ชันทดสอบ (ดู `src/ui.js:9344–9352`) — แต่ harness ทดสอบต้องยังทำงานได้ใน full และในโหมดทดสอบ
6. ป้ายเล็กมุมจอ "DEMO" เมื่อเป็น demo
7. เทสต์ใหม่ครอบ: full ไม่เปลี่ยน · demo ล็อกโซน/ปุ่มครบ · เซฟแยก · Demo End เรียกแทนการกลับแผนที่ · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` ต้อง fail 0

## ข้อห้าม
- ห้ามลบไฟล์ JS ของโซน 2–4 (z1-events.js import อยู่) · ห้ามแตะภาพ · ห้ามแก้จำนวนคดีในเซฟจริงเพื่อข้ามเนื้อเรื่อง
- ห้ามเปลี่ยนพฤติกรรม full build · ห้ามแก้ `.github/workflows/`
- ห้าม commit `output/` `art-src/` `docs/` · ไม่ merge ไม่ push main

## หลักฐาน (เก็บที่ `output/coordination/2026-12-17-dm1/` ใน worktree และสำเนาที่ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Codex/evidence/dm1/`)
- ภาพจากเบราว์เซอร์จริง: `?demo=1` ป้าย DEMO · ปุ่มที่ซ่อน · พยายามไปโซน 2 แล้วถูกกัน · หน้า Demo End
- ภาพ full (ไม่มี `?demo=1`) ว่าเหมือนเดิม
- log เทสต์เต็ม

## เกณฑ์รับงาน
1. full build พฤติกรรมเดิม เทสต์เดิมผ่านทั้งหมด  2. `?demo=1` ล็อกโซน 2–4 และซ่อนระบบตาม A4  3. เซฟ demo แยก  4. Demo End แทนการกลับแผนที่หลัง frontierBreach ใน demo  5. debug ปิดใน demo  6. หลักฐานภาพครบ + เทสต์เต็ม fail 0
