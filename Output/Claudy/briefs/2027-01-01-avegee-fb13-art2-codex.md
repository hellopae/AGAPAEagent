> ยกเลิก 1 ม.ค. 2570: Codex app ทำเสร็จแล้ว (claude/perf53 e6a09b52)

# FB13-ART2 — ภาพฉากศึกหน้าประตูชายแดน มุมข้าง โซน 2–4 (Codex ImageGen 3 ภาพ)
ฐาน: claude/en2 · งบ ImageGen ไม่เกิน 9 ครั้งรวม เวลาไม่เกิน 45 นาที ใกล้หมดให้ส่งเท่าที่เสร็จ

## ทำ
- `img/frontier-route/battle-gate-asia-v1.webp`, `battle-gate-west-v1.webp`, `battle-gate-cyberhell-v1.webp` · 1672×941 พื้นทึบ 1 เฟรม
- มุมกล้อง ระดับเส้นพื้น และพื้นที่ว่างตรงกับ `img/frontier-route/battle-border-v1.webp` (โซน 1) · ครึ่งล่างเป็นพื้นโล่งให้ตัวละครสองฝั่งยืน ไม่มีของบังบริเวณเท้า
- หน้าตาประตู กำแพง พื้น และของประดับต้องเป็นของโซนนั้นจริง ดูจาก `img/frontier-courtyards/asia/zg2.webp`, `west/zg3.webp`, `cyberhell/zg4.webp` · กลางคืน แสงมืดโทนเดียวกับลาน สว่างใกล้คบไฟและประตู · ลายเส้น pixel art เดียวกับฉากศึกอื่น
- ไม่มีตัวละคร ไม่มีตัวหนังสือ
- โค้ด 1 จุด: `battleBackground()` ใน `src/battle-background.js` ให้ศึกที่ `atBorder` ของโซน 2–4 ใช้ภาพใหม่ (โซน 1 ถนนระหว่างโซน โคลอสเซียม และถ้ำคงเดิม) + เทสต์ + เพิ่มเวอร์ชันใน import map และรายการ preload ตามวิธีเดิม

## เกณฑ์รับงาน
- ภาพเปิดได้ ขนาดตรง · แผ่นเทียบ 4 โซนคู่กัน `output/fb13/evidence-art2/compare.webp` และ `review.md` (จุดที่ไม่มั่นใจ)
- เทสต์ที่เกี่ยวข้องผ่าน (battle-background, fb13-*, preload) · ห้ามแก้ไฟล์ภาพเดิม · ห้าม deploy
