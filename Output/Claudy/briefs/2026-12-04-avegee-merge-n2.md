# ใบงาน Dale: รีวิว + merge N2 รั้วสะพาน (Toby) → push

**ผู้ทำ:** Dale · **วันที่:** 4 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` main = `d7869c55`
branch `toby/n2` HEAD `628bb991` (worktree `/Users/agapae/agapae-work/.toby-worktrees/n2-bridge`) · รายงาน `Output/Toby/2026-12-04-avegee-n2.md` · ใบงาน `Output/Claudy/briefs/2026-12-04-avegee-n2-bridge-rails.md` · หลักฐาน `Output/Review/2026-12-04-n2/`
คุณเป้อนุญาตล้าง branch ที่ merge แล้ว · ห้ามแตะ clone ของ Codex app และ worktree ใน `.codex-worktrees/` · ห้ามแตะ worktree `.toby-worktrees/n2` (branch เก่า `toby/n2-sprite-idle` ไม่เกี่ยวงานนี้)

## สรุปงานของ Toby
- m4 = สะพานโค้งแดงมุมขวาบน เมืองโซน 2 (asia A) · สาเหตุ: เส้นกลางพื้นเดินวัดไว้ที่ราวบนของรั้วหน้า + hw กว้าง เท้าเลยขึ้นรั้วหลัง · แถบรั้วหน้า T3 ตัดต่ำกว่าเท้า
- แก้ asia A (hw 9→7) และ asia D (hw 8→6) · เพิ่ม `rail:[บน,ล่าง]` ต่อสะพานใน `town-bridge-rail-front.js` (ไม่ระบุ = เหมือนเดิม)
- แก้เทสต์ N1 `tests/n1-border-walking.test.mjs` ที่ import ผังเมืองคนละ instance กับ `walk.js`
- เทสต์เต็ม 2815/2801/14

## ขั้นตอน
1. รีวิว diff: `src/town-bridge-rails.js` `src/town-bridge-rail-front.js` · สะพานที่ไม่มี `rail` ต้องทำงานเหมือนเดิมทุกพิกเซล · cache id ทั้งสองที่ใน importmap · การแก้เทสต์ N1 ถูกต้อง (ไม่ได้ทำให้เทสต์อ่อนลง) · ไม่มีโค้ดดีบัก
2. merge `--no-ff` · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` 1 รอบ · ข้อตก 14 ข้อต้องตรงรายชื่อ `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt`
3. เปิดเกม Chromium headless เมืองโซน 2 (1366): ยามาเดินข้ามสะพาน asia A และ D ด้วยเมาส์ ถึงอีกฝั่ง · บนสะพานรั้วหน้าบังขา ไม่ยืนบนรั้วหลัง · console ไม่มี error/404 ใหม่
4. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่ (ถ้า Actions ล้ม `No artifacts named "github-pages"` ให้ `gh run rerun`)
5. ล้าง: `git worktree remove /Users/agapae/agapae-work/.toby-worktrees/n2-bridge` · `git branch -d toby/n2` · `git push origin --delete toby/n2`

## ไม่ต้องทำ (บันทึกไว้แยกงาน)
west A (โซน 3) เมาส์อ้อมบางครั้ง (เกิดบน main ด้วย) · cyberhell D ratio 1.17 · คีย์ asia D ติดนิ่ง 2/20 รอบ (ถ้าเห็นตอนตรวจข้อ 3 ให้บันทึกไว้)

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน · 2. เทสต์ไม่มีข้อตกใหม่ (tests/pass/fail จริง) · 3. ตรวจในเกมข้อ 3 · 4. push + Pages ตรง SHA · 5. ล้าง branch
บันทึกผล `Output/Dale/2026-12-04-avegee-merge-n2.md`
