# ใบงาน Dale: รีวิวและ merge ชุด TV5 (R1a, R2, R1b, R1c, R3) เข้า AVEGEE main แล้วเปิดเกมที่ 8942

วันที่ 14 ธ.ค. 2569 · ผู้สั่ง Claudy · ผู้ทำ Dale

## บริบท
- repo หลัก `/Users/agapae/agapae-work/AVEGEE` อยู่ที่ main `b2dfd63a` สถานะสะอาด
- branch ที่จะ merge คือ **`codex/20261214T073753Z-21acb2b4`** ซึ่งเป็น branch สุดท้ายของคิวต่อกัน มี commit ของทั้ง 5 รอบเรียงบน `b2dfd63a`:
  - `6ca864f2` R1a
  - `affee102` R2
  - `70550bff` R1b
  - `ec528c5c` R1c
  - `9b9cebbe` R3
  - รวม 291 ไฟล์ ประมาณ +20k บรรทัด
- worktree: `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/20261214T073753Z-21acb2b4`
- handoff แต่ละรอบอยู่ใน branch: `docs/handoffs/2026-12-14-tv5-{r1a,r2,r1b,r1c,r3}.md`
- **ห้าม merge** branch `codex/20261214T055642Z-bb96add7` เพราะเป็นรอบ R3 ที่ Claudy หยุดกลางทาง

## ขั้นตอน
1. ตรวจว่า branch ถูก push แล้ว (`git fetch` แล้ว `git branch -r | grep 21acb2b4`) และใช้ `b2dfd63a` เป็นฐานจริง (`git merge-base`)
2. รีวิว diff `b2dfd63a..codex/20261214T073753Z-21acb2b4`:
   - **ภาพใหม่ต้องเป็น .webp ทั้งหมด** ใน `img/` ห้ามมี .png/.jpg ใหม่ที่เกมใช้
   - ห้ามมีวิดีโอหรือภาพหลักฐานจาก `output/` หลุดเข้ามา
   - cache id ใน import map, entry ของ `ui.js` และไฟล์ CSS ใหม่ (`src/battle-camera.css`) ต้องตรงกันเป็น `tv5r1c` หรือใหม่กว่า
   - `src/battle-ultimate.js` และ `index.html` ต้อง import ถูก
   - การเปลี่ยนสมดุลเกมที่ยอมรับมีจุดเดียว คือ `wukong.move.kind` เปลี่ยนเป็น `group` ตามที่คุณเป้สั่ง ถ้าพบการเปลี่ยนตัวเลขเกมอื่น ให้รายงาน
   - ดูไฟล์ใหญ่ผิดปกติ (`git diff --stat` แล้วดูไฟล์ webp ที่ใหญ่เกิน 1.5 MB)
3. merge เข้า main แบบ `--no-ff` ข้อความว่า "TV5: merge codex/20261214T073753Z-21acb2b4 (R1a R2 R1b R1c R3) - Dale review" แก้จุดเล็กเองได้ใน commit แยก
4. รันเทสต์เต็มชุดบน main: `node --test --test-concurrency=6 tests/*.test.mjs` ต้องได้ 0 fail
5. push main
6. เปิดเซิร์ฟเวอร์เกมที่ **http://127.0.0.1:8942** ให้เป็นงานล่าสุดตาม skill `avegee-preview` (`.claude/skills/avegee-preview/SKILL.md` ใน AGAPAE Agent) เปิดหน้าแรกโดยไม่มี console error แล้วเข้าศึกหนึ่งครั้ง ถ้าทำได้ ให้เห็นว่าโมดูลใหม่โหลดได้
7. **อย่าลบ worktree ของ Codex** ทุกตัวที่มี `20261214T0` เพราะคุณเป้ยังต้องตรวจ
8. ไม่ต้อง deploy Pages

## เกณฑ์รับงาน
ตอบเป็น PASS หรือ FIX LIST ตามข้อ 1–6 พร้อมรายงาน:
- commit hash ของ merge
- ผลเทสต์ (ผ่าน/ล้ม/ข้าม)
- สถานะ push
- เซิร์ฟเวอร์ 8942 ใช้ commit ไหน
