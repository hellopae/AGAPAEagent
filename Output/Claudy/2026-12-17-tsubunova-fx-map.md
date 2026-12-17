# TsubuNova 72 effect → ท่าใน AVEGEE (Claudy แนะนำ 17 ธ.ค. 2569)

ภาพเลขกำกับ: `Output/Review/2026-12-17-tsubunova-fx/tsubunova-72-numbered.jpg` (ต้นฉบับ docs/media/combinations.png ของ repo HarukiExplorer/tsubunova)
License repo = MIT (ใช้ขายได้ ต้องใส่ข้อความ license ในเครดิต) · ยังต้องเช็กว่า zip `TsubuNova-Flipbooks.zip` ไม่มี license แยก
ลักษณะ: เรนเดอร์ 3D แสงเส้นเรือง ทรงกลม/วงเวท อยู่กับที่ (ไม่ใช่กระสุน/รอยฟัน) · 64 เฟรม/ชีต

## เหมาะ (ท่าที่ "เกิดตรงจุด" — ฮีล โล่ ผนึก ออร่า สายไซเบอร์)
| ท่าในเกม (key ใน battle-ultimate.js / ตัวละคร) | เลข |
|---|---|
| บุญ — บัวรักษา (Lotus Healing) | 1, 6 (ดอกบัวชมพู) |
| กุมารทอง kumanthong light/aegis + ท่าป้องกันทั่วไป | 3 (โล่หกเหลี่ยม) |
| ยามา Ice Seal (ท่าร่าย AN03) · overdueSeal · blueFlameClose (frost) | 10, 19 (ผลึกน้ำแข็ง) |
| ผนึก: sealPress · lockOn · systemRuling | 11, 22 (วงเวทบนพื้น) |
| กานต์ — สะกดจิต (Hypnosis) | 18, 68 (วงหมุนชมพู/ม่วง) |
| thor lightning/storm · faFuenSlash | 9 (ลูกโลกสายฟ้า) |
| โซน 4 ไซเบอร์: scanBeam · deleteRow | 43, 44 |
| revokeBolt void/grid · restoreBackup · karmaFracture | 45, 67 (ทรงกลมตาราง) |
| น้ำ: ryujin · jormungandr · tailTide · wrathTide | 38, 42 (โค้งน้ำ) |
| เงา/ราตรี: lupin · threeShadows · batStorm · lanternNight | 32 (เสี้ยวจันทร์ม่วง) |
| แสงศักดิ์สิทธิ์: lucifer wings · eirlin spears · palmFromThrone | 4, 62 (ทอง) |
| นอกศึก: เลเวลอัป/ได้บุญ/ปิดคดีได้คะแนนสูง | 56, 5 (ระเบิดทอง/พลุ) |
| นอกศึก: ประตูวาร์ป/ชายแดน | 7 (วังวนฟ้า) |
| โซน 3 ปัจฉิม (Valkyrie / ฉากเหนือ) | 8 (แสงเหนือ) |

## ไม่ควรใช้
- ท่ากายภาพ: blade/cleave/impact/rush/palm/pillars (ฟัน พุ่ง ทุบ เสา) — effect ทรงกลมไม่เข้ากับจังหวะฟัน ใช้ effect โค้ดเดิม
- ไฟ (23, 13, 46) — ลูกไฟแบบ 2 ทำด้วยโค้ดแล้ว ตรงสไตล์เกมกว่า
- โทน sci-fi จัด ๆ (17, 49, 65, 69) กับโซนไทย/บูรพา จะดูหลุดธีมนรกไทย

## แผนนำร่องที่เสนอ (Toby)
1. เช็ก license ของ zip flipbook → ใส่เครดิต MIT
2. ทดลอง 3 ท่า: บุญ (1) · กุมารทอง/ป้องกัน (3) · ยามา Ice Seal (10) — ย่อเฟรมเหลือ 256 px, webp, ย้อมสีให้เข้าธีม, เล่นแบบ additive ทับตัวละคร
3. ให้คุณเป้ดูในเกมก่อนขยาย (วัดขนาดไฟล์/เฟรมเรตด้วย)
