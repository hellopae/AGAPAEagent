# Dale: รีวิว + merge N2 รั้วสะพาน (Toby) → push — 4 ธ.ค. 2569

**ผล: PASS** (ครบทั้ง 5 ข้อของเกณฑ์รับงาน)

## สิ่งที่เปลี่ยน
- merge `toby/n2` (628bb991) เข้า `main` ด้วย `--no-ff` → **main = `8219dcf179f733760f747f70ad2e92b4d5a3269f`** (ก่อนหน้า `d7869c55`)
- สะพานโค้งแดง asia A (m4) และ D: ย้ายแถบเดินออกจากรั้วหลังมาอยู่หลังรั้วหน้า (hw 9→7 และ 8→6) · เพิ่ม `rail:[บน,ล่าง]` ต่อสะพาน · แก้เทสต์ N1 ให้ import ผังเมือง instance เดียวกับ `walk.js`
- Live: https://hellopae.github.io/AVEGEE/ (version.json = `8219dcf1`)

## ข้อ 1 รีวิว diff — ผ่าน
- `town-bridge-rail-front.js`: เพิ่ม `railSpan(b, band)` — ถ้าไม่มี `b.rail` คืน `[hw*topK, hw+below]` ซึ่งเท่ากับสูตรเดิมทุกตัวอักษร → สะพานที่ไม่มี `rail` (ที่เหลือ 11 จาก 13) ทำงานเหมือนเดิมทุกพิกเซล
- `town-bridge-rails.js`: เปลี่ยนเฉพาะ asia A และ D (path เลื่อนลง 5–6 หน่วย, hw ลด, เพิ่ม rail) · สะพานอื่นไม่ถูกแตะ
- cache id ใน importmap อัปทั้งสอง: `town-bridge-rails.js?v=20261115-t2-rails-n2` และ `town-bridge-rail-front.js?v=20261119-t3-railfront-n2` (ตรวจแล้วโหลดจริงบน Pages ได้ 200) · ไม่มีที่อื่นอ้างถึง id เก่า
- แก้เทสต์ N1: `town-layout.js` → `town-layout.js?v=k1d` ตรงกับที่ `src/walk.js` import จริง (บรรทัด 1) — ไม่ได้ทำให้เทสต์อ่อนลง แค่ให้เทสต์ตรวจ instance ที่เกมใช้
- เทสต์เดิมที่ปรับ 2 จุด (ข้อสังเกต ไม่ใช่ blocker): `t2` ผ่อนขอบ hw จาก ≥7 เป็น ≥5 (รองรับ hw 6/7) · `t3` ผ่อนเงื่อนไข "แถบเริ่มใต้เส้นกลาง" เฉพาะสะพานที่มี `rail` (ต้องเริ่มเหนือแถบเดิน) — ยังคงเข้มงวดเต็มกับสะพานที่ไม่มี `rail` · มีเทสต์ใหม่ `tests/n2-bridge-rails.test.mjs` (54 บรรทัด) คลุมของใหม่
- ไม่มี `console.*` / `debugger` ใน diff

## ข้อ 2 เทสต์เต็ม — ผ่าน (1 รอบ)
`node --test --test-concurrency=6 tests/*.test.mjs` บน main หลัง merge:
- **tests 2815 · pass 2801 · fail 14 · cancelled 0 · skipped 0**
- รายชื่อ 14 ข้อตกตรงกับ `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt` ครบทุกข้อ ไม่มีข้อตกใหม่

## ข้อ 3 ตรวจในเกม — ผ่าน
Chromium headless (Playwright), เมืองโซน 2 (asia), จอ 1366×768, `ONLY=A,D python3 scripts/n1-walk-check.py town ... asia 1366 768`, ใช้เมาส์คลิกจริง + กดคีย์ลูกศร, ไปกลับทั้ง 2 สะพาน:

| สะพาน | ทิศ | เมาส์ ถึงปลาย | ratio | stalls | คีย์ ถึงปลาย |
|---|---|---|---|---|---|
| A | fwd | ใช่ (4.52 วิ) | 1.03 | 1 (31 เฟรม ≈1.5 วิ) | ใช่ (stuck 0) |
| A | back | ใช่ (2.32 วิ) | 1.02 | 0 | ใช่ (stuck 0) |
| D | fwd | ใช่ (1.57 วิ) | 1.00 | 0 | ใช่ (stuck 0) |
| D | back | ใช่ (1.57 วิ) | 1.00 | 0 | ใช่ (stuck 0) |

- `asia errors []` — console ไม่มี error/404
- contact sheet (`n2-bridge-shots.py` แถว หลัง/กลาง/หน้า × 20/50/80% ของสะพาน): ที่ขอบหลังของแถบเดิน ยามาอยู่บนดาดฟ้าหลังรั้วหน้า ไม่ได้ยืนบนรั้วหลัง · ที่ขอบหน้า รั้วหน้าบังขา เห็นเงาวงใต้รั้ว · ภาพเก็บที่ scratchpad `n2check/dale-asia-A-sheet.png`, `dale-asia-D-sheet.png` (ชั่วคราว ไม่ได้คัดลอกเข้า Output/Review)
- ข้อสังเกต: A fwd เมาส์มี stall 1 ครั้ง ~1.5 วิ ช่วงต้น (ไปถึงปลายได้ ratio 1.03) — บันทึกไว้ ไม่ใช่ blocker · คีย์ asia D ติดนิ่ง: ไม่พบในรอบนี้ (stuck_samples 0 ทุกรอบ)

## ข้อ 4 push + Pages — ผ่าน
- `git push origin HEAD:main` (fast-forward, ไม่ force) `d7869c55..8219dcf1`
- Actions "Deploy Pages" run 47276608682 สำเร็จ (ไม่ต้อง rerun)
- `https://hellopae.github.io/AVEGEE/version.json` → `{"build":"8219dcf1","time":"2026-12-04T05:49:14.629Z"}` ตรง SHA

## ข้อ 5 ล้าง branch — ผ่าน
- `git worktree remove .toby-worktrees/n2-bridge` · `git branch -d toby/n2` · `git push origin --delete toby/n2` ทำแล้ว
- ไม่แตะ `.toby-worktrees/n2` (branch `toby/n2-sprite-idle` ยังอยู่), clone/worktree ของ Codex
- `git status` ของ AVEGEE สะอาด (เหลือแค่ `.codex-worktrees/` untracked ที่มีมาก่อน)

## ย้อนกลับ
`git revert -m 1 8219dcf1` บน main แล้ว push (จะย้อน importmap id กลับด้วย) — หรือ revert เฉพาะ 2 commit ของ Toby (dcbd5006, 628bb991)

## ไม่ได้ทำ (ตามใบงาน)
west A (โซน 3) เมาส์อ้อมบางครั้ง · cyberhell D ratio 1.17
