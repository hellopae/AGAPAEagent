# ใบงาน Dale — merge รอบ 4: ภาพ FA11a/FA11b (บอสโซน 3) + แก้ฉากหลังขาวหนุมาน · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` main 0b908229 (รอบก่อนของ Dale) · เช็คว่าไม่มีใคร push เพิ่ม · ไฟล์ค้างใน checkout main ที่ไม่ใช่งานนี้ **อย่าแตะ** · เซิร์ฟเวอร์ 8942 ห้ามปิด · kill เฉพาะ pid ที่ตัวเองเปิด ห้าม pkill แบบกว้าง · ใน Bash ใช้ `command ls`

## ขั้นตอน
1. merge no-ff ตามลำดับ (ภาพ + docs/art-reviews เท่านั้น — ถ้า branch แตะ src/tests/manifest ให้หยุดรายงาน):
   - `codex/20261213T090617Z-c5eff156` FA11a เซอร์เบอรัสเฝ้าประตู เซอร์เบอรัสถูกสะกด โลกิ ยอร์มุงกันด์ (`foe:boss-{cerberus-gate,cerberus,loki,jormungandr}-west:*`)
   - `codex/20261213T092327Z-8e67fab5` FA11b บอสหลักปัจฉิม (`boss:west:{zone-boss,boss-frontier,boss-tester,hero-boss,leader-possessed}:*`)
   - `codex/20261213T093736Z-de9f593b` แก้ฉากหลังขาวหนุมาน — **แก้ไฟล์ที่ main มีอยู่แล้ว** `img/foe-combat-v1/boss-hanuman-th/{attack,heavy}.webp` (ตั้งใจทับ เฉพาะ alpha) — ตรวจว่าขนาด/grid เท่าเดิม
   - FA11 แตกจาก main ก่อน merge3 — อาจมีไฟล์ซ้ำ ใช้ของ main ถ้าเนื้อต่าง (ยกเว้นไฟล์หนุมาน 2 ไฟล์จาก branch แก้)
2. ลงทะเบียน `add-foe-combat.py --check` แล้วรันจริง · นับ record ก่อน/หลัง · record เดิมไม่หาย · ไฟล์หนุมานใหม่ต้องใช้ `?v=` ใหม่ (เบราว์เซอร์ไม่ค้างภาพเก่า)
   - เช็คว่าศึกจริงหยิบ key ตรงไหม: เซอร์เบอรัส 2 ร่าง (ระวังสับกับ `guard-cerberus-west`) โลกิ ยอร์มุงกันด์ — ไม่ตรงจดไว้ ไม่ต้องแก้เอง
3. เทสต์ชุดเต็มผ่าน (ปรับเทสต์นับ record ได้ ห้ามผ่อนเงื่อนไขอื่น)
4. ดูในเกม (8942, 1440×900): **หนุมาน attack + heavy บนฉากจริง ไม่มีก้อนขาว** (ถ่ายเฟรมเทียบ) · โลกิ group (สามเงา) · ยอร์มุงกันด์หรือเซอร์เบอรัส 1 ศึก · บอสโซนปัจฉิม 1 ศึก · หลักฐาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge4/` (เขียนให้เสร็จก่อนรายงาน)
5. push main · ไม่ลบ worktree · โน้ตไทย `Output/Dale/2026-12-13-fa-merge4.md`

## เกณฑ์รับงาน
1. 3 branch merge · manifest ครบ · record เดิมไม่หาย · หนุมานไฟล์ใหม่ขึ้นในเกม
2. เทสต์ผ่าน · 3. หลักฐานในเกม + รายการที่เห็นผิด · 4. push
