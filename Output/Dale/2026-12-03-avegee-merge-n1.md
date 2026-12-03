# Dale — AVEGEE merge N1 + Codex C9/C10/C13/C15 (3 ธ.ค. 2569)

ฐาน main `3540c5f7` · สถานะ: กำลังทำ (ไฟล์นี้อัปเดตเป็นระยะ)

## ความคืบหน้า
- [x] 1 รีวิว diff N1 (ผ่าน — ดูด้านล่าง)
- [x] 2 รีวิวภาพ Codex (ผ่าน)
- [x] 3 merge ทีละ branch (local branch `dale/n1-merge`, ยังไม่ push)
- [x] 4 เทสต์เต็ม: tests 2775 · pass 2761 · fail 14 (ชุดเดียวกับฐาน ไม่มีข้อใหม่)
- [ ] 5 เล่นเกม headless
- [ ] 6 push + Pages
- [ ] 7-8 ล้าง branch

## รีวิว N1 (ข้อ 1)
- `walk.js`: footholds จำกัดรัศมี 180 หน่วยรอบสะพาน (th ใช้รางของ asia B–E ด้วย) ทุกเส้นยังตรวจ `clearLine` บนพื้นจริง ทะลุกำแพงไม่ได้ · wall-slide ใน `stepTo` เบี่ยงสูงสุด 75 องศาเฉพาะ `isNarrowSpot` ที่ลานกว้างหมุนได้แค่ 0.35 rad · import `town-bridge-rails.js` มีใน importmap
- `dungeon-navigation.js`: ไถขอบเฉพาะเมื่อสองแกนเดิมไม่ขยับ ไม่เปลี่ยนเส้นทางปกติ
- `town-shade.js` + `town-shadow-ground*.js`: `shadowFloorFor` ใช้มาสก์สีพื้น + พื้นเดิน เฉพาะโซน th · ไม่มีภาพถูกแก้
- `frontier-layout-*` 3 ไฟล์: เปลี่ยนเฉพาะบรรทัดมาสก์/corridor · `scripts/build-border-walkmask-n1.py --check` exit 0 (RLE ตรงกับ PNG ต้นทาง)
- cache id: ทุกโมดูลที่แก้ bump ครบ ทั้ง 2 ที่ใน importmap (`walk.js?v=k1d` ใช้ key เดียว, `town-shade` 2 key) · ไม่มี console.log/debugger ใน src
- deploy allowlist (`.github/workflows`): คัดลอกเฉพาะ index.html, src, img, audio → `scripts/`, `art-src/`, `docs/`, `tests/` ไม่ขึ้นเว็บ
- เทสต์เก่า 6 ไฟล์ที่ปรับ: ปรับเฉพาะพิกัด/ขนาดที่ตามพื้นใหม่ ไม่ลบ assertion ที่ยังใช้ได้; `b34` ข้อ baked trees ตัดเพราะพิกัดอ้างอิงเก่าไม่ตรงพื้นใหม่ (ตรงเหตุผลที่ Claudy รับ)
## รีวิวภาพ Codex (ข้อ 2)
ทุกไฟล์ใหม่เป็น VP8L lossless · ใหญ่สุด `nira-th.webp` 2.0 MB, `boss-tester-v2.webp` 1.6 MB (เดิม 1.5 MB) ไม่มีไฟล์ผิดปกติ · C15 ไม่แตะ `crew-nira-walk-v2.webp` และไม่แตะ `src/` (ไม่มี M ใน img ยกเว้น manifest ของ C9) · `docs/art-reviews/` ไม่ขึ้นเว็บ · ไฟล์ rig ใหม่ใน `img/nira-rig-v1/th/` ขึ้นเว็บแต่ยังไม่มีใครเรียก (~4.5 MB)
## C9 cache id
manifest fetch query `?v=night-v1-p9-ko-c-fb3t2` ใน `src/combat-sprites.js`, `src/ui.js`, `src/battle-fx.js` → `...-c9` · bump โมดูลทั้งสามใน importmap (ui.js มี script tag + importmap = 2 ที่, combat-sprites/battle-fx 2 key ละ) ด้วย `scripts/bump-cache-id.py c9` · commit `e041659e`
