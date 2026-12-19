# ใบงาน Dale — merge PF1c (ชฎาโปรไฟล์ยามาโซน 1) · 19 ธ.ค. 2569

## ที่มา
คุณเป้ 19 ธ.ค. ดู `Output/Review/pf1c/compare.jpg`: "ชฎาดูโอเคแล้วครับ"

## งาน
- repo `/Users/agapae/agapae-work/AVEGEE/` · branch `codex/20261219T103601Z-61c8ae2b` (commit 897d576b) worktree `/Users/agapae/agapae-work/.codex-worktrees/20261219T103601Z-61c8ae2b`
- branch นี้แตกจาก main **ก่อน** PF1b merge → ห้าม merge ทั้ง branch · **นำเข้าเฉพาะ 2 ไฟล์** (checkout ไฟล์จาก branch): `img/hero-yama-profile.webp` และ `art-src/yama-profile-pf1b/th-1024.png` (+ `docs/art-reviews/2026-12-19-pf1c/` ได้) · **ไม่เอา** `art-src/promo/social/` (~40 MB งานโปรโมท ไม่ใช่ของเกม)
- bump `CATALOG_VERSION` ใน `src/preload.js` ต่อท้าย `-pf1c` (แบบเดียวกับ `-pf1b`) ให้เบราว์เซอร์ล้างแคชรูปเก่า
- รันเทสต์ทั้งชุด · commit บน main · push · ไม่ deploy

## เกณฑ์รับงาน
1. `img/hero-yama-profile.webp` บน main = ฉบับ PF1c (ยอดชฎาสูง) 512×512
2. ไม่มี `art-src/promo/social/` เข้า main · เทสต์เขียว (จำนวน) · push แล้ว
