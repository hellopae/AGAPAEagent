# ใบงาน Codex W2 — ลงทะเบียน idle/cast รอบ 2 (AN07–AN13) เข้าเกม · 17 ธ.ค. 2569

สคริปต์คิวจะเติมรายการ worktree ของ AN07–AN13 ไว้ท้ายใบงานนี้ (สำเนาใน Output/Codex/runs/) — ไฟล์ภาพอยู่ใน worktree เหล่านั้น ไม่อยู่ใน main
1. คัดลอกภาพ + docs/art-reviews ของแต่ละ AN ที่ README ไม่ได้ระบุว่าไม่ผ่าน เข้ามาใน worktree นี้ (path เดิม)
2. ลงทะเบียนใน `img/combat-animation-v1/manifest.json` ตามรูปแบบ idle/cast ที่มีอยู่ (ดู entry เช่น `crew:th:dam:idle`) และต่อโค้ดเลือกท่าให้ใช้ idle ตอนยืนรอ / cast ตอนใช้สกิลที่ตรง (รายงาน Astra หัวข้อ 11 และ P2) — ตัวที่ยังไม่มี idle ต้องทำงานเหมือนเดิม
3. ตรวจในเบราว์เซอร์จริงอย่างน้อย 1 ตัวต่อ AN: ยืนรอขยับ วนลูปไม่กระตุก เฟรม 0 ไม่กระโดดจากท่าโจมตี · ท่าร่ายเล่นตอนใช้สกิล
4. เทสต์ใหม่: ทุก entry ใหม่ไฟล์มีจริง grid/เซลล์ถูก · เทสต์เต็ม fail 0
5. หลักฐาน `output/coordination/2026-12-17-w2/` + `docs/handoffs/2026-12-17-w2.md` · งบ ≤ 25 นาที · ไม่ merge ไม่ push
รายงาน Astra: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-17-avegee-pose-survey-astra-report.md`
