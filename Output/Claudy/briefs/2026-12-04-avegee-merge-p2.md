# ใบงาน Dale: รีวิว + merge P2 แก้เกมโหลดหนัก (Toby) → push + ภาพเทียบความคมข้อ ก

**ผู้ทำ:** Dale · **วันที่:** 4 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` main = `0b20bb5b`
branch `toby/p2-load` HEAD `ce961d84` (worktree `/Users/agapae/agapae-work/.toby-worktrees/p2-load`) · รายงาน `Output/Toby/2026-12-04-avegee-p2.md` · ใบงาน `Output/Claudy/briefs/2026-12-04-avegee-p2-load-fixes.md` · ผล P1 ของคุณ `Output/Dale/2026-12-04-avegee-p1-load-perf.md` · หลักฐาน `Output/Review/2026-12-04-p2/`
คุณเป้อนุญาตล้าง branch ที่ merge แล้ว · ห้ามแตะ clone ของ Codex app, `.codex-worktrees/`, worktree/branch อื่นของ Toby
คุณเป้ 4 ธ.ค.: "เว้น ก. ไปก่อน" · "ลองแก้ข้ออื่นๆ ก่อน ถ้าไม่ดีขึ้น ค่อยทำข้อ ก."

## สรุปงานของ Toby
- ข: chunk timeout 60/120 วิ · 6 chunk รอบจุดเกิดก่อน warmRest · preview ไม่ถูกล้างตอน GPU หลุด + console.warn · ค: gpu-hold ใช้ createImageBitmap + worker · ง: เพดาน 30 Hz (no-op ที่ ~30 fps) · จ: ภาพสถานี 5.4 MB ออกจาก gate, วิดีโออินโทร preload="none"
- พื้นคม 400 KB/s + CPU 4×: 40 → 4.1 วิ · เฟรมค้าง gpu-hold 8 → 0 · gate 61.6 → 56.4 MB · **fps ไม่เปลี่ยน** (เดิน 9–13)
- เทสต์เต็ม 2848/2834/14 · แก้เทสต์ `t3-gpu-hold` `t1c-gpu-cache-audit` `terrain-loading-recovery`

## ขั้นตอน
1. รีวิว diff: worker ของ gpu-hold โหลดได้บน Pages (path/MIME/importmap) และมีทางสำรองถ้า worker ใช้ไม่ได้ · timeout ใหม่ยังกู้การโหลดที่ค้างจริงได้ · ไม่มีจุดที่พื้นดำ · วิดีโออินโทร preload="none" ยังเล่นได้ตอนต้องเล่น · ภาพสถานีที่ย้ายออกจาก gate ไม่ทำให้สถานีว่างตอนเข้าเมือง · การแก้เทสต์ 3 ไฟล์ไม่อ่อนลงเกินจำเป็น · cache id ทั้งสองที่ใน importmap · ไม่มี mapDprCap เปลี่ยน · ไม่มีโค้ดดีบัก
2. merge `--no-ff` · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` 1 รอบ · ข้อตก 14 ข้อตรงรายชื่อ `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt`
3. เปิดเกม Chromium (1600): เซฟใหม่ ฉากเปิดเรื่องเล่น → เมืองโซน 1 พื้นขึ้น ไม่ดำ · เดินถึงสถานีที่ย้ายภาพออก (sala/sawan/krajok) ภาพขึ้น · ศึก 1 ครั้งมีเพลง · console ไม่มี error/404 ใหม่ (ดู console ว่า worker โหลดได้)
4. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่ (ถ้า Actions ล้ม `No artifacts named "github-pages"` ให้ `gh run rerun`) · เปิดเว็บจริง 1 รอบ ดู console ว่า worker ของ gpu-hold โหลด 200
5. ล้าง: ปิด HTTP server พอร์ต 8941/8942 ที่ Toby เปิดค้าง (เฉพาะ process ที่เสิร์ฟจาก `.toby-worktrees/p2-*`) · `git worktree remove` `.toby-worktrees/p2-load` และ `.toby-worktrees/p2-base` · `git branch -d toby/p2-load` · `git push origin --delete toby/p2-load` (ลบ branch ของ p2-base ด้วยถ้ามีและไม่ได้ push งานอื่น)
6. **ภาพเทียบข้อ ก ให้คุณเป้ตัดสิน (ไม่แก้โค้ด):** บน main ใหม่ เมืองโซน 1 จุดเดียวกัน (ลานใต้มีต้นไม้ อาคาร ยามา) ที่ Chromium headed 1791×981 DPR 2 ถ่ายด้วย `?mapdpr=2` (ปัจจุบัน) `?mapdpr=1.5` `?mapdpr=1` (ถ้าพารามิเตอร์รับ 1.5 ไม่ได้ บอก) · ภาพเต็มจอ + ภาพครอปซูม 2× ตรงต้นไม้/หลังคา/ตัวยามา วางเรียง 3 ช่อง · วัด fps ยืนนิ่ง 10 วิ + เดิน 10 วิ ต่อค่า (วิธีเดียวกับ P1) · บันทึกที่ `Output/Review/2026-12-04-p2/dpr-compare/`

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน · 2. เทสต์ไม่มีข้อตกใหม่ (tests/pass/fail จริง) · 3. ตรวจในเกมข้อ 3 · 4. push + Pages ตรง SHA + worker 200 · 5. ล้างครบ · 6. ภาพเทียบ + ตาราง fps ข้อ 6
บันทึกผล `Output/Dale/2026-12-04-avegee-merge-p2.md`
