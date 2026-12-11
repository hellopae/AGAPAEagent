# ใบงาน Dale — รีวิว + merge TJ2 ศาลโทรจัน-9 แบบ cutscene

- branch `codex/20261211T124158Z-ab67e5f4` (`7f107737`) · worktree `/Users/agapae/agapae-work/.codex-worktrees/20261211T124158Z-ab67e5f4`
- รายงาน `Output/Codex/runs/20261211T124158Z-ab67e5f4/report.md` · ใบงาน `Output/Claudy/briefs/2026-12-11-avegee-tj2-trojan9-court-cutscene-codex.md` · บท `Output/Rae/2026-12-11-avegee-trojan9-court.md`
- base `b7b4d654` (TW1) · main ตอนนี้ `456297ba` (TW2) → ชนที่ `index.html` / แท็ก `ui.js` / `src/preload.js` / `img/preload-catalog.json` / `.gitignore` — รวมให้ครบ (แท็กต้องมี tw1 + tw2 + tj2)
- Codex เทสต์ 2,933/2,933 · เส้นทาง capture → dais → trial → aftermath → released ไม่มี escort/return · ภาพหลักฐานเรนเดอร์จากเทมเพลต (ไม่ได้เปิดเกมจริง)
- Claudy ดู 3 ภาพแล้ว: ตรงบท ม้าน้ำตาล ไม่มีเขา ตาอำพัน มีทานกลิ้งหิน
- **คุณเป้อนุมัติแล้ว: ทัณฑ์ = ลานตรากตรำ (`lan`) ความแรง 2**

## รีวิวโค้ด
1. `boss-justice.js`: `ARENA_STORIES.cyberhell` · `arenaDocket` รวม cyberhell · trial = `CYBER_TRIAL` · ล็อก lan/2 · ศาลโซน 1–3 เหมือนเดิม
2. เซฟเก่า: คดีโทรจัน-9 แบบไม่มี `arena` เดินจบได้ · คดีที่ปิดแล้วไม่เปิดซ้ำ
3. N10-1 (ศาลาบันทึก) เปิดได้หลัง released (`game.js` ~3476–3480) · บอสโซน 4 retire ตามเดิม
4. `tests/t8b-order.test.mjs` ที่ถูกแก้ (9 บรรทัด) — แก้เพราะลำดับใหม่จริง ไม่ได้ลดความเข้มของเทสต์
5. บทในโค้ดตรงไฟล์ของ Rae (ไทย/อังกฤษ) ไม่มีการแต่งเพิ่ม

## ตรวจในเกมจริง
- **ถ้าเปิดเซิร์ฟเวอร์ในเครื่องไม่ได้ (ระบบสิทธิ์ปฏิเสธ) ห้ามหาทางอ้อม** — ข้ามข้อนี้ เขียนในรายงานว่ายังไม่ได้ตรวจ แล้ว merge ตามเกณฑ์เทสต์ได้ (เหมือน TW2)
- ถ้าเปิดได้: ชนะโทรจัน-9 → หน้าศาลขึ้นบท CYBER_TRIAL → 3 cutscene ตามลำดับ ไม่มีม้าเลื่อนบนแผนที่ → N10-1 ขึ้นได้

## ทั่วไป
merge `--no-ff` "TJ2:" · เทสต์เต็ม fail 0 · push ตาม `docs/git-push-protocol.md` · Pages SHA · ลบ worktree+branch (local + remote) · build note `Output/Dale/2026-12-11-avegee-merge-tj2.md` · git status สะอาด · ตอบ PASS/FIX LIST (ข้อเล็กแก้เองได้)
