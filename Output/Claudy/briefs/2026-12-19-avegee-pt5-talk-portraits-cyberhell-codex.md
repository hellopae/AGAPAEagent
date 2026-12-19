# ใบงานวาด Codex PT5 — รูปตอนคุย (ครึ่งตัว) ทีมโซน ไซเบอร์ (โซน 4) · 19 ธ.ค. 2569

## ที่มา
คุณเป้ 19 ธ.ค.: "เพิ่มงาน รูปครึ่งตัวของตัวละครต่างๆ เข้าไปในคิวได้ครับ" — ต่อจาก PT2 (โซน 1 ผ่านแล้ว) ทำชุดชุดแต่งกายโซน ไซเบอร์ (โซน 4)
ตัวอย่างสไตล์/ขนาดที่ผ่านแล้ว (PT2): `/Users/agapae/agapae-work/.codex-worktrees/20261219T104335Z-3dfa83ee/img/talk/` และ `/Users/agapae/agapae-work/.codex-worktrees/20261219T104335Z-3dfa83ee/docs/art-reviews/2026-12-19-pt2/compare.jpg`

## กติกาสำคัญ: on-model
หน้าตา/สีผิว/สัดส่วน = ตัวเดียวกับรูปโซน 1 ใน PT2 · **ชุด หมวก อุปกรณ์ = ตามชีตเดินโซนนี้** · ลายเส้น SD cel-shade แบบ PT2 · ยามา = เด็กเรียบร้อย ผิวแดงเข้มอมน้ำตาล คิ้วตกอ่อน กอดหนังสือแนบอกแขนไขว้ (ดูโปรไฟล์ที่คุณเป้ OK แล้ว `img/CyberHell/hero-yama-cyberhell-profile.webp` บน main)

## ตัวละคร (repo `/Users/agapae/agapae-work/AVEGEE/` main) — ต้นแบบ `img/CyberHell/crew-<key>-cyberhell-walk-v2.webp` (+ `-profile.webp`, `-cutscene.webp`, `-v2.webp` ถ้ามี) · ชื่อโซนนี้ดู `names.cyberhell` ใน `src/data.js`
| ไฟล์ที่ต้องได้ (`img/talk/`) | หันหน้า | ต้นแบบหลัก |
|---|---|---|
| `yama-cyberhell-normal.webp` + `yama-cyberhell-surprised.webp` | 3/4 ไปทาง**ขวา** | `img/CyberHell/hero-yama-cyberhell-walk-4dir-v2.webp`, `img/CyberHell/hero-yama-cyberhell-profile.webp` |
| `nira-cyberhell-normal.webp` + `nira-cyberhell-worried.webp` | ซ้าย | `img/CyberHell/crew-nira-cyberhell-walk-v3.webp` |
| `taan-cyberhell-normal.webp` | ซ้าย | `img/CyberHell/crew-taan-cyberhell-walk-v2.webp` |
| `plerng-cyberhell-normal.webp` | ซ้าย | `img/CyberHell/crew-plerng-cyberhell-walk-v2.webp` |
| `kan-cyberhell-normal.webp` | ซ้าย | `img/CyberHell/crew-kan-cyberhell-walk-v2.webp` |
| `boon-cyberhell-normal.webp` | ซ้าย | `img/CyberHell/crew-boon-cyberhell-walk-v2.webp` |
| `dam-cyberhell-normal.webp` | ซ้าย | `img/CyberHell/crew-dam-cyberhell-walk-v2.webp` |
| `guard-cyberhell-normal.webp` | ซ้าย | `img/CyberHell/crew-guard-cyberhell-walk-v2.webp` (+ `-v2.webp`/`.webp`) — ถ้าโซนนี้ใช้ยามประจำโซนคนละตัว ให้ค้น `guardName`/`GUARD` ใน `src/` ว่าตัวไหน แล้ววาดตัวนั้น |
| `worker-cyberhell-normal.webp` | ซ้าย | `img/worker-rig-v1/cyberhell-walk.webp` + `img/workers/worker-cyberhell-sheet-v2.webp` (คนงานอสูรประจำโซน) |
(ไฟล์ไหนไม่มี ใช้ไฟล์ใหม่สุดของตัวนั้นในโซนนี้แทน และบอกใน README)

## สเปก (เหมือน PT2)
- ครึ่งตัว หัวถึงเอว/สะโพก พื้นโปร่ง RGBA ขอบสะอาด · สองสีหน้าของตัวเดียวกันซ้อนตรงกัน ต่างแค่หน้า
- ต้นฉบับ 1024×1536 PNG → `art-src/talk-portraits/<ชื่อ>.png` · ไฟล์เกม 640×960 RGBA WebP q≈85 → `img/talk/`
- review: `docs/art-reviews/2026-12-19-pt5/compare.jpg` (ชีตเดินโซนนี้ | รูปตอนคุย ทุกตัว) + `sheet.jpg` + README · พยายามคัดลอก compare/sheet ไป `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/talk-portrait/pt5/`

## ข้อห้าม
- ห้ามแก้ `src/` `tests/` `index.html` · ใน `img/` เพิ่มได้แค่ไฟล์ใหม่ใน `img/talk/` ห้ามทับไฟล์เดิม · ห้าม deploy · ห้าม commit/push/merge เอง · ห้าม ImageGen วาดตัวอักษร
- งบเวลา ≤ 35 นาที · ไม่ทันส่งเท่าที่เสร็จ (ลำดับ: ยามา → นิรา → taan → plerng → kan → boon → dam → guard → worker) พร้อม README บอกตัวที่ค้าง

## เกณฑ์รับงาน
1. ไฟล์ `img/talk/*-cyberhell-*.webp` 640×960 RGBA ครบตามตาราง
2. วางคู่ชีตเดินโซนนี้แล้วเป็นตัวเดียวกัน ชุดถูกโซน · ยามาหันขวา คนอื่นหันซ้าย · สไตล์เดียวกับ PT2
3. มี compare.jpg + sheet.jpg + README
