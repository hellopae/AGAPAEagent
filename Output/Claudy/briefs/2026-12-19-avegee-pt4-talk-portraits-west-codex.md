# ใบงานวาด Codex PT4 — รูปตอนคุย (ครึ่งตัว) ทีมโซน ปัจฉิม (โซน 3) · 19 ธ.ค. 2569

## ที่มา
คุณเป้ 19 ธ.ค.: "เพิ่มงาน รูปครึ่งตัวของตัวละครต่างๆ เข้าไปในคิวได้ครับ" — ต่อจาก PT2 (โซน 1 ผ่านแล้ว) ทำชุดชุดแต่งกายโซน ปัจฉิม (โซน 3)
ตัวอย่างสไตล์/ขนาดที่ผ่านแล้ว (PT2): `/Users/agapae/agapae-work/.codex-worktrees/20261219T104335Z-3dfa83ee/img/talk/` และ `/Users/agapae/agapae-work/.codex-worktrees/20261219T104335Z-3dfa83ee/docs/art-reviews/2026-12-19-pt2/compare.jpg`

## กติกาสำคัญ: on-model
หน้าตา/สีผิว/สัดส่วน = ตัวเดียวกับรูปโซน 1 ใน PT2 · **ชุด หมวก อุปกรณ์ = ตามชีตเดินโซนนี้** · ลายเส้น SD cel-shade แบบ PT2 · ยามา = เด็กเรียบร้อย ผิวแดงเข้มอมน้ำตาล คิ้วตกอ่อน กอดหนังสือแนบอกแขนไขว้ (ดูโปรไฟล์ที่คุณเป้ OK แล้ว `img/West/hero-yama-west-profile.webp` บน main)

## ตัวละคร (repo `/Users/agapae/agapae-work/AVEGEE/` main) — ต้นแบบ `img/West/crew-<key>-west-walk-v2.webp` (+ `-profile.webp`, `-cutscene.webp`, `-v2.webp` ถ้ามี) · ชื่อโซนนี้ดู `names.west` ใน `src/data.js`
| ไฟล์ที่ต้องได้ (`img/talk/`) | หันหน้า | ต้นแบบหลัก |
|---|---|---|
| `yama-west-normal.webp` + `yama-west-surprised.webp` | 3/4 ไปทาง**ขวา** | `img/West/hero-yama-west-walk-4dir-v2.webp`, `img/West/hero-yama-west-profile.webp` |
| `nira-west-normal.webp` + `nira-west-worried.webp` | ซ้าย | `img/West/crew-nira-west-walk-v3.webp` |
| `taan-west-normal.webp` | ซ้าย | `img/West/crew-taan-west-walk-v2.webp` |
| `plerng-west-normal.webp` | ซ้าย | `img/West/crew-plerng-west-walk-v2.webp` |
| `kan-west-normal.webp` | ซ้าย | `img/West/crew-kan-west-walk-v2.webp` |
| `boon-west-normal.webp` | ซ้าย | `img/West/crew-boon-west-walk-v2.webp` |
| `dam-west-normal.webp` | ซ้าย | `img/West/crew-dam-west-walk-v2.webp` |
| `guard-west-normal.webp` | ซ้าย | `img/West/crew-guard-west-walk-v2.webp` (+ `-v2.webp`/`.webp`) — ถ้าโซนนี้ใช้ยามประจำโซนคนละตัว ให้ค้น `guardName`/`GUARD` ใน `src/` ว่าตัวไหน แล้ววาดตัวนั้น |
| `worker-west-normal.webp` | ซ้าย | `img/worker-rig-v1/west-walk.webp` + `img/workers/worker-west-sheet-v2.webp` (คนงานอสูรประจำโซน) |
(ไฟล์ไหนไม่มี ใช้ไฟล์ใหม่สุดของตัวนั้นในโซนนี้แทน และบอกใน README)

### หมายเหตุบุญโซนปัจฉิม
มีทั้ง `crew-boon-west-*.webp` และ `crew-boon-west-*-f.webp` (ฉบับหญิง) — ค้นใน `src/` ว่าเกมใช้ไฟล์ไหนจริง (grep `-f` / `boon` ใน data.js, ui.js, art helpers) แล้ววาดตามตัวที่เกมแสดงจริง บอกใน README

## สเปก (เหมือน PT2)
- ครึ่งตัว หัวถึงเอว/สะโพก พื้นโปร่ง RGBA ขอบสะอาด · สองสีหน้าของตัวเดียวกันซ้อนตรงกัน ต่างแค่หน้า
- ต้นฉบับ 1024×1536 PNG → `art-src/talk-portraits/<ชื่อ>.png` · ไฟล์เกม 640×960 RGBA WebP q≈85 → `img/talk/`
- review: `docs/art-reviews/2026-12-19-pt4/compare.jpg` (ชีตเดินโซนนี้ | รูปตอนคุย ทุกตัว) + `sheet.jpg` + README · พยายามคัดลอก compare/sheet ไป `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/talk-portrait/pt4/`

## ข้อห้าม
- ห้ามแก้ `src/` `tests/` `index.html` · ใน `img/` เพิ่มได้แค่ไฟล์ใหม่ใน `img/talk/` ห้ามทับไฟล์เดิม · ห้าม deploy · ห้าม commit/push/merge เอง · ห้าม ImageGen วาดตัวอักษร
- งบเวลา ≤ 35 นาที · ไม่ทันส่งเท่าที่เสร็จ (ลำดับ: ยามา → นิรา → taan → plerng → kan → boon → dam → guard → worker) พร้อม README บอกตัวที่ค้าง

## เกณฑ์รับงาน
1. ไฟล์ `img/talk/*-west-*.webp` 640×960 RGBA ครบตามตาราง
2. วางคู่ชีตเดินโซนนี้แล้วเป็นตัวเดียวกัน ชุดถูกโซน · ยามาหันขวา คนอื่นหันซ้าย · สไตล์เดียวกับ PT2
3. มี compare.jpg + sheet.jpg + README
