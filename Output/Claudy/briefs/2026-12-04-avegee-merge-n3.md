# ใบงาน Dale: รีวิว + merge N3 เมืองโซน 2 (Toby) → push

**ผู้ทำ:** Dale · **วันที่:** 4 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` main = `8219dcf1`
branch `toby/n3` HEAD `8b00db19` (worktree `/Users/agapae/agapae-work/.toby-worktrees/n3-zone2`) · รายงาน `Output/Toby/2026-12-04-avegee-n3.md` · ใบงาน `Output/Claudy/briefs/2026-12-04-avegee-n3-zone2-town.md` · หลักฐาน `Output/Review/2026-12-04-n3/`
คุณเป้อนุญาตล้าง branch ที่ merge แล้ว · ห้ามแตะ clone ของ Codex app และ worktree ใน `.codex-worktrees/` · ห้ามแตะ worktree/branch อื่นของ Toby

## สรุปงานของ Toby
- Z2: อาคาร 9 หลัง + บ้านห้าเหลี่ยม 7 ช่องปรับขนาดตามกรอบคุณเป้ · ต้นไม้ 56 ต้นจากภาพต้นไม้เดิมโซน 2 (`src/town-asia-n3.js`)
- MP9a โรงอาหารลง 49 ใหญ่ 1.51× · MP8 ตัดสี่เหลี่ยมม่วง (ภาพสำรองแผงพ่อค้า) · MP11 เทวดา (2050,1100)→(2070,1060)
- MP6 ช่องอาคารที่ยังไม่สร้างเดินผ่านได้ทุกโซน สร้างแล้วปิดและดันตัวออก (`src/slot-open.js`)
- เทสต์เต็ม 2820/2806/14

## ขั้นตอน
1. รีวิว diff: `town-asia-n3.js` ถูกใช้เฉพาะโซน asia · `slot-open.js`: ช่องว่างเปิดเฉพาะอาคารที่ยังไม่สร้าง ทุกโซน, สร้างเสร็จปิด, ดันตัวละคร/ลูกทีมออกไปจุดเดินได้ใกล้สุด, โหลดเซฟเก่าที่สร้างแล้วต้องปิด · การตัดภาพสำรองแผงพ่อค้าไม่กระทบตอนพ่อค้ามาแล้ว · cache id ทั้งสองที่ใน importmap · ไม่มีโค้ดดีบัก · fps ไม่ตกจากต้นไม้ 56 ต้น (ดูว่าวาดเฉพาะในกล้อง/อบภาพไว้)
2. merge `--no-ff` · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` 1 รอบ · ข้อตก 14 ข้อต้องตรงรายชื่อ `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt`
3. เปิดเกม Chromium headless (1366): เมืองโซน 2 เซฟใหม่ เดินผ่านช่องอาคารว่าง 1 จุด · สร้างอาคาร 1 หลังแล้วชนปกติ · เข้าโรงอาหาร · คุยเทวดาทดสอบ · เมืองโซน 1 เดินผ่านช่องว่าง 1 จุด · console ไม่มี error/404 ใหม่
4. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่ (ถ้า Actions ล้ม `No artifacts named "github-pages"` ให้ `gh run rerun`)
5. ล้าง: `git worktree remove /Users/agapae/agapae-work/.toby-worktrees/n3-zone2` · `git branch -d toby/n3` · `git push origin --delete toby/n3`

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน · 2. เทสต์ไม่มีข้อตกใหม่ (tests/pass/fail จริง) · 3. ตรวจในเกมข้อ 3 · 4. push + Pages ตรง SHA · 5. ล้าง branch
บันทึกผล `Output/Dale/2026-12-04-avegee-merge-n3.md`
