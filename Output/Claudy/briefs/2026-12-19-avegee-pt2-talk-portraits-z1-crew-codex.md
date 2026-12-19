# ใบงานวาด Codex PT2 — รูปตอนคุย (ครึ่งตัว) ทีมโซน 1 · 19 ธ.ค. 2569

## ที่มา
คุณเป้ OK รูปตอนคุยแบบ PT1b (ยามา + นิรา สูงครึ่งจอ) "ทำต่อได้เลย" → วาดทีมโซน 1 ที่เหลือให้ระบบคุยใหม่ (Toby ทำโค้ดคู่ขนาน)
ตัวอย่างสไตล์/ขนาดที่ผ่านแล้ว: `/Users/agapae/agapae-work/.codex-worktrees/20261219T093031Z-661cdea8/docs/art-reviews/2026-12-19-pt1b/` (yama-th-normal-v2.png) และนิรา `/Users/agapae/agapae-work/.codex-worktrees/20261219T073424Z-aaeae699/docs/art-reviews/2026-12-19-pt1/nira-th-normal.png`

## กติกาสำคัญ: on-model
หน้าตา ชุด สีผิว สัดส่วน ต้อง **ตรงตัวที่เดินในเกม** (คุณเป้ไม่อยากให้ตัววาดใหม่ดูเป็นคนละตัว) — ใช้ลายเส้น SD cel-shade คมสะอาดแบบ PT1b แต่ตั้งรูปร่างตามชีตในเกม

## ตัวละคร (repo `/Users/agapae/agapae-work/AVEGEE/` main) — วาดสีหน้าปกติ 1 ภาพ/ตัว
| key | ชื่อ | บุคลิก (จาก data.js) | ต้นแบบ |
|---|---|---|---|
| taan | ทัณฑ์ | คุมทัณฑ์หนัก สร้าง/ซ่อมอาคาร ผู้มากประสบการณ์ | `img/crew-taan-walk-v2.webp` `img/crew-taan-cutscene.webp` `img/crew-taan-profile.webp` |
| plerng | เพลิง | ใจร้อน เร่งไฟ อยากได้คดีมันๆ | `img/crew-plerng-walk-v2.webp` `img/crew-plerng-cutscene.webp` `img/crew-plerng-profile.webp` |
| kan | กานต์ | ช่างสังเกต อ่านสำนวนหาช่องโหว่ | `img/crew-kan-walk-v2.webp` `img/crew-kan-cutscene.webp` `img/crew-kan-profile.webp` |
| boon | บุญ | อ่อนโยน ดูแลกำลังใจ | `img/crew-boon-walk-v2.webp` `img/crew-boon-cutscene.webp` `img/crew-boon-profile.webp` |
| dam | ดำ | ขนเสบียง เหนื่อย ง่วง แต่ทำได้ทุกอย่าง | `img/crew-dam-walk-v2.webp` `img/crew-dam-cutscene.webp` `img/crew-dam-profile.webp` |
| guard | ยักษ์ทวารบาล | ยักษ์เฝ้าประตู ตัวใหญ่ | `img/crew-guard-v2.webp` `img/crew-guard-walk-v2.webp` `img/crew-guard-profile.webp` |
(ถ้าไฟล์ walk-v2 ของตัวไหนไม่มี ให้ใช้ไฟล์ crew-<key>*.webp ที่ใหม่ที่สุดแทน และบอกใน README)

## สเปก
- ครึ่งตัว (หัวถึงเอว/สะโพก) พื้นโปร่ง RGBA ขอบสะอาด · หันหน้า 3/4 **ไปทางซ้าย** (คนพูดยืนฝั่งขวาของจอ หันหาเพื่อนที่อยู่ซ้าย) · สีหน้าปกติตามบุคลิก (ไม่บึ้งโกรธ)
- ต้นฉบับ 1024×1536 PNG เก็บ `art-src/talk-portraits/<key>-th-normal.png`
- ไฟล์เกม: `img/talk/<key>-th-normal.webp` **640×960** RGBA WebP q≈85 (ย่อจากต้นฉบับ) · ขนาดหัวใกล้เคียงยามา/นิรา PT1b (ยักษ์ใหญ่กว่าได้ ล้นขอบบนได้นิดหน่อยแต่หน้าต้องอยู่ในภาพ)
- ทำ webp ให้ยามา/นิราด้วย (ย่อจากภาพ PT1b/PT1 ข้างบน): `img/talk/yama-th-normal.webp` `img/talk/yama-th-surprised.webp` (จาก v2) · `img/talk/nira-th-normal.webp` `img/talk/nira-th-worried.webp`
- review: `docs/art-reviews/2026-12-19-pt2/sheet.jpg` (ทุกตัวบนตาราง ติดป้าย) · `compare.jpg` (แต่ละตัว: ชีตเดินในเกมขยาย | รูปตอนคุย) · README
- พยายามคัดลอก sheet/compare ไป `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/talk-portrait/pt2/`

## ข้อห้าม
- ห้ามแก้ `src/` `tests/` `index.html` · ใน `img/` เพิ่มไฟล์ใหม่ได้แค่ใน `img/talk/` ห้ามทับไฟล์เดิม · ห้าม deploy · ห้าม commit/push/merge เอง
- ห้าม ImageGen วาดตัวอักษร
- งบเวลา ≤ 30 นาที · ไม่ทันส่งเท่าที่เสร็จ (ลำดับ: webp ยามา/นิรา → taan → plerng → kan → boon → dam → guard) พร้อม README บอกตัวที่ค้าง

## เกณฑ์รับงาน
1. ไฟล์ `img/talk/*.webp` 640×960 RGBA ครบ (10 ไฟล์) ชื่อตามรูปแบบ
2. แต่ละตัววางคู่ชีตเดินแล้วเป็นตัวเดียวกัน · หันซ้าย · สไตล์เดียวกับยามา PT1b
3. มี sheet.jpg + compare.jpg + README
