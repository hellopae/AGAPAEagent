# ใบงาน Codex FB11-C4: ปรับ cutscene โซน 3–4 ที่ตัวคนสูงให้เป็น SD — เริ่ม 26 ธ.ค. 2569

คุณเป้ 24 ธ.ค. 2569: "ปรับเป็น SD ด้วยครับ รอ Codex reset ก่อนได้ครับ" (แทนคำตัดสิน 15 ธ.ค. ที่ให้คง cutscene เดิม)
คุณเป้แจ้ง reset แล้ว 26 ธ.ค. · ใช้ ImageGen · รันละ 4–5 ภาพ (แบ่งเป็นชุดตามตาราง) · ฐาน = AVEGEE main `5e5de883` · branch ของ run ห้าม merge/push · วาดอย่างเดียว ไม่แก้โค้ด · wrapper เป็นคน commit

## สัดส่วน
- ยามา นิรา: ทั้งตัว 2.5–3 หัว · ผู้ใหญ่ (HOME-67 ลูแปง อาร์คอน เหลียนกัง คนงาน): 2.6–3.5 หัว (ห้ามต่ำกว่า 2.6) หัวโต ตัวเตี้ย มือเท้าเล็ก · อาร์คอนกับอาคุระสูงกว่าคนอื่นได้ แต่หัวต้องโตตามสัดส่วน
- แบบตัวละคร: นิรา `img/West/crew-nira-west.webp`, `img/CyberHell/crew-nira-cyberhell.webp` · ยามา `img/talk/yama-cyberhell-normal.webp` และยามาชุดปัจฉิมในภาพเดิม · HOME-67 `img/talk/home67-west-normal.webp` · อาร์คอน `img/talk/archon-cyberhell-normal.webp` · ลูแปง `img/z4-events/char-lupin.webp` · เหลียนกัง `img/summon/battle-liangang.webp` · WATSON-03 `img/z4-events/guard-watson03.webp`
- ลายเส้น: เหมือน `img/z4-events/cut-reveal-name.webp` และ `cut-z4-arrive.webp`

## ภาพ (1672×941 .webp เขียนทับชื่อเดิม) — คงฉาก แสง ท่าทาง ของในมือ และเรื่องเดิม
| ชุด | ไฟล์ | หมายเหตุ |
|---|---|---|
| A1 | `z3-events/cut-home67-pier-west` | นิรา HOME-67 |
| A1 | `z4-events/cut-home67-harbor-gift` | นิรา HOME-67 |
| A1 | `z4-events/cut-lupin-catch` | นิรา ลูแปง HOME-67 |
| A1 | `z4-events/cut-z4-archon-home67-reveal` | อาร์คอน HOME-67 |
| A2 | `z4-events/cut-frontier-boss-to-dais-cyberhell-bound` | **ยามาในภาพเดิมเป็นผู้ใหญ่ตัวสูง นิราเป็นคนธรรมดา ผิดตัว** → ยามาเด็กผิวแดงเข้มกอดหนังสือ นิราผิวม่วงมีเขา ชุดไซเบอร์ · เชือกมัดม้าคงเดิม |
| A2 | `z4-events/cut-frontier-boss-punished-cyberhell` | ผิดตัวเหมือนกัน |
| A2 | `z4-events/cut-frontier-boss-released-cyberhell` | ผิดตัวเหมือนกัน |
| A2 | `z4-events/cut-wat-assist` | ผิดตัวเหมือนกัน · WATSON-03 คงเดิม |
| B | `z4-events/cut-z34-arrive` | เฉพาะ HOME-67 |
| B | `z4-events/cut-col-s10-lucifer-eye-reward` | HOME-67 (ลูซิเฟอร์คงเดิม) |
| B | `z4-events/cut-ending-coda` | HOME-67 WATSON-03 |
| B | `z4-events/cut-asia-liangang-akura-return` | เหลียนกัง อาคุระ |
| B | `z4-events/cut-asia-lucifer-eye-release` | ทั้ง 4 ตัว |

ก่อนวาด A2 อ่านข้อความของฉากใน `src/z4d-trojan.js` / `src/z4c-raw.js` ว่าใครอยู่ในฉาก ใส่ให้ตรง
ไม่วาด: `cut-z4-archon-phantom-command`, `cut-z4-home67-unknown-source` (โค้ดไม่ได้ใช้)

## เกณฑ์รับงาน
วัดหัวต่อตัวเป็น px ทุกตัวจดใน NOTES · หน้าตา/ชุดตรงแบบ · ไม่มีตัวอักษรอ่านได้ · มือและนิ้วถูกต้อง · แผ่นเทียบก่อน/หลัง + `NOTES.md` ที่ `output/coordination/<วันที่>-fb11-c4/` · commit เฉพาะภาพในตาราง

## เพิ่ม 26 ธ.ค. 2569
- แท่นตัดสินทุกฉาก = ลานโล่ง **ไม่มีหลังคา/ศาลา** · ยามา on-model กับ `img/hero-yama.webp` เด็กเรียบร้อยกอดหนังสือแนบอก ไม่ยิ้มกว้าง
- ทุกคนที่อยู่ในภาพเดิมต้องอยู่ครบ จำนวนเท่าเดิม หันทิศเดิม
- คัดลอกภาพเดิมไว้ที่ `output/coordination/2026-12-26-fb11-c4-<ชุด>/before/` ก่อนเขียนทับ · งบ ImageGen ≤ 3 ครั้งต่อภาพ
