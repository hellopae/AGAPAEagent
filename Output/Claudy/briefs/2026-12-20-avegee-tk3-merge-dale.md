# ใบงาน Dale — รีวิว + merge TK3 (กรอบ B + ซ่อน bubble + รูปหันเข้ากลาง) · 20 ธ.ค. 2569

- branch `toby/tk3-frame-b` (1057fed6 กรอบ B → 97377b22 TK3b) จาก main eef91df7 · worktree `/Users/agapae/agapae-work/.toby-worktrees/tk3-frame-b`
- ใบงาน `briefs/2026-12-20-avegee-tk3-talk-frame-b-toby.md` · โน้ต `Output/Toby/2026-12-20-tk3-frame-b.md` · หลักฐาน `Output/Review/talk-frame/ingame/` (Claudy ดูแล้ว ผ่าน)

## ตรวจ
1. นำเข้าแค่ไฟล์แบบ B (ไม่มี talk-*-a/-c ใน img/ หรือ art-src/) · ไม่มีการลบ/แตะ `output/` หรือไฟล์นอกงาน (Toby เคยเผลอ git rm --cached แล้วยกเลิก — ยืนยันใน diff)
2. css กรอบ: `--tk-u` clamp สเกล, `.tk-box::before` border-image, ป้ายชื่อ 3-slice, ปุ่มพื้นที่กด ≥84×44 · TK2 inert/หรี่ยังทำงาน
3. TK3b: `isTalkBoxOpen()` + `scene.js` ไม่วาด bark ตอนเปิด ล้าง `c.say` · ปิดทุกทางคืนปกติ · ไม่มี state ค้าง (ตัวนับเปิด/ปิด)
4. `TALK_PORTRAIT_FACE` ครบทุกไฟล์ · flip ที่ img ไม่ชน animation
5. ภาพใหม่ใน img/ui ถูกโหลดเฉพาะตอนคุย (ไม่เพิ่ม preload ทั้งเกมโดยไม่จำเป็น) · `?v=` bump
6. merge --no-ff · `node --test tests/*.test.mjs` เขียว · push · ไม่ deploy · 8942 เสิร์ฟ main ล่าสุด · ลบ worktree tk3-frame-b + branch หลัง merge ได้

## เกณฑ์รับงาน
PASS/FIX LIST (ข้อเล็กแก้เองได้) · commit main · ผลเทสต์
