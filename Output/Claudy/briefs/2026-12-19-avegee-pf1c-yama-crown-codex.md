# ใบงานวาด Codex PF1c — แก้ชฎาโปรไฟล์ยามาโซน 1 ให้ยอดสูงแบบในเกม · 19 ธ.ค. 2569

## ที่มา (คุณเป้ 19 ธ.ค.)
> "ใน Banner ดูโอเคละ แต่ Profile หมวกยังไม่เหมือนนะครับ อันใหม่ดูหมวกสั้นๆ"
โปรไฟล์ PF1b โซน 1 ชฎายอดเตี้ย/สั้น — ตัวในเกม (`img/hero-yama.webp`, `img/hero-yama-walk-4dir-v2.webp`) ชฎามี **ยอดแหลมสูงชะลูด** (สูงราวเท่าความสูงหน้า) เหมือนยามาในแบนเนอร์ SB3 และรูปตอนคุย PT1b
**แก้เฉพาะชฎา** หน้า ท่า ชุด พื้นหลัง คงเดิม (คุณเป้ OK แล้ว)

## ต้นทาง
- PF1b: `/Users/agapae/agapae-work/.codex-worktrees/20261219T093748Z-cca660dc/art-src/yama-profile-pf1b/th-1024.png` และ `.../img/hero-yama-profile.webp`
- ชฎาที่ถูก (ดูทรง): `/Users/agapae/agapae-work/.codex-worktrees/20261219T093031Z-661cdea8/docs/art-reviews/2026-12-19-pt1b/yama-th-normal-v2.png` · ยามาในแบนเนอร์ `/Users/agapae/agapae-work/.codex-worktrees/20261219T094537Z-c458bf3d/art-src/promo/social/avegee-banner-master-A-3840x2160.png` (ขวากลาง) · `img/hero-yama.webp` ใน repo
- โซเชียล SB3: `/Users/agapae/agapae-work/.codex-worktrees/20261219T094537Z-c458bf3d/art-src/promo/social/` (build.py)

## งาน
1. inpaint ชฎาใน `th-1024.png` ให้ยอดแหลมสูงหลายชั้นแบบตัวในเกม (ฐานกลีบทอง + ยอดซ้อนชั้นเรียวขึ้น) · ยอดต้องไม่ชนขอบบนและรอดครอปวงกลม 80% กลางภาพ — ถ้าไม่พอ ย่อทั้งตัวลงเล็กน้อยแล้วเติมพื้นหลัง (ตำแหน่งตาเลื่อนได้ ≤ 5%)
2. บันทึก `art-src/yama-profile-pf1b/th-1024.png` (ฉบับแก้) + `img/hero-yama-profile.webp` 512×512 (ทับไฟล์ใน worktree นี้ — base เป็น main ที่ยังเป็น PF1 เดิม ไม่เป็นไร)
3. โซเชียล: คัดลอกโฟลเดอร์ SB3 ทั้งโฟลเดอร์มาที่ `art-src/promo/social/` ใน worktree นี้ · แทน `raw/profile-yama-ingame-2x.png` ด้วยฉบับแก้ · รัน build.py เฉพาะโปรไฟล์ (หรือทั้งหมดก็ได้ ถ้าแบนเนอร์ไม่เปลี่ยน) → `avegee-profile-yama-1024.png` `-400.png` `-400.jpg` `proof-circle-110.png`
4. `docs/art-reviews/2026-12-19-pf1c/compare.jpg`: [hero-yama ขยาย] | [PF1b เดิม] | [PF1c ใหม่] | [PF1c วงกลม 110 + 76 px] ติดป้าย + README
5. พยายามคัดลอก compare + ไฟล์โปรไฟล์โซเชียล 4 ไฟล์ ไป `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/social/` (เขียนไม่ได้ไม่เป็นไร)

## ข้อห้าม
- ห้ามแก้ `src/` `tests/` `index.html` · แก้ใน `img/` ได้แค่ `img/hero-yama-profile.webp` · ห้าม deploy · ห้าม commit/push/merge เอง
- ห้ามเปลี่ยนหน้า สีผิว ท่า ชุด · ห้ามตัวอักษร
- งบเวลา ≤ 15 นาที

## เกณฑ์รับงาน
1. ชฎายอดสูงชะลูดแบบตัวในเกม ส่วนอื่นเหมือน PF1b
2. วงกลม 76/110 px ยอดชฎาไม่ขาด หน้าชัด
3. มี compare.jpg + โปรไฟล์โซเชียลครบ 3 ไฟล์ + webp 512
