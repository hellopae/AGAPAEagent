# Dale · AVEGEE merge E8 (toby/e8 -> main) — PASS

main ใหม่ = `d7869c55d91c7e6a5e414c6f21539df2d85116f1` (merge `27b5ad09` + E8d `d7869c55`) · live `https://hellopae.github.io/AVEGEE/version.json` = `d7869c55` (Actions success)

## 1 รีวิว diff — ผ่าน + แก้ 1 จุด
- watson-scan-dom.js: ขนาด 1.0x, z-index 6 < เมนู 25, pointer-events:none, เว้นยามา/การ์ด/จำเลย, ไม่มีที่ว่าง = ข้ามสแกน — ผ่าน
- nira-rig-walk/assets: 4 ภาค, cyberhell rightFacing, regenerate จากสคริปต์ — ผ่าน
- art.js drawStandee กลับ face คีย์ crew-nira / -work / -build-work (regex exact) · scene.js idle -motion.face · frontier.js ส่ง -1 — ผ่าน · cache id ใน importmap ครบ (watson-scan-dom, art, scene x2, frontier, nira-rig-walk, nira-rig-assets)
- ไม่มีโค้ดดีบักในเกม (มี console.log DBG เฉพาะสคริปต์หลักฐาน scripts/e8-watson.py)
- จุดที่ Toby ตั้งใจเปลี่ยนทิศ (room.js, escortFace, map-travel.js) — เหตุผลถูก (ทำตามกติกา face>0 = ขวา)
- **จุดที่ Toby ตกหล่น (Dale แก้ E8d):** `scene.js` ~บรรทัด 557 bossJusticeActors วาด `crew-nira` (นิราบนแท่นตัดสินบอสชายแดน + กรณีเป็นผู้คุม) ด้วย face=1 ตายตัว → หลัง flip จะหันขวาออกจากบอส (เดิมหันซ้ายหาบอส) ไม่อยู่ในรายการของ Toby → ส่ง -1 เฉพาะ art==='crew-nira' ให้หันเหมือนเดิม + bump cache id scene.js (e8d)
- dungeon-view / room / map-travel / cutscene DOM / ศึก (nira-combat) — ไม่มีจุดนิราหันผิดเพิ่ม

## 2 เทสต์เต็ม (หลัง merge + E8d, 1 รอบ)
`node --test --test-concurrency=6 tests/*.test.mjs` → **tests 2811 / pass 2797 / fail 14** · ชื่อ 14 ข้อตรงกับฐาน `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt` ทุกข้อ ไม่มีข้อตกใหม่

## 3 ตรวจในเกม (Chromium headless, local serve-nocache)
- ห้องสอบสวนโซน 4 กด "กานต์เปิดเบาะแส" ที่ 1366x768 และ 390x844: WATSON-03 ขนาดเดิม อยู่ด้านขวา/หลังเมนู ไม่ทับยามา/การ์ด/จำเลย ปุ่มเมนูยังกดได้ (pointer-events:none) · errors [] — ภาพ `Output/Review/2026-12-04-e8-merge/m-watson-{1366,390}-scan-*.png`
- นิรา: `e8-nira-facing.py` (art.js ของเกมจริง ตัดสินทิศจากหัว) 4 ภาค x (rig / v2) x stand/work/idle/walk x face +-1 → **WRONG: 0** · คลิปเดินในเมืองโซน 1 `m-nira-th.mp4` errors [] (ในคลิปนิราตัวเล็ก/บังต้นไม้ ตัดสินทิศด้วยตัวเลขเป็นหลัก)
- ไม่ได้ตรวจบน Pages จริงด้วยเบราว์เซอร์ (ตรวจ version.json ตรง SHA เท่านั้น)

## 4 push + ล้าง
- push `43ea72ec..d7869c55` main (ไม่ force) · Actions Deploy Pages success · version.json build = d7869c55
- ลบ worktree `.toby-worktrees/e8`, branch `toby/e8` local + remote แล้ว · ไม่แตะ worktree/clone ของ Codex

## Rollback
`git revert -m 1 27b5ad09` + revert `d7869c55` แล้ว push (หรือ reset main ไป `43ea72ec` ด้วยคำสั่งของคุณเป้) · เนื้อ toby/e8 ยังอยู่ใน history ที่ `5415df2f`
