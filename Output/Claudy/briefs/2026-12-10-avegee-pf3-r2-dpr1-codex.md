# ใบงาน Codex — PF3 รอบ 2: DPR 1 ต้องกลับ 60 FPS (คง DPR 2 ที่ 30)

## บริบท
- ทำต่อจาก PF3 ของคุณเอง (worktree นี้ = `codex/20261209T234128Z-814d264c` `d10a7683`) · รายงานเดิม `Output/Codex/runs/20261209T234128Z-814d264c/report.md`
- Dale วัด GPU จริง (`Output/Dale/2026-12-10-avegee-merge-pf3-b9.md`, ข้อมูลดิบ `Output/Review/2026-12-10-pf3/`):
  - DPR 2 ชายแดน 3–4: main 15 → PF3 **30 FPS** ✅
  - **DPR 1: main 60 → PF3 30 FPS** ❌ (เดินต้น เดินยาว ทุกรอบ สะพาน 3/4 รอบ) · เมือง/ศึกไม่แย่ลง
  - profile DPR 1: JS เท่าเดิม แต่ native เพิ่ม 1.3→2.3 s และ `getImageData` 150→613 ms · สงสัยค่า compositor จากหลาย canvas (พื้น + base/weather + canvas เล็กต่อสไปรต์ ~25 ใบ)
- main ตอนนี้ `efa0a51b` (มี B9 แล้ว) → **merge main เข้า branch ก่อน** (ชน index.html ให้รวม ?v)

## งาน
1. DPR ≤ 1 (หรือเมื่อเพดานไม่ทำให้ลดอะไร): ใช้เส้นทาง canvas เดียวแบบ main เดิม — การแยกชั้นเปิดเฉพาะ DPR > 1
2. หาที่มา `getImageData` ที่เพิ่ม (อย่าเรียกต่อเฟรม/ต่อสไปรต์ — cache) · ลดจำนวน canvas เล็กต่อสไปรต์ถ้าเป็นไปได้
3. DPR 2 ต้องยัง ~30 FPS (ไม่ถอยกลับ) · ยามา/ตัวละคร/ข้อความคมเต็ม · รั้วบังถูก · คลิกพิกัดถูก
4. bump ?v + แท็ก ui.js ตรง import map

## เกณฑ์รับงาน
1. ตาราง profile DPR 1 และ 2 ก่อน/หลัง (canvas กี่ใบ, getImageData ต่อเฟรม)
2. เทสต์: DPR 1 ใช้ canvas เดียว · DPR 2 แยกชั้น · เทสต์เต็ม fail 0
3. หลักฐานภาพไม่ commit เข้า git
