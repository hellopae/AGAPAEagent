# ใบงาน Dale — รีวิว + merge TW2 ปีศาจชายแดนเดินหน้า/หลัง

- branch `codex/20261211T121341Z-7094c44e` (`a14d73e5`) · worktree `/Users/agapae/agapae-work/.codex-worktrees/20261211T121341Z-7094c44e`
- รายงาน `Output/Codex/runs/20261211T121341Z-7094c44e/report.md` · ใบงาน `Output/Claudy/briefs/2026-12-11-avegee-tw2-enemy-walk-vertical-codex.md`
- base `185ecaf2` = **ก่อน TW1** → ชนแน่ที่ `index.html` (?v + แท็ก `ui.js` ต้องรวม `tw1` + `tw2`), `src/preload.js`, `img/preload-catalog.json`, `tests/fn1-border.test.mjs` — รวมให้ครบทั้งสองฝั่ง ห้ามทิ้งของ TW1
- Codex เทสต์ผ่าน ตรวจด้วย software Canvas (เบราว์เซอร์ headless ถูก sandbox ปฏิเสธ) → ยังไม่มีใครดูในเกมจริง
- Claudy ดูภาพแล้ว: 17 แผ่น 896×400 ครบ ตัวตรงภาพเดิม แถวบนหน้า แถวล่างหลังถูกทุกตัว
- ⚠️ Codex TJ2 (ศาลโทรจัน-9) อาจรันอยู่บน worktree ของตัวเอง — ห้ามแตะ

## รีวิวโค้ด
1. `src/dungeon-view.js`: เกณฑ์ทิศ |dy| > |dx|×1.2 · ขึ้น→แถวหลัง ลง→แถวหน้า · ข้าง/ไม่มีไฟล์ → `drawCrewWalk` เดิม · บอสไม่เดิน · reduced motion ไม่เดิน
2. `src/art.js` (+14): ต้องไม่เปลี่ยนพฤติกรรม `drawVerticalWalk` ของลูกทีม/ไกด์/คนงาน
3. ไฟล์ `img/<mob>.webp` / `img/<mob>-walk.webp` เดิมห้ามเปลี่ยน

## ตรวจในเกมจริง (localhost:8942 · ห้าม pkill เบราว์เซอร์ของคุณเป้)
1. เส้นชายแดน ไทย→เอเชีย, เอเชีย→ตะวันตก, ตะวันตก→CyberHell: ปีศาจเดินขึ้นจอเห็นหลัง ลงจอเห็นหน้า เดินข้างเห็นท่าข้าง
2. ไม่กระพริบ/ไม่หายตอนเปลี่ยนทิศ · ขนาดตัวไม่กระโดด
3. คนงาน (TW1) ยังเดินถูกหลัง merge

## ทั่วไป
merge `--no-ff` "TW2:" · เทสต์เต็ม fail 0 · push ตาม `docs/git-push-protocol.md` · Pages SHA · ลบ worktree+branch (local + remote) · ภาพหลักฐาน `Output/Review/2026-12-11-tw2/` · build note `Output/Dale/2026-12-11-avegee-merge-tw2.md` · git status สะอาด · ตอบ PASS/FIX LIST (ข้อเล็กแก้เองได้)
