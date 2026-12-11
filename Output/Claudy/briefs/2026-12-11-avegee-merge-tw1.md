# ใบงาน Dale — รีวิว + merge TW1 ท่าแบกของคนงาน 4 ทิศ

- branch `codex/20261211T114132Z-19ad99b4` (`559656d3`) · worktree `/Users/agapae/agapae-work/.codex-worktrees/20261211T114132Z-19ad99b4`
- รายงาน `Output/Codex/runs/20261211T114132Z-19ad99b4/report.md` · ใบงาน `Output/Claudy/briefs/2026-12-11-avegee-tw1-worker-carry-4dir-codex.md`
- base `185ecaf2` (= origin/main ตอนเริ่ม) · Codex เทสต์ผ่าน 2,928/2,928 · ตรวจด้วย software Canvas (Chromium headless ถูก sandbox ปฏิเสธ) → **ยังไม่มีใครดูในเกมจริง**
- Claudy ดูภาพแล้ว: 11 แผ่นครบ ตัวตรงโซน หน้า/หลังถูก แถว 0 หันขวา แถว 1 หันซ้าย ตรงต้นแบบ `worker-th-carry-v1`
- ⚠️ Codex TW2 (ปีศาจเดินหน้า/หลัง) กำลังรันบน base เดียวกัน → อาจชนที่ `index.html` / แท็ก `ui.js` / `preload-catalog.json` ตอน merge รอบหน้า ไม่ใช่ปัญหาของรอบนี้

## รีวิวโค้ด
1. `src/workers.js`: `workerCarryAssets` คืนไฟล์ข้าวทุกโซน · strip thorns/shards ใช้ `carryRow(w)` ตอนเดิน · ไม่มีไฟล์ → fallback แถว 10/11 เดิม · ยืนนิ่งพร้อมของ = เฟรมแรกของทิศ
2. `src/scene.js` (+14) แก้อะไร ต้องไม่กระทบการเดินของดำ/ลูกทีม/ไกด์
3. ไฟล์เดิมห้ามเปลี่ยน: `worker-<zone>-sheet-v2.webp`, ไฟล์ carry ของดำ, `worker-th-carry-v1.*`
4. `.gitignore` ที่ Codex เพิ่ม (โฟลเดอร์หลักฐาน TW1) ไม่ไปซ่อนไฟล์อื่น · เทสต์เดิมที่แก้ (`food-system`, `fn1-border`) แก้แค่ค่า cache/แท็ก ไม่ได้ลดความเข้มของเทสต์

## ตรวจในเกมจริง (localhost:8942 · ห้าม pkill เบราว์เซอร์ของคุณเป้)
1. ทั้ง 4 โซน: คนงานแบกกิ่งงิ้ว/เศษดาบ เดินขึ้นจอเห็นหลัง ลงจอเห็นหน้า เดินข้างเห็นท่าข้าง
2. โซน 2–4: คนงานถือข้าวเห็นภาพถือถาด ไม่มี 🍙 ลอย
3. เท้าไม่ลอย ตัวไม่โต/หดตอนเปลี่ยนทิศ (เทียบท่าเดินปกติ)

## ทั่วไป
merge `--no-ff` "TW1:" · เทสต์เต็ม fail 0 · push ตาม `docs/git-push-protocol.md` · Pages SHA · ลบ worktree+branch (local + remote `codex/20261211T114132Z-19ad99b4`) · ภาพหลักฐาน `Output/Review/2026-12-11-tw1/` · build note `Output/Dale/2026-12-11-avegee-merge-tw1.md` · git status สะอาด · ตอบ PASS/FIX LIST (ข้อเล็กแก้เองได้)
