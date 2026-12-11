# ใบงาน Codex — TJ2: ศาลโทรจัน-9 แบบ cutscene (บอสชายแดนโซน 4) — วาด 3 ภาพ + ต่อเข้าเกม

## บริบท
- คุณเป้ 11 ธ.ค. 2569: "ม้าไม้ต้องโดนลงทัณฑ์ด้วย ถ้ายังไม่มี วาด cutscene เพิ่ม" · **อนุมัติทัณฑ์: ลานตรากตรำ (`lan`) ความแรง 2**
- ตอนนี้: บอสชายแดนโซน 1–3 ใช้ระบบ arena (`boss-justice.js` `arenaDocket` / `ARENA_STORIES` / `reconcileArenaDocket`) = ตัดสินบนแท่น คำตอบล็อกโดยกระจก แล้ว "พาไปแท่น / ลงทัณฑ์ / ปล่อยกลับ" เป็น cutscene ไม่มีการเดินบนแผนที่
  โทรจัน-9 (`zone:'cyberhell'`, sp `boss-frontier-cyberhell`) ยังใช้ศาลสนามแบบเก่า (phase `escort`/`return` เดินบนแผนที่ด้วยภาพยืนเลื่อน)
- **บท (ผ่าน Reese แล้ว ใช้ตามคำ ห้ามแต่งเพิ่ม)**: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Rae/2026-12-11-avegee-trojan9-court.md`
  ส่วน 2 = `CYBER_TRIAL` · ส่วน 3 = 3 ฉาก ไทย/อังกฤษ · ส่วน 4 = คำบรรยายภาพ · ส่วน 5 = จุดต่อโค้ด
- แบบอย่างที่ต้องทำตามทุกจุด = โซน 3 วาลดริก: `src/z3c-frontier.js` (`Z3_FRONTIER_ART`, ฉาก `frontier-west-boss-*`, `WEST_TRIAL`) + การใช้ใน `boss-justice.js`, `boss-court-view.js`, `game.js`

## งานวาด (ImageGen ในตัว) — 3 ภาพ
- `img/z4-events/cut-frontier-boss-to-dais-cyberhell.webp`, `...-punished-cyberhell.webp`, `...-released-cyberhell.webp` · 1672×941 · `.webp`
- เนื้อหาภาพตามส่วน 4 ของบท **ทุกข้อ** (ภาพ 1/2/3)
- **สไตล์** (ลายเส้น แสง โทน) ตาม `img/z4-events/cut-wat-assist.webp`
- **หน้าตาโทรจัน-9 ตาม `img/CyberHell/boss-frontier-cyberhell.webp` เท่านั้น**: ม้าไม้สีน้ำตาล ไม่มีเขา แผงคอสายเคเบิล ลายวงจรเรืองม่วงแดง ตาสีอำพัน ล้อไม้ซี่ใหญ่ ฝาท้องเป็นทางลาด — ม้าม่วงมีเขาในภาพ assist **ห้ามใช้**
- ทาน = ผู้คุมทัณฑ์ หน้าตาตาม `img/CyberHell/crew-taan-cyberhell.webp` · ยามา/นิรา/HOME-67/WATSON-03 ตามภาพ assist และภาพตัวละครในเกม
- ภาพ 2: หินในท้องม้า ทานกลิ้งหินขึ้นทางลาด ขอบลานมีกองหินรอขน (ไม่มีประตูหลังในภาพนี้) · ภาพ 3: หนุนล้อด้วยหิน**ก้อนเดียว**

## งานโค้ด
1. ข้อความ: เพิ่ม `CYBER_TRIAL` (ส่วน 2) และ 3 ฉาก `frontier-cyberhell-boss-to-dais/punished/released` (ส่วน 3) ในไฟล์โซน 4 ที่เหมาะ (เช่น `z4d-trojan.js` หรือไฟล์ใหม่ `z4j-court.js`) + ผูกภาพแบบ `Z3_FRONTIER_ART`
2. `boss-justice.js`: `ARENA_STORIES.cyberhell` · `arenaDocket` รับ `cyberhell` · `bossJusticeAnswer` ใช้ `CYBER_TRIAL` · สถานีที่ล็อก = `lan` ความแรง 2 (เหมือนกลไกโซน 2/3 — ถ้าไม่มีลานตรากตรำในเมือง ใช้ทางสร้างชั่วคราวเดิมของ `queueBossJustice`)
3. `boss-court-view.js` ~31 และจุดอื่นที่เลือก trial ตามโซน → รวม `cyberhell`
4. ป้ายระดับความแรง 2 ต้องตรงกับคำที่ UI ใช้อยู่ (บทเขียน "ระดับเบา" — ถ้า UI เรียกระดับ 2 ต่างจากนี้ ใช้คำของ UI ในป้าย และ**แจ้งในรายงาน** ไม่แก้บท)
5. **เซฟเก่า**: คดีโทรจัน-9 ที่เปิดไว้แล้วแบบเก่า (ไม่มี `arena`) ต้องเดินต่อทางเดิมจนจบ ห้ามค้าง · คดีที่ปิดแล้วห้ามเปิดซ้ำ
6. หลังฉาก released: พฤติกรรมเดิมของโซน 4 ต้องอยู่ครบ — ศาลาบันทึก (N10-1) เปิดได้หลังศาลจบ (`game.js` ~3476–3480) · บอสโซน 4 retire ตามเดิม
7. preload ภาพ 3 ใบระดับ background · bump `?v` + แท็ก `ui.js` ตาม OPS1
8. เทสต์ใหม่ `tests/tj2-trojan9-court.test.mjs`: ชนะโทรจัน-9 → docket `arena` → แท่น → คำตอบล็อก lan/2 → ฉาก punished+released ตามลำดับ ไม่มี phase escort/return · เซฟเก่าแบบไม่ arena เดินจบได้ · N10-1 เปิดได้หลัง released · โซน 1–3 พฤติกรรมเดิม · เทสต์เต็ม fail 0

## ข้อห้าม
- ห้ามแก้บทของ Rae (ยกเว้นพิมพ์ผิดชัดเจน — แจ้งในรายงาน) · ห้ามแตะศาลโซน 1–3 · ห้ามแก้สมดุลการต่อสู้/ศึกโทรจัน-9
- ห้ามแตะไฟล์ของ TW1/TW2 (ท่าเดินคนงาน/ปีศาจ) · ไม่ commit ภาพหลักฐานลง repo (ไว้ `output/coordination/2026-12-11-tj2/`)

## เกณฑ์รับงาน
1. 3 ภาพตรงส่วน 4 ของบท ม้าหน้าตาตามภาพในเกม (น้ำตาล ไม่มีเขา ตาอำพัน)
2. ในเกม: ชนะโทรจัน-9 → ตัดสินบนแท่น (บท `CYBER_TRIAL`) → 3 cutscene ไม่มีการเดินบนแผนที่
3. เซฟเก่าไม่ค้าง · N10-1 ไม่พัง · โซน 1–3 เหมือนเดิม
4. เทสต์ใหม่ + เทสต์เต็ม fail 0 · ภาพหลักฐาน 3 cutscene + หน้าศาลใน `output/coordination/2026-12-11-tj2/`
