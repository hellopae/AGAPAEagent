# ใบงาน Dale — merge รูปตอนคุยโซน 2–4 (PT3/PT4/PT5) + ผูกรูปคนงาน · 19 ธ.ค. 2569

## ที่มา
คุณเป้สั่ง "เพิ่มงานรูปครึ่งตัวของตัวละครต่างๆ เข้าคิว" · Codex วาดครบ Claudy ตรวจภาพผ่าน on-model ทุกตัว (ภาพเทียบ `Output/Review/talk-portrait/pt3|pt4|pt5/compare.jpg`)
- PT3 บูรพา + คนงานโซน 1: branch `codex/20261219T113526Z-c0b68538` (6a312b16)
- PT4 ปัจฉิม: branch `codex/20261219T114850Z-8ad9c026` (d8d4eca8)
- PT5 ไซเบอร์: branch `codex/20261219T120215Z-7ccff6b4` (b356da8b)
ทั้งสามแตกจาก main `f736a53f` และเพิ่มเฉพาะไฟล์ใหม่ใน `img/talk/` + `art-src/talk-portraits/` + `docs/art-reviews/` (ไม่แตะ src)

## งาน
1. merge ทั้ง 3 branch เข้า main (main ล่าสุดมี TK1+PT2 และ PF1c ของ Dale รอบก่อน)
2. **บีบไฟล์ใหญ่ผิดปกติ:** `img/talk/yama-west-normal.webp` `yama-west-surprised.webp` `nira-west-normal.webp` `nira-west-worried.webp` ราว 445 KB/ไฟล์ (ตัวอื่น 50–110 KB) → แปลงใหม่ 640×960 RGBA WebP q≈85 (จาก `art-src/talk-portraits/*.png`) ให้ขนาดใกล้ตัวอื่น · ตรวจทุกไฟล์ใน `img/talk/` 640×960 RGBA และ ≤ ~150 KB
3. ประกาศรูปใหม่ใน manifest `src/talk-portraits.js`: ทุก key (yama nira taan plerng kan boon dam guard) × โซน asia/west/cyberhell ตามไฟล์ที่มีจริง (mood: yama surprised, nira worried)
4. **ผูกรูปคนงาน:** เป้าคุย kind `worker` (key = id คนงาน) ให้ใช้ `worker-<zone>-normal` (มี th/asia/west/cyberhell) แทน "ไม่มีรูป" · วิญญาณยังไม่มีรูปเหมือนเดิม · เพิ่ม/แก้ unit test
5. ตรวจว่าระบบเลือกรูปตามโซนปัจจุบันจริง (ไม่ตกไปใช้ th) · bump `IMAGE_REVISIONS` ของ `img/talk/` (เช่น `pt345`)
6. รันเทสต์ทั้งชุด · จับภาพ 1920×1080 คุยในโซน asia 1 ภาพ + west 1 + cyberhell 1 + คนงาน 1 → `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/talk-portrait/merge-pt345/` (ใช้สคริปต์ evidence เดิมปรับโซนได้)
7. push main · ไม่ deploy · 8942 เสิร์ฟ main ล่าสุด

## เกณฑ์รับงาน
1. main มีรูป 3 โซน + คนงาน ขนาดไฟล์ปกติ เทสต์เขียว (จำนวน) push แล้ว
2. คุยในแต่ละโซนขึ้นรูปชุดโซนนั้น · คุยกับคนงานขึ้นรูปคนงาน
3. ภาพหลักฐาน 4 ภาพ + รายงาน commit / ข้อที่แก้
