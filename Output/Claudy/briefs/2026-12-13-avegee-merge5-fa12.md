# ใบงาน Dale — merge รอบ 5: ภาพ FA12a–d (ปีศาจ อสูร วิญญาณ โซน 4 ไซเบอร์) · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` main ab7a53c2 (รอบก่อนของ Dale) · เช็คว่าไม่มีใคร push เพิ่ม · ไฟล์ค้างใน checkout main ที่ไม่ใช่งานนี้ **อย่าแตะ** · เซิร์ฟเวอร์ 8942 ห้ามปิด · kill เฉพาะ pid ที่ตัวเองเปิด ห้าม pkill แบบกว้าง · ใน Bash ใช้ `command ls`

## ขั้นตอน (เหมือน merge4)
1. merge no-ff ตามลำดับ (ภาพ + docs/art-reviews เท่านั้น — แตะ src/tests/manifest ให้หยุดรายงาน):
   - `codex/20261213T100432Z-58551a41` FA12a บอต บั๊ก หนอน ไซเบอร์ + `mob-bot` `mob-bug` ระหว่างทาง
   - `codex/20261213T102010Z-fdbac58a` FA12b อสูรโล่ หอก ค้อน
   - `codex/20261213T103437Z-58bce579` FA12c วิญญาณไซเบอร์ 4 (worker executive officer woman)
   - `codex/20261213T104601Z-17565f97` FA12d วิญญาณไซเบอร์ 4 (clerk girl business elder-woman)
   - ไฟล์ซ้ำกับ main ที่เนื้อต่าง → ใช้ของ main
2. `add-foe-combat.py --check` แล้วรันจริง · record ก่อน/หลัง · record เดิมไม่หาย (KO เดิมของบอต บั๊ก หนอน อสูร 3 ตัวถูกแทนด้วยแบบหลายเฟรม = ตามแผน) · ตรวจว่า `mob-bot`/`mob-bug` ระหว่างทางถูกหยิบในศึกจริงด้วย key ตรง (เดิมไม่มี KO เลย)
3. เทสต์ชุดเต็มผ่าน (ปรับเทสต์นับ record ได้ · ถ้า N2 sprite-bleed ตก ใช้ `scripts/art/clean-combat-atlas-bleed.py` dry-run ก่อน แล้วรายงานรายการที่แก้)
4. ดูในเกม (8942, 1440×900): บอตหรือบั๊กไซเบอร์ 1 ศึก (หอนอยู่กับที่ + ko) · อสูรหอก heavy · วิญญาณไซเบอร์ 1 ตัว (ยอมจำนนก่อนจอผล) · บอต/บั๊กระหว่างทาง 1 ศึกถ้าเปิดได้ · หลักฐาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge5/` (เขียนให้เสร็จก่อนรายงาน)
5. push main · ไม่ลบ worktree · โน้ตไทย `Output/Dale/2026-12-13-fa-merge5.md`

## เกณฑ์รับงาน
1. 4 branch merge · manifest ครบ · record เดิมไม่หาย · 2. เทสต์ผ่าน · 3. หลักฐานในเกม + รายการที่เห็นผิด · 4. push
