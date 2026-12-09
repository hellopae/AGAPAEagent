# ตรวจ 3 worktree ค้าง เทียบกับเกมปัจจุบัน (อ่านอย่างเดียว) · 10 ธ.ค. 2569

main AVEGEE ณ `3f983a77` · ไม่ลบ ไม่ commit ใน worktree ไม่แตะ PF2

## ข้อ 1 · `20261005T002509Z-e0a65816` (final-event.js / i18n.js / ui.js, 39 บรรทัด) — ลบได้
- diff ค้าง = ใบงาน B9 (คุณเป้อนุมัติ 5 ต.ค., `briefs/2026-10-05-avegee-b9-team-hint.md`): เตือน "ทีมยังไม่ครบ" ก่อนสู้หัวหน้า/บอส ถ้าทีม <6 และยังมีคนว่าง + บรรทัด "ไปหานิรา" หลัง cutscene กองหนุน. ไม่เคยเข้า main (`git grep needsFinalTeamHint` ว่าง)
- main เขียนใหม่ทางอื่น: `openFinalPreparation()` (ui.js:2091) ขึ้นหน้าต่าง "เตรียมตัวสู้" **ทุกครั้ง**ก่อนศึกสุดท้าย มีปุ่ม "ไปหานิราจัดทีม" / พ่อค้า / ศาลาน้ำชา + "สู้เลย" (i18n `final.prep.*`) — เจตนา B9 ได้ครบ ต่างแค่ไม่มีเงื่อนไข "ทีมไม่ครบ" และไม่มีข้อความเตือนเฉพาะ
- ที่ยังขาดจริงมีอย่างเดียว: บรรทัดสั้น "ไปหานิราเพื่อจัดทีมได้สูงสุด 6 คน" หลัง cutscene กองหนุน (เล็กมาก ถ้าคุณเป้อยากได้ค่อยเปิดใบงานใหม่บน main ปัจจุบัน — โค้ดใน worktree อิงฐาน 4e0810d เก่า merge ตรงไม่ได้)

## ข้อ 2 · `20261016T070325Z-154c9763` (fx-hypno-circle.webp + output/m3) — ลบได้
- เกมใช้วงสะกดจิต `img/fx/fx-hypno-circle.webp` (battle-fx.js:435, ท่า hypno ของกานต์) — ไฟล์ใน main คนละภาพกับใน worktree (md5 ต่าง)
- worktree = วงเวทหกเหลี่ยมสไตล์สากล · main = วงลายบัวไทยสีชมพู (เข้าธีมไทยกว่า) · แผ่นเทียบ `Output/Review/2026-12-10-wt-check/hypno-circle-shield-compare.png`
- ไฟล์ staged อื่นอีก 28 ไฟล์ (fx อื่น 21 ไฟล์) md5 ตรง main ทุกตัว · `icon-defend-shield.png` = ภาพเดียวกับ `.webp` ใน main (เทียบแล้วเหมือน) · output/m3/ = สคริปต์/contact sheet ของรอบวาด ไม่ใช่ของที่เกมใช้

## ข้อ 5 · `20261114T194019Z-c61833a9` (z2-ground-sharpen v8, 3 ไฟล์) — ลบได้
- พื้นโซน 2 ใน main = `ZONE2_GROUND_SET = 'v8'` (zone-skin.js:121-122) ติดตั้งจาก `docs/art-reviews/2026-11-15-z2-ground-sharpen/v8-exact` ของ worktree นี้เอง (img/map-zone2/v8/manifest.json ระบุ source) — งานที่ดีที่สุดเข้า main ไปแล้ว (commit 14a6c271)
- 3 ไฟล์ค้าง = `v8/manifest.json`, `verification.json` (ตัด field nativeSize) + `v8/r2-c4.webp` (1.7 MB, ตัวใน HEAD เป็นไฟล์ว่าง 0 byte) = เศษ chunk บีบอัดจากรอบ [failed] ไม่ใช่ภาพที่คมกว่า
- วัดความคม (Laplacian variance, chunk r2-c4): ค้าง 2400 · v8-exact 2408 · main 2442 (ครอปจุดแย่สุด 2770 / 2776 / 2785) · ครอปเทียบ `Output/Review/2026-12-10-wt-check/z2-ground-r2c4-compare.png` — ค้างไม่คมกว่า มีจุดใบไม้แดงมุมซ้ายล่างเบลอกว่าด้วยซ้ำ
- chunk อื่นใน `v8/` ที่ต่างจาก v8-exact 9 ตัว ก็คมไม่เกิน v8-exact (เช็คครบ)

## สถานะ
อ่านอย่างเดียว ไม่แก้ worktree · ไฟล์ที่เพิ่ม: build note นี้ + 2 แผ่นเทียบใน `Output/Review/2026-12-10-wt-check/`
