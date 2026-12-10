# ใบงาน Dale — รีวิว + merge SL3 กระทะทองแดงโซน 1

- branch `codex/20261210T064135Z-450a534d` (`2288729c`) · worktree `/Users/agapae/agapae-work/.codex-worktrees/20261210T064135Z-450a534d` · รายงาน `Output/Codex/runs/20261210T064135Z-450a534d/report.md` · ใบงาน `Output/Claudy/briefs/2026-12-10-avegee-sl3-krata-walk-codex.md`
- ภาพคุณเป้ `Output/Claudy/2026-12-10-krata-walk/input/` : `krata-walk.jpg` (สว่าง = เดินได้) · `krata-layer.jpg` (แดง = ชั้นหน้าเสมอ) · `krata-obstacle.jpg` (แดง = สิ่งกีดขวางเรียงชั้น)
- base `972cc2cd` = main ปัจจุบัน (ถ้า main ขยับ → รวม ?v ให้แท็ก ui.js ตรง import map)
- Codex ตรวจด้วย canvas harness ไม่ใช่เบราว์เซอร์จริง → **Dale ต้องดูในเกมจริง**

## ตรวจในเกมจริง (localhost:8942 หลังรวม · ห้าม pkill chromium/เบราว์เซอร์ของคุณเป้)
1. พื้นเดินตรง `krata-walk.jpg`: ลานหิน + ทางพรมออก · เดินออกนอกลาน/ตกหน้าผาไม่ได้
2. ชั้นหน้า (`krata-layer.jpg`): ราวหน้า นาค 2 ตัว เสาตะเกียง ต้นไม้แดงซ้ายล่าง หน้าผาหน้า → ทับยามาเสมอ
3. สิ่งกีดขวาง (`krata-obstacle.jpg`): กลุ่มไหซ้าย · เตาหลอม/เครื่องสูบลม/โรงเล็ก/ตะกร้าถ่าน/ไหขวา → เดินทะลุไม่ได้ · อยู่หน้า = ยามาทับ · อยู่หลัง = ถูกบัง · ไม่มีจุดที่ยามาติดค้าง
4. กิจกรรมเดิมถึงได้ครบ: ฝึกคุมไฟ · จุดเร่งไฟ · แท่น 3 แท่น · ทางออก · มินิเกมกระทะยังเล่นได้
5. เงาเมฆ: บนอาคาร/ลาน/สะพาน ไม่ขึ้นฟ้า/ภูเขา ไม่มีขอบเหลี่ยม
6. FPS ห้องไม่ตกจาก main (DPR 1 และ 2)

## ทั่วไป
merge `--no-ff` "SL3:" · เทสต์เต็ม fail 0 · push · Pages SHA · ลบ worktree+branch · หลักฐานไม่เข้า main (ภาพให้คุณเป้ดูที่ `Output/Review/2026-12-10-sl3/` — ภาพเทียบ 3 ใบ + ยามาหน้า/หลังสิ่งกีดขวาง + กิจกรรม) · build note `Output/Dale/2026-12-10-avegee-merge-sl3.md` · git status สะอาด · ตอบ PASS/FIX LIST (ข้อเล็กแก้เองได้)
