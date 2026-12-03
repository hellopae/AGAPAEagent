# ใบงาน Codex — C16 ท่าเดินนิรา 8 เฟรมก้าวสลับ ชุดภาคอื่น (บูรพา · ปัจฉิม · นรกเครือข่าย) · 3 ธ.ค. 2569
**รอบนี้:** งบไม่เกิน 40 นาที · ImageGen ไม่เกิน 10 ครั้ง (ประมาณภาคละ 3)
Repo: AVEGEE (worktree ของ run นี้) · ห้ามแก้ `src/` และ `tests/` · ห้าม push หรือ merge เอง

## ขั้นแรก
ถ้า HEAD ยังไม่มี C15: `git merge-base --is-ancestor f8b7d5897de5b1971efdeed4da1668421c034e33 HEAD || git merge --no-ff f8b7d5897de5b1971efdeed4da1668421c034e33`

## บริบท
คุณเป้ดู C15 (`docs/art-reviews/2026-12-03-nira-rig/walk-v3-compare.gif` ชุดสุวรรณภูมิ) แล้ว 3 ธ.ค.: "ดูโอเคครับ ทำต่อได้เลย" → ทำแบบเดียวกันกับอีก 3 ภาค
ชีตเดินภาคอื่นตอนนี้เป็นท่ายกเข่า 4 เฟรมเหมือน v2 เดิม: `img/Asia/crew-nira-asia-walk-v2.webp`, `img/West/crew-nira-west-walk-v2.webp`, `img/CyberHell/crew-nira-cyberhell-walk-v2.webp` (พิกัดใน `src/crew-walk-assets.js` `asia:nira` / `west:nira` / `cyberhell:nira`)

## สิ่งที่ต้องทำ (ทีละภาค: asia → west → cyberhell · commit หลังจบแต่ละภาค)
1. วาดท่าเดิน 8 เฟรมแบบ C15 (contact → down → passing → up ทั้งสองขา · ขาสลับชัด ไม่ยกเข่าสูง · ชายผ้า/เสื้อแกว่งตามขา) ด้วยวิธีเดียวกับ C15: ขา/ชายผ้าวาดใหม่ ประกอบกับหัว ช่วงบน และของในมือจากชีต v2 ของภาคนั้น · หน้าตา ชุด สี เส้น ขนาด ตรงชุดเดิมของภาคนั้น · เท้าแตะพื้นระดับเดียวกับท่ายืน
2. ชีตใหม่ `img/<Region>/crew-nira-<region>-walk-v3.webp` (ห้ามทับ v2) · RGBA lossless · เซลล์/จุดยึดสม่ำเสมอแบบ C15 · ตารางพิกัดใน README
3. ริก book-hybrid ต่อภาค (หัวร่วม + ข้อต่อคอแบบ C12/C15, ลำตัวตรงชีต v3 ทุกพิกเซล, ยืนใช้หัวรายเฟรม) → `img/nira-rig-v1/<region>/nira-<region>-hybrid.*` · ขยาย `scripts/art/rig-nira-hybrid.py` ให้เลือกภาคได้ (`--region`) โดยผลของ th ไม่เปลี่ยน (SHA-256 ตรงเดิม)
4. ถ้าทำไม่ครบใน 40 นาที: commit ภาคที่เสร็จ และบอกใน README ว่าค้างภาคไหน

## ส่งงาน
หัวข้อ C16 ใน `docs/art-reviews/2026-12-03-nira-rig/README.md` + ต่อภาค `walk-v3-compare-<region>.gif` (v2 | v3 | ริก เดินบนพื้นเลื่อน แบบ C15) และ `walk-v3-frames-<region>.jpg` · commit บน branch ของ run นี้

## เกณฑ์รับงาน
1. ทุกภาคที่ส่ง: ก้าวสลับซ้ายขวาชัด 8 เฟรมวนลื่น
2. หน้าตา/ชุด/สี/ขนาดตรงชุดเดิมของภาค · เท้าระดับเดียวกับท่ายืน · ไม่มีตัวอักษร
3. ริก hybrid: ลำตัวตรงชีต v3 ทุกพิกเซล · หัวต่อคอเนียน ผมไม่ขาด · ผล th เดิมไม่เปลี่ยน
4. ชีต v2 ทุกภาคไม่ถูกแก้ · `src/` `tests/` ไม่ถูกแก้ · Spine JSON + atlas เปิดได้ (spine-core)
