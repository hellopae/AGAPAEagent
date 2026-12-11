# Dale — AVEGEE merge TW2b (12 ธ.ค. 2569)

**สถานะ:** PASS · merge commit `20730568` บน `main` (push แล้ว: `02200a87..20730568`)

## เปลี่ยนอะไร / ทำไม
Merge Codex run `20261211T163643Z-15a1b235` (commit `8c59efe3`) — ล้างหมอกเทาขอบสไปรต์โครงกระดูกกับมนุษย์หมาป่า
- `img/enemy-walk-vertical/mob-skeleton.webp`, `img/enemy-walk-vertical/mob-werewolf.webp`, `img/mob-werewolf-walk.webp`
- `tests/enemy-walk-th.test.mjs` — werewolf ตรวจ bounds รายเฟรมแบบตรงตัว `[[7,504],[12,504],[7,504],[2,509]]` แทนเช็กกึ่งกลางภาพ (เศษพิกเซลที่แยกจากตัวเคยปนในการวัด)
- `.gitignore` — เพิ่ม `/output/coordination/2026-12-11-tw2b/`
- ไม่มีไฟล์ใน `src/`

## ผลตรวจ
- webp ทั้ง 3 ไฟล์: Pillow เปิดได้ (896x400, 896x400, 2048x512 RGBA), `dwebp` ถอดรหัสได้, Chrome headless โหลดผ่าน localhost:8942 ได้ครบ (onload ทั้ง 3)
- ไม่มีเทสต์ผูกกับจำนวนไบต์ของ webp
- เทสต์เต็ม `node --test --test-concurrency=4 tests/*.test.mjs` หลัง merge: 2936 pass / fail 0 / skipped 0 (ใช้ ~27 นาที เพราะเครื่องโหลดหนักจาก Codex SR1 รันพร้อมกัน)
- เทสต์ werewolf: จุดสังเกต frame 2 เดิมกึ่งกลาง 258 (เลย ±2 จากเกณฑ์เดิม) จึงเปลี่ยนเป็นล็อก bounds ตรงตัว — เข้มกว่าเดิมในแง่ตำแหน่ง แต่ไม่เช็ก "กึ่งกลาง" เชิงความหมายอีก ถ้าแก้ภาพ werewolf ครั้งหน้าต้องอัปเดตค่าใน test

## URL / วิธีตรวจ
- ตรวจในเครื่อง (ตกลงไม่รอ Pages): เปิดเกมที่ http://localhost:8942 ดูมอนสเตอร์โครงกระดูกกับมนุษย์หมาป่า — ขอบต้องไม่มีหมอกเทา
- ภาพก่อน/หลัง Codex: `output/coordination/2026-12-11-tw2b/` (gitignore, ใน worktree ที่ลบแล้ว)

## Rollback
`cd /Users/agapae/agapae-work/AVEGEE && git revert -m 1 20730568` แล้วรันเทสต์ + push (ห้าม force)

## Cleanup
ลบ worktree + branch `codex/20261211T163643Z-15a1b235` ทั้ง local และ remote แล้ว ไม่แตะ TW1b (`7ee6b365`), SR1 (`ce306aea`), `037dee5b` และเซิร์ฟเวอร์ 8942 (PID 97260 ยังรันอยู่)
