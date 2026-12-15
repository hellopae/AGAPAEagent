# ใบงาน Astra F4-PF: วิเคราะห์ทำไมเกมยังกระตุกบนเครื่อง (local 127.0.0.1:8942)

วันที่ 15 ธ.ค. 2569 · ผู้สั่ง คุณเป้ ("Video v2 จะเห็นว่า เกมบน Local ก็ยัง กระตุกอยู่ครับ") · ผู้ทำ Astra (อ่านอย่างเดียว) · ผู้ตรวจ Claudy
repo `/Users/agapae/agapae-work/AVEGEE` main · คลิปคุณเป้ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-15-avegee-fb4/input/v2.mov` (21.7 วิ Brave บน MacBook)

## งาน
1. ดูคลิป (ถอดเฟรม ffmpeg ได้) บอกว่ากระตุกตอนไหน (เดินบนแผนที่? กล้องตาม? เปลี่ยนฉาก? โหลดภาพ?) พร้อมเวลาในคลิป
2. อ่านโค้ดเส้นทางที่เกี่ยว (game loop, town-map render, walk, camera, asset-preload, map-ambient/fx) และประวัติงาน perf ที่ทำไปแล้ว (`git log --grep -i "perf\|jank\|stutter\|fps"`, docs/handoffs) — ระบุสาเหตุที่เป็นไปได้เรียงตามน่าจะเป็น
3. เสนอแผนแก้เป็นขั้น พร้อมวิธีวัดผล (ตัวเลข frame time p95 / long tasks) ที่ Codex ทำซ้ำได้บนเครื่อง
## ส่งงาน
เขียนผลเป็นรายงาน markdown (ภาษาไทย) — สาเหตุ + หลักฐาน + แผนแก้ + เกณฑ์วัด · ห้ามแก้ไฟล์ใน repo
