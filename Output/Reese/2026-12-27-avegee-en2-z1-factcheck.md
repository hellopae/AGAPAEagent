# Fact-check: AVEGEE EN2 โซน 1 (590 ข้อความ · ผู้แปล Rae) — 27 ธ.ค. 2569

ผล: **FIX LIST** (19 ข้อ) · ตรวจรอบเดียว
ไฟล์แก้แบบเครื่องอ่าน: `2026-12-27-avegee-en2-z1-fixes.json`

อ่านครบทั้ง `z1-review.md` · เทียบ glossary 3 ไฟล์ ตารางคำสะกด EN1 และอังกฤษที่มีในโค้ดแล้ว (`story-en.js`, `z1-wanthong.js` บรรทัด 55–164 จาก worktree en1)

## FIX LIST (เรียงตามความสำคัญ)

| # | id | เกณฑ์ | ปัญหา | แก้ |
|---|---|---|---|---|
| 1 | 997c7991 | 2 | ตก "ขึ้นเอง" จุดจับผิดอ่อนลง | come up on their own every month |
| 2 | bd956974 | 1 | ปฏิเสธกลายเป็นยอมรับ | I never intended to run |
| 3 | d22bef93 | 1 | เรียกยมบาทน้อยว่า Lord Yama (ชื่อของพญายม) | My lord |
| 4 | 08a3fdec | 2,3 | พระกลายเป็น gentlemen | venerable monks |
| 5 | 01ff9a49 | 1 | ความหมายเพี้ยน (ทำไมได้ขึ้นไป) | why I had to be called back |
| 6 | 8cf7ade9 | 2 | some ten years ชนกับ over ten years | over ten years |
| 7 | 22877098 | 2 | medicine / medication เหตุการณ์เดียวกัน | medication |
| 8 | 5c3158d1 | 2 | writ / warrant หมายเดียวกัน | warrant |
| 9 | d3a84b1d | 2 | penance / punishment | punishment |
| 10 | 7d1c317c | 2 | camp / shelter | shelter's rice |
| 11 | 56948d1f | 1 | หลักแสน ตกหน่วยบาท | of baht |
| 12 | 71777fee | 1 | อ่านเป็นนับเลขไม่ได้ | เรียบเรียงใหม่ |
| 13 | d4fddf5f | 5 | I already told seven times | I've already reported it |
| 14 | 04946268 | 5 | sent home all three | all three times |
| 15 | a251eb3c | 5 | ลายมือสลับเลข | handwriting behind the swapped numbers |
| 16 | a3a9d643 | 5 | ประโยคสะดุด | เรียบเรียงใหม่ |
| 17 | 84ca33d9 | 5 | babbles three places | fumbles out |
| 18 | a760b6fc | 1,5 | says that much | That is all Lord Yama says |
| 19 | 1a779c0b | 5 | .. | ... |

## ต้องแก้ในโค้ดด้วย (`src/z1-wanthong.js`)
ข้อ 3 และ 8 มาจากอังกฤษเดิมในโค้ด (บรรทัด 80 `writ`, 126 `Lord Yama`) ซึ่งเป็นสตริงรวมทั้งหน้า แก้ใน JSON อย่างเดียวอาจไม่ขึ้นจอ
บรรทัด 113 และ 136 ก็เรียกยมบาทน้อยว่า `Lord Yama` เหมือนกัน (อยู่นอกชุด 590 · เสนอ 113 = "your judgment"/"Little Yama's judgment", 136 = "My lord")

## จุดที่ให้ดูพิเศษ
| จุด | ผล |
|---|---|
| นานนับสิบปี | a22b6ccd "for decades" คงไว้ (คดีเดียวกันไทยใช้ "หลายสิบปี") · c9d0f672 "over ten years" ผ่าน · 8cf7ade9 แก้ (ข้อ 6) |
| พระราชาคณะ = High-Ranking Abbot / senior monk | ผ่าน เป็นสมณศักดิ์ที่พระมหากษัตริย์พระราชทาน |
| parajika | ผ่าน เสพเมถุนเป็นปาราชิกข้อแรก ขาดจากความเป็นพระทันที |
| Eldest Yama | ผ่าน ตรงกับ story-en.js |
| Grudge Shade | ผ่าน คำตั้งใหม่ ใช้สม่ำเสมอ |
| วันทองเลือกไม่ได้ (7a8e6a46) | ผ่าน ตรงกับเรื่องขุนช้างขุนแผนที่พระพันวษาให้เลือกแล้วเลือกไม่ได้ |
| ม.๕ / ม.๓ / ป.๖ = Grade 11 / 9 / 6 | ผ่าน |

แหล่งอ้างอิง (ดูจากผลค้นแบบย่อ ไม่ได้เปิดอ่านเต็ม)
- https://www.silpa-mag.com/history/article_153098
- https://www.thaipost.net/hi-light/826636/
- https://en.wikipedia.org/wiki/Khun_Chang_Khun_Phaen

## ยืนยันไม่ได้
- "นายพลชาย" เป็นชื่อคน (General Chai) หรือ นายพลผู้ชาย
- 9598dc0a "ทางบ้าน ... คนเดียว" หมายถึงใคร
- e6a455bf "ข้าวนึ่ง" ข้าวสวยนึ่งหรือข้าวเหนียว
- ความยาวข้อความในช่อง UI และการตรงกับไฟล์เสียงอังกฤษ ไม่ได้ตรวจ
- ไม่ได้เทียบฝั่งไทยของตารางกับซอร์สทุกไฟล์
