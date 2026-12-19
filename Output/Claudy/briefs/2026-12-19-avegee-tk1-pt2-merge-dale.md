# ใบงาน Dale — รีวิว + merge TK1 (ระบบคุยรูปครึ่งตัว) + PT2 (รูปตอนคุยทีมโซน 1) · 19 ธ.ค. 2569

## ที่มา
คุณเป้อนุมัติรูปแบบกล่องคุย (mock-room-v2) "ทำต่อได้เลย" · Toby ทำ TK1 เสร็จ · Codex วาด PT2 เสร็จ (Claudy ตรวจภาพผ่าน on-model ทุกตัว)
- TK1: branch `toby/tk1-talk-portrait` commit `08d99980` worktree `/Users/agapae/agapae-work/.toby-worktrees/tk1` · รายงาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/2026-12-19-avegee-tk1-talk-portrait.md` · README ใน branch `docs/tk1-talk-portrait/README.md` · ใบงาน `briefs/2026-12-19-avegee-tk1-talk-portrait-system-toby.md`
- PT2: branch `codex/20261219T104335Z-3dfa83ee` commit `89be1078` — `img/talk/*.webp` 10 ไฟล์ 640×960 + `art-src/talk-portraits/` + `docs/art-reviews/2026-12-19-pt2/`

## งาน
1. **รีวิวโค้ด TK1** ตามเกณฑ์ใบงาน Toby (พฤติกรรมเดิมคงอยู่, สำรองรูป, ไม่แตะบท/ศึก/สอบสวน, ไม่ลบบับเบิลที่ส่วนอื่นใช้) · ส่วนที่ไม่ผ่าน: ข้อเล็กแก้เอง ข้อใหญ่ส่ง FIX LIST กลับ Claudy
2. **ข้อที่ Claudy เห็นจากภาพหลักฐาน — แก้ใน merge นี้:** กล่องข้อความโปร่งจนเห็นปุ่ม/HUD ด้านล่างทะลุขึ้นมา (ภาพ `Output/Review/talk-portrait/tk1/02-*.png`, `06-*.png` เห็นปุ่มจางๆ ใต้ข้อความ) → ทำพื้นกล่องทึบขึ้น หรือซ่อน/หรี่ HUD ที่อยู่ใต้กล่องระหว่างคุย ให้อ่านข้อความชัด · ปุ่มเควสต์ในกล่องต้องยังกดได้
3. **merge ทั้งสอง branch เข้า main** — `img/talk/yama-*` `nira-*` มีทั้งสอง branch (ชื่อเดียวกัน ไบนารีชน) → **ใช้ของ PT2** · ไฟล์อื่นของ PT2 (6 ตัว) ต้องถูกประกาศใน manifest ของ `src/talk-portraits.js` ให้ระบบใช้รูปครึ่งตัวจริงแทนโปรไฟล์ · bump `IMAGE_REVISIONS` ของ talk ตาม README ของ Toby
4. ตัดสินแล้ว (Claudy): นิรายังคงเปิด "โต๊ะทีม" เมื่อกด ไม่ต้องเพิ่มเป็นเป้าคุย · ชื่อยักษ์ทวารบาลจาก `guardName(zone)` คงไว้ · cache-bust ไฟล์เดิม (ui.js ฯลฯ) ยังไม่ต้อง ทำตอน deploy รอบหน้า
5. รันเทสต์ทั้งชุด + เปิดเกมบนเครื่อง จับภาพ 1920×1080 คุยกับ ทัณฑ์ / เพลิง / ยักษ์ทวารบาล (ต้องเป็นรูปครึ่งตัวแล้ว) + คนงาน 1 ภาพ → `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/talk-portrait/merge/`
6. push main · ไม่ deploy Pages · เปิดเซิร์ฟเวอร์ 8942 ให้เป็นงานล่าสุดได้ (คุณเป้ตรวจบนเครื่อง)

## ไม่รวมในงานนี้
- PF1c (ชฎาโปรไฟล์โซน 1) ยังรอคุณเป้ OK — อย่า merge

## เกณฑ์รับงาน
1. main มี TK1 + PT2 เทสต์เขียว (ระบุจำนวน) push แล้ว
2. คุยกับทีมโซน 1 ขึ้นรูปครึ่งตัวจริง · กล่องข้อความอ่านชัด ไม่เห็น HUD ทะลุ
3. ภาพหลักฐาน 4 ภาพ + รายงาน: commit, ผลรีวิว (ข้อที่แก้เอง / FIX LIST ถ้ามี)
