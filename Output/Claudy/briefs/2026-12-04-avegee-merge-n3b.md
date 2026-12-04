# ใบงาน Dale: รีวิว + merge N3b ต่อจาก N3 (Toby) → push

**ผู้ทำ:** Dale · **วันที่:** 4 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` main = `83677893`
branch `toby/n3b-followup` HEAD `2373dec2` (worktree `/Users/agapae/agapae-work/.toby-worktrees/n3b-followup`) · รายงาน `Output/Toby/2026-12-04-avegee-n3b.md` · ใบงาน `Output/Claudy/briefs/2026-12-04-avegee-n3b-zone2-followup.md` · หลักฐาน `Output/Review/2026-12-04-n3b/`
คุณเป้อนุญาตล้าง branch ที่ merge แล้ว · ห้ามแตะ clone ของ Codex app และ worktree ใน `.codex-worktrees/` · ห้ามแตะ worktree/branch อื่นของ Toby

## สรุปงานของ Toby
- บ้านห้าเหลี่ยมโซน 2 ขนาดเท่าโซน 1 (คุณเป้ 4 ธ.ค. "เอาขนาดเท่ากับของโซน1") · tea + dab กลับซ้าย-ขวาด้วยโค้ด (krata เดิมกลับอยู่ → ตั้งไม่กลับ)
- เงาโซน 2 ผ่านระบบตัด E3 ทุกชนิด (นอกพื้น 2.93% → 0%)
- ด่าน 1→2: กำแพงยาวด้านบน พื้นเดินถึงฐานกำแพง + ชั้นรั้วทับยามา · รั้วเฉียง 3 ชิ้นตัดเป็นแถบ 12 หน่วย
- ปรับเทสต์ที่ล้าสมัย `ui28a` (tea flip) และ `f12-input` (รั้วสะพานแถบ) · เทสต์ใหม่ `tests/n3b.test.mjs` · เทสต์เต็ม 2826/2812/14

## ขั้นตอน
1. รีวิว diff: การกลับด้าน (`STATION_FLIP.asia` ใน `src/data.js`) กลับภาพ+พื้นที่ชน+เปลวไฟ+ป้าย ไม่กลับตัวอักษร · ขนาดบ้านห้าเหลี่ยมไม่ทับสะพาน/ประตู · การตัดเงาอาคารไม่ทำให้เงาบนลานหาย · ด่าน 1→2 walk mask เปลี่ยนเฉพาะแนวกำแพง · การแก้เทสต์ `ui28a` `f12-input` ตรงพฤติกรรมใหม่ ไม่อ่อนลงเกินจำเป็น · cache id ทั้งสองที่ใน importmap · ไม่มีโค้ดดีบัก
2. merge `--no-ff` · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` 1 รอบ · ข้อตก 14 ข้อตรงรายชื่อ `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt` (ถ้า `G6 zones 2-4` ตก ให้รัน `tests/t3-one-body.test.mjs` เดี่ยวยืนยัน)
3. เปิดเกม Chromium headless (1366): เมืองโซน 2 เข้า tea กับ dab ได้ · บ้านห้าเหลี่ยมไม่ทับสะพาน D · ด่าน 1→2 เดินไปที่กำแพงยาวด้านบน หยุดที่ฐาน กำแพงบังขา · console ไม่มี error/404 ใหม่
4. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่ (ถ้า Actions ล้ม `No artifacts named "github-pages"` ให้ `gh run rerun`)
5. ล้าง: `git worktree remove /Users/agapae/agapae-work/.toby-worktrees/n3b-followup` · `git branch -d toby/n3b-followup` · `git push origin --delete toby/n3b-followup` (ห้ามแตะ `toby/n3b-merit`)

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน · 2. เทสต์ไม่มีข้อตกใหม่ (tests/pass/fail จริง) · 3. ตรวจในเกมข้อ 3 · 4. push + Pages ตรง SHA · 5. ล้าง branch
บันทึกผล `Output/Dale/2026-12-04-avegee-merge-n3b.md`
