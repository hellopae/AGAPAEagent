# ใบงาน Dale: รีวิว + merge E8 (Toby) → push

**ผู้ทำ:** Dale · **วันที่:** 4 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` main = `43ea72ec`
branch `toby/e8` HEAD `5415df2f` (worktree `/Users/agapae/agapae-work/.toby-worktrees/e8`) · รายงาน `Output/Toby/2026-12-04-avegee-e8.md` (รวมหัวข้อ "รอบแก้") · ใบงาน `Output/Claudy/briefs/2026-12-04-avegee-e8-watson-nira-regions.md` · หลักฐาน `Output/Review/2026-12-04-e8/` (`fix-*` = รอบล่าสุด)
คุณเป้อนุมัติ 4 ธ.ค.: WATSON-03 ขนาดเดิม อยู่หลังเมนูได้บางส่วน · แก้นิราหันกลับตอนเริ่มเดิน · ล้าง branch ที่ merge แล้วได้ (คุณเป้อนุญาตแล้ว)
ห้ามแตะ clone ของ Codex app และ worktree อื่นใน `.codex-worktrees/`

## ขั้นตอน
1. รีวิว diff: `watson-scan-dom.js` (1.0× · z-index ใต้เมนู · pointer-events:none · ไม่ชนยามา/การ์ด/จำเลย) · `nira-rig-walk.js` `nira-rig-assets.js` (4 ภาค · cyberhell rightFacing) · `art.js` `drawStandee` กลับ face คีย์ crew-nira* · `scene.js` idle `-motion.face` · `frontier.js` ส่ง -1 ให้หันเหมือนเดิม · cache id ทั้งสองที่ใน importmap · ไม่มีโค้ดดีบัก
   - ตรวจจุดที่ Toby บอกว่าเปลี่ยนทิศโดยตั้งใจ (room.js ข้างเตียง · escortFace · map-travel.js) ว่าเหตุผลถูก และไม่มีจุดอื่นที่นิราหันผิดเพิ่ม (cutscene/DOM/ศึก ไม่ควรเปลี่ยน)
2. merge `--no-ff` · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` 1 รอบ · ฐาน 14 ข้อ `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt` (Toby ได้ 2811/2797/14)
3. เปิดเกม Chromium headless: ห้องสอบสวนโซน 4 กด "กานต์เปิดเบาะแส" (1366 + 390) WATSON-03 ขนาดเดิมหลังเมนู ปุ่มเมนูกดได้ · นิราเดิน→หยุดในเมือง 1 โซน ไม่หันกลับ · console ไม่มี error/404 ใหม่
4. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่ (ถ้า Actions ล้ม `No artifacts named "github-pages"` ให้ `gh run rerun`)
5. ล้าง: `git worktree remove /Users/agapae/agapae-work/.toby-worktrees/e8` · `git branch -d toby/e8` · `git push origin --delete toby/e8`

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน · 2. เทสต์ไม่มีข้อตกใหม่ (tests/pass/fail จริง) · ตรวจในเกมข้อ 3 · 3. push + Pages ตรง SHA · 4. ล้าง branch
บันทึกผล `Output/Dale/2026-12-04-avegee-merge-e8.md`
