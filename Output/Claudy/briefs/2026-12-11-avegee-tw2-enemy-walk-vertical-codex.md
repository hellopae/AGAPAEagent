# ใบงาน Codex — TW2: ปีศาจบนแผนที่ชายแดน เดินหน้า/หลัง ครบ 17 ชนิด

## บริบท
- คุณเป้ 11 ธ.ค. 2569: ปีศาจที่เดินเตร่บนแผนที่ชายแดน "วาดเพิ่มด้วยครับ" (ท่าหน้า/หลัง)
- ตอนนี้ (`origin/main`): `src/enemy-walk-assets.js` `ENEMY_WALK_ART` มี 17 ชนิด ทุกชนิดมีแค่ `img/<mob>-walk.webp` (4 เฟรมจัตุรัส หันขวา ท่าข้าง)
  `src/dungeon-view.js` ~608 วาดด้วย `drawCrewWalk(..., facing)` = พลิกซ้าย/ขวาอย่างเดียว เดินขึ้น/ลงจอก็ยังเห็นท่าข้าง
- ปีศาจเดินเฉพาะบนแผนที่ชายแดน (dungeon-view) ที่อื่นไม่ใช้
- ต้นแบบท่าหน้า/หลังที่ใช้ในเกมแล้ว: `img/crew-walk-vertical/<zone>/<name>.webp` (896×400 = 4 คอลัมน์ × 2 แถว · แถวบน = หันหน้าเข้ากล้อง (down) · แถวล่าง = หันหลัง (up)) + `drawVerticalWalk()` ใน `src/art.js` ~653
- 17 ชนิด: mob-pret, mob-pret2, mob-werewolf, mob-krahang, mob-pop, mob-tanee, mob-gaki, mob-kasha, mob-nukekubi, mob-hitodama, mob-skeleton, mob-bot, mob-bug, mob-worm, mob-cyber-guard, mob-cyber-lancer, mob-cyber-brute

## งานวาด (ImageGen ในตัว) — 17 แผ่น
- ไฟล์ `img/enemy-walk-vertical/<mob>.webp` รูปแบบเดียวกับ crew-walk-vertical (4 × 2, แถวบน down, แถวล่าง up, พื้นโปร่งใส, จุดเท้ากลางช่องขอบล่าง)
- อ้างอิงหน้าตาจาก `img/<mob>.webp` (ภาพยืน) + `img/<mob>-walk.webp` — ตัวเดียวกันเป๊ะ สี/สัดส่วน/อาวุธ/ของถือเดิม
- ตัวที่ไม่มีขา (ผีกระหัง, ดวงไฟวิญญาณ, นุเคะคุบิ, หนอน ฯลฯ) ใช้ท่าลอย/เลื้อย/โยกแทนสลับเท้า แต่ต้องมี 4 เฟรมต่อทิศ ไม่ซ้ำกันติดกัน
- ขนาดตัวเทียบท่าข้างเดิม (ตัวไม่โต/หดตอนเปลี่ยนทิศ) · `.webp` เท่านั้น
- ทำตามลำดับโซน: ไทย (pret, pret2, werewolf, krahang, pop, tanee) → เอเชีย (gaki, kasha, nukekubi, hitodama) → ตะวันตก (skeleton) → CyberHell (bot, bug, worm, cyber-guard, cyber-lancer, cyber-brute) · commit หลังจบแต่ละโซน

## งานโค้ด (เล็ก)
1. `enemy-walk-assets.js`: เพิ่ม `ENEMY_VERTICAL_ART` (Set ของชนิดที่มีไฟล์) + `enemyVerticalReady(key)`
2. `dungeon-view.js` ~604–608: คำนวณทิศจาก `dx,dy` (เกณฑ์เดียวกับ `workerHeading`: แนวตั้งเมื่อ |dy| > |dx|×1.2) → ถ้าขึ้น/ลงและมีไฟล์ ให้วาดจาก `img/enemy-walk-vertical/<mob>.webp` (แถว 0 down / 1 up, เฟรมตาม `animationTime` เหมือนท่าข้าง) · ไม่มีไฟล์หรือเดินข้าง → ทางเดิม
   ทำเป็น helper ของตัวเองหรือขยาย `drawVerticalWalk` ก็ได้ แต่ห้ามเปลี่ยนพฤติกรรมของลูกทีม/ไกด์
3. บอส (`a.enemy.boss`) ไม่เดิน — ไม่แตะ
4. preload ระดับ background ตามแบบไฟล์ walk ของปีศาจเดิม · bump `?v` + แท็ก `ui.js` ตาม OPS1
5. เทสต์ใหม่ `tests/tw2-enemy-walk-vertical.test.mjs`: 17 ไฟล์มีจริงและเป็น 4×2 · heading ขึ้น/ลงเลือกแถวถูก · เดินข้าง/ไม่มีไฟล์ → ท่าข้างเดิม · reduced motion ไม่เดิน · เทสต์เต็ม fail 0

## ข้อห้าม
- ห้ามแก้ `img/<mob>.webp` / `img/<mob>-walk.webp` เดิม · ห้ามแตะการเดินของลูกทีม ไกด์ คนงาน
- ห้ามเปลี่ยนเส้นทาง/ความเร็ว/จำนวนปีศาจ · ไม่ commit ภาพหลักฐานลง repo (ไว้ `output/coordination/2026-12-11-tw2/`)

## เกณฑ์รับงาน
1. 17 แผ่นครบ ตัวตรงกับภาพเดิม หน้า/หลังถูกทิศ
2. บนแผนที่ชายแดนทั้ง 3 เส้น ปีศาจเดินขึ้น/ลงจอเห็นหน้า/หลัง เดินข้างเห็นท่าข้าง ไม่กระพริบตอนเปลี่ยนทิศ
3. contact sheet + GIF ต่อโซนใน `output/coordination/2026-12-11-tw2/`
4. เทสต์ใหม่ + เทสต์เต็ม fail 0
