# Toby TK1 — กล่องคุยแบบรูปตัวละครครึ่งตัว · 19 ธ.ค. 2569

repo `/Users/agapae/agapae-work/AVEGEE` · worktree `/Users/agapae/agapae-work/.toby-worktrees/tk1` · branch `toby/tk1-talk-portrait` (จาก main `b309652c`) · ยังไม่ merge / ไม่ deploy
README ละเอียด (รายการจุดคุยที่สำรวจ + วิธีเพิ่มรูป): `docs/tk1-talk-portrait/README.md` ใน branch

## สิ่งที่ build
- ตอนคุยกับตัวละครบนแผนที่ (คลิก / 💬 / E) ขึ้นกล่องใหม่แทนบับเบิล: ยามาซ้าย (หรี่เมื่อคนอื่นพูด) · คู่สนทนาขวา · รูปสูง 50% จอ ฐานชิดล่าง · กล่องล่างกลาง ~22% ขอบทอง ป้ายชื่อ ลูกศรถัดไป
- พิมพ์ทีละตัว · แตะ/E/Enter/Space = แสดงครบ → แตะอีกที = บทถัดไป · 3 บทแล้วปิด · Esc ปิด · เดินห่างเกิน 140 / เปิด dialog / เข้าศึก / จบเกม = ปิด · ไม่หยุดเกม · timeout 30 วิ (แทน 6 วิ) · ปุ่มเควสต์ยังอยู่และกดได้ · guard ไซเบอร์ (Watson scan) คงเดิม
- ทะเบียนรูป `talkPortrait(key, zone, mood)` สำรองครบ: mood → normal → th → โปรไฟล์เดิมในกรอบทองเล็ก → ไม่แสดงรูป (คนงาน/วิญญาณ)
- รูปทดสอบ 4 ไฟล์ (ยามา normal/surprised, นิรา normal/worried) แปลง 640×960 RGBA webp q85 ใน `img/talk/`
- แถม: ชื่อยักษ์ทวารบาลเดิมว่าง (`g.guard.name` ไม่มีค่า) ป้ายชื่อเลยว่างทั้งบับเบิลเดิม — เติมจาก `guardName(zone)` ใน ui.js
- ผลทดสอบ: ดูรายงานหลัก (ชุดเทสต์ทั้งหมด + `scripts/tk1-evidence.py` 34 ข้อผ่านหมด)

## ไฟล์ที่แตะ
ใหม่: `src/talk-portraits.js` · `src/talk-box.js` · `src/talk-box.css` · `img/talk/{yama-th-normal,yama-th-surprised,nira-th-normal,nira-th-worried}.webp` · `tests/tk1-talk.test.mjs` · `scripts/tk1-evidence.py` · `docs/tk1-talk-portrait/README.md`
แก้: `src/ui.js` (บล็อกคุย) · `src/crew-power.css` (ลบกฎบับเบิลเดิม) · `src/asset-preload.js` (รหัสแคช `img/talk/` = tk1) · `scripts/make-preload-catalog.mjs` (ข้าม `img/talk/`) · `index.html` (importmap 2 ตัว + ลิงก์ CSS + รุ่นของ crew-power.css)

## วิธีรัน/ทดสอบเอง
```
cd /Users/agapae/agapae-work/.toby-worktrees/tk1
python3 scripts/serve-nocache.py 8942 &        # แล้วเปิด http://127.0.0.1:8942/index.html
node --test tests/*.test.mjs                    # ทั้งชุด (~6 นาที)
python3 scripts/tk1-evidence.py <โฟลเดอร์ภาพ>   # เปิดเกมจริงใน Chromium ตรวจ + จับภาพ
```
Kittanate ลองในเกม: เริ่มเกมใหม่ → เดินไปหาทัณฑ์ (หรือคลิกที่ตัวทัณฑ์) → ดูกล่องคุย (ทัณฑ์ใช้รูปโปรไฟล์ในกรอบเพราะยังไม่มีรูปครึ่งตัว) · แตะกล่องตอนกำลังพิมพ์ → ขึ้นครบ · แตะอีกที → บทต่อไป · ลองเดินหนี · ลองกด Esc
ภาพหลักฐาน: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/talk-portrait/tk1/` (10 ภาพ)

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มีสเปกใหม่ — ตามสเปก PT2 เดิม: `img/talk/<key>-<zone>-<mood>.webp` 640×960 RGBA ฐานตัวชิดล่าง · key `yama nira taan boon plerng kan dam guard` · zone `th asia west cyberhell` · normal ทุกตัว (+ surprised ยามา · worried นิรา) · ตอนนี้มีเฉพาะ 4 ไฟล์ th ชั่วคราว
ทับไฟล์เดิม = เปลี่ยนรหัส `'tk1'` ใน `IMAGE_REVISIONS` (ดู README)

## สิ่งที่ยังไม่ทำ
- นิราไม่ใช่เป้าคุยบนแผนที่ (เทสต์ p4-talk ล็อก: นิราเปิดโต๊ะทีม) → รูปนิราครึ่งตัวยังไม่ขึ้นจากการคุยจริง รอ Claudy/Vera ตัดสิน (ภาพ 06/07 สร้างกล่องตรง ๆ เพื่อโชว์)
- ในอาคาร/ห้องสถานีไม่มีจุดที่เรียก openTalk — ไม่แก้ (รายการใน README)
- mood อื่น ๆ ยังไม่มีบทไหนส่งมา (ใช้ normal ทั้งหมด) · ไอคอนหมุด "บทแรก/มีต่อ" ของบับเบิลเดิมไม่มีในกล่องใหม่
- ไม่บัมพ์รหัสแคช `ui.js` (-cb1) / `asset-preload.js` (-sd7) เพิ่ม (ตามแนว CB1: ยังไม่ deploy) — Dale ตัดสินตอน deploy
