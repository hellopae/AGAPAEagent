# ใบงาน Codex TJC2: ภาพเปิดท่า "ประสานพิพากษา" (cut-01) ชุดโซน 2–4

## บริบท
- repo: `/Users/agapae/agapae-work/AVEGEE` (main ณ ตอนรัน)
- ท่า `teamJudgment` เปิดด้วยภาพ `img/skills-v1/th/yama-teamJudgment-cut-01.webp` (ยามาชุดไทยยกดาบสั่งทีม คลื่นแสงทองพุ่งไปขวา) — ตอนนี้ทุกโซนใช้ภาพไทยภาพนี้
- งาน TJC (run `20261216T120118Z-7f07bc0b`) วาดภาพปิดท้าย rush/front ครบ 4 โซนแล้ว ชุดยามาต่อโซนต้องตรงกับชุดนั้น — ภาพอ้างอิง:
  - `/Users/agapae/agapae-work/.codex-worktrees/20261216T120118Z-7f07bc0b/img/skills-v1/<asia|west|cyberhell>/yama-teamJudgment-rush.webp` และ `-front.webp`
  - (ถ้า worktree ถูกลบแล้ว ภาพเดียวกันอยู่ใน main ที่ `img/skills-v1/<zone>/`)
- **คุณเป้สั่ง 17 ธ.ค.:** วาด cut-01 ชุดแต่ละโซนด้วย

## งานวาด (3 ภาพ)
- `img/skills-v1/asia/yama-teamJudgment-cut-01.webp`, `img/skills-v1/west/...`, `img/skills-v1/cyberhell/...`
- ขนาด 1375×768 webp เท่าภาพไทย
- **ท่าและองค์ประกอบเหมือนภาพไทย cut-01:** ยามายืนกางขา ยกดาบทองมือขวา มือซ้ายชี้ไปข้างหน้าสั่งทีม คลื่นแสงทองพุ่งไปทางขวา
- ชุด/หมวกและฉากหลังต่อโซน ให้ตรงภาพ rush/front ของโซนนั้น: asia กิโมโนแดงลายดอก หมวกดำ ฉากโทริอิ/เจดีย์/ซากุระ · west ชุดเขียวขนสัตว์ หมวกเขาไวกิ้ง ฉากหิมะ/แสงเหนือ · cyberhell ชุดม่วงลายวงจรเรืองฟ้า หมวกม่วง ฉากม่วงนีออน-ลาวา
- ลายเส้น หน้า เขา สีผิว ให้เป็นยามาตัวเดียวกับภาพไทยและภาพ rush/front · ห้ามมีตัวอักษร/ลายน้ำ

## งานโค้ด
1. `src/combat-skill-assets.js`: ให้ `teamJudgment` ของโซน asia/west/cyberhell ใช้ cut-01 ของโซนตัวเอง (ไทยคงเดิม) — แก้แค่ส่วนเลือกภาพเปิดท่า ไม่แตะรายการภาพ rush/front
2. preload ภาพใหม่ตามกฎเดียวกับภาพ cut เดิม · bump `?v=` ไฟล์ที่แก้
3. เทสต์: `skillScenes('teamJudgment', zone)[0]` ได้ภาพของโซนนั้นทั้ง 4 โซน · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` fail 0

## ข้อห้าม
- ไม่แก้ภาพ rush/front ไม่แก้จังหวะท่า ไม่แก้ท่าอื่น
- หลักฐานไม่ commit

## หลักฐาน (`output/coordination/2026-12-17-tjc2/` ไม่ commit)
- contact sheet 4 แถว (th asia west cyberhell) × 3 คอลัมน์ (cut-01, rush, front)

## เกณฑ์รับงาน
1. 3 ภาพครบ ขนาด/ชื่อถูก ท่าตรงภาพไทย ชุดตรงโซน ยามาตัวเดียวกัน
2. ในเกมแต่ละโซนเปิดท่าด้วยภาพของโซนนั้น
3. เทสต์ผ่านครบ
