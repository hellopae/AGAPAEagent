# ใบงาน Dale — รีวิว + merge SL1 ศาลาน้ำชาโซน 1

- branch `codex/20261210T033700Z-38e97080` (`895aee9a`) · รายงาน `Output/Codex/runs/20261210T033700Z-38e97080/report.md`
- ภาพคุณเป้: `Output/Claudy/2026-12-10-sala-walk/input/sala-walk.jpg` (สว่าง = เดินได้) · `sala-layer.jpg` (แดง = ชั้นบนยามา) · ใบงาน `Output/Claudy/briefs/2026-12-10-avegee-sala-th-walk-front-codex.md`
- ⚠️ ระหว่าง Codex SL1 รัน Dale เคย pkill chromium ของ Playwright → ตรวจว่าหลักฐาน/เทสต์ของ Codex ครบจริง (รันเทสต์ SL1 ซ้ำเอง)
- ⚠️ Codex PF3 รอบ 2 กำลังรัน (เครื่องอาจ load สูง)

## ตรวจ
1. ในเกมจริง (http://127.0.0.1:8942/ จาก clone หลังรวม): เข้าศาลาน้ำชาโซน 1 — เดินชนราวหน้า/เตียงไม่ทะลุ · หลังราว/หลังโต๊ะถูกบัง · หน้าโต๊ะไม่ถูกบัง · นั่งดื่มชา/นอนพัก/ออกทางบันไดได้ · เทียบ overlay กับภาพคุณเป้ 2 ใบ (ส่วนสว่าง/แดงตรงกัน)
2. สคริปต์ `scripts/room-markup-extract.py` + README ใช้ซ้ำกับอาคารอื่นได้
3. merge `--no-ff` "SL1:" · รวม ?v · หลักฐานภาพไม่เข้า main (ย้ายไป `Output/Review/2026-12-10-sl1/`) · เทสต์เต็ม fail 0 · push · Pages SHA · ลบ worktree+branch
4. build note `Output/Dale/2026-12-10-avegee-merge-sl1.md` · ภาพในเกม 3–4 ภาพให้คุณเป้ดูใน `Output/Review/2026-12-10-sl1/` · git status สะอาด · ตอบ PASS/FIX LIST
