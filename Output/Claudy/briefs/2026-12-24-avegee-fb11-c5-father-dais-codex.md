# ใบงาน Codex FB11-C5: พ่อซาโตริเป็น SD + แท่นตัดสินโซน 2 ไม่มีหลังคา — **รอ Codex reset** (ทำก่อน C4)

ใช้ ImageGen · ฐาน = HEAD ของ town-center ตอนเริ่ม · วาดอย่างเดียว ไม่แก้โค้ด · ห้าม merge/push

## ชุด 1 — พ่อซาโตริ (คุณเป้ 24 ธ.ค.: "ปรับเป็น SD ครับ") — ทำได้เมื่อ reset
เขียนทับชื่อเดิม 1254×1254 พื้นโปร่งใส
| ไฟล์ | ท่า |
|---|---|
| `img/z2-events/soul-satori-father-asia.webp` | ทั้งตัว ท่าปกติ |
| `img/z2-events/soul-satori-father-asia-profile.webp` | ครึ่งตัว |
| `img/soul-poses/soul-satori-father-asia-cry-v1.webp` | ร้องไห้ |
| `img/soul-poses/soul-satori-father-asia-scared-v1.webp` | ตกใจ |
- สัดส่วน: รวมหมวก+หางวิญญาณไม่เกิน 3 หัว (หัว = คางถึงยอดผม ไม่รวมหมวก วัดวิธีเดียวกับ C3 ที่ได้ 2.59)
- แบบ: พ่อใน `img/z2-events/cut-satori-farewell-asia.webp` (C3) · ลายเส้น/สัดส่วนเทียบ `img/z3-events/soul-prophecy-client-west.webp`, `img/z4-events/soul-archivist-cyber.webp`
- คงชุดม่วงลายทอง หมวกขุนนาง เข็มขัดหยก หนวดเครา ผิววิญญาณฟ้าซีด

## ชุด 2 — แท่นตัดสินโซน 2 บนแผนที่ — **ทำเมื่อคุณเป้ตอบตกลงเท่านั้น**
`img/theme-v4/town-judgment-asia-v3.webp` → ไฟล์ใหม่ `town-judgment-asia-v4.webp` (1536×1024 โปร่งใส · เก็บ v3 ไว้ย้อนกลับ)
- เอาศาลาหลังคาเขียว เสาแดง และผนังหลังออก เหลือฐานหิน ราวหิน บันได พรม บัลลังก์ · บัลลังก์ทองลายมังกรแบบใน `cut-wukong-arrives-asia.webp`
- ฐาน ราว บันได บัลลังก์ อยู่ px เดิม (โครงเดินใน `src/town-dais-geometry.js` ยึดตามนี้) · ส่วนที่หลังคาเคยบังต้องวาดราวหลังให้ครบ
- โค้ดหลังวาด (Claude): เปลี่ยนพาธใน `src/zone-skin.js` ถอดจุดชนเสา 2 ต้น ([390,480,475,535] [1065,480,1140,535]) เช็คเงา `src/town-shade.js` ตำแหน่งตัวละครในฉากคุย และ Trailer V9 ช็อตที่เห็นแท่นโซน 2

## เกณฑ์รับงาน
จดสัดส่วนหัวต่อตัวเป็น px ใน NOTES · ขอบโปร่งใสสะอาด · แผ่นเทียบก่อน/หลัง + `NOTES.md` ที่ `output/coordination/<วันที่>-fb11-c5/` · commit เฉพาะภาพในตาราง
