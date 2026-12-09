# ใบงาน Dale — วัด FPS จริง แล้วตัดสิน merge PF2 (เพดาน DPR พื้นชายแดน 1.5×)

## บริบท
- branch `codex/20261209T224551Z-dcdc585a` (`aed63c42`) · รายงาน `Output/Codex/runs/20261209T224551Z-dcdc585a/report.md`
- แยก canvas พื้นชายแดน (ลาน 4 โซน + ทาง 3 เส้น) ออกมา จำกัด DPR 1.5 → DPR 2 พื้น 3200×1800 → 2400×1350 · ตัวละคร/รั้ว/ข้อความยังเต็มความละเอียด
- ⚠️ Codex วัดแบบ software rendering ได้ **ช้าลง** (p50 ~170–183 → ~217 ms) เพราะมี 2 canvas — ต้องวัดบน GPU จริงก่อนตัดสิน
- ฐานวัดเดิม (ของคุณเอง `Output/Dale/2026-12-10-avegee-merge-perf-border34.md`): ชายแดน 3–4 DPR 2 ~15–20 FPS · ใช้วิธี/สคริปต์เดิมใน `Output/Review/2026-12-10-perf-border34/` · main `3f983a77` fail 0

## ขั้นตอน
1. วัด Chromium headed 1600×900 DPR 2 (และ DPR 1) ชายแดน 3–4 เดินต้น/เดินยาว/น้ำตก ก่อน (main) – หลัง (branch) สลับกัน ≥2 รอบ ตอนเครื่องเงียบ (load ต่ำ ไม่มี Codex/เทสต์รัน)
2. ตรวจด้วยตา: ยามา/รั้วคม, รั้วบังถูก, คลิกเดินไปจุดที่คลิก (ซูม 1.90/2.24), ลานประตูอย่างน้อย 1 โซน
3. **ตัดสิน:** p50 DPR 2 ดีขึ้นชัด (≥20%) และ DPR 1/เมือง/ศึกไม่แย่ลง → merge `--no-ff` "PF2:" + เทสต์เต็ม fail 0 + push + Pages SHA · ไม่ดีขึ้น → **ไม่ merge** รายงานตัวเลข + profile ว่าคอขวดอยู่ไหน (FIX LIST)
4. merge แล้วลบ worktree+branch ของ run นี้ · หลักฐานภาพไม่เข้า main (ย้ายไป `Output/Review/2026-12-10-pf2/`)
5. ถ้า merge: แพ็กแอป Electron ใหม่ (`scripts/package-electron-mac.py --template "…/AGAPAE Agent/Output/Review/2026-12-05-steam-offline"`) ไว้ที่ clone ของ Codex `output/AVEGEE-<sha>.app` แล้ว **ย้ายแอปเก่า `AVEGEE-721c87c8.app` ลงถังขยะ** (`/usr/bin/trash`)

## เกณฑ์รับงาน
ตาราง FPS ก่อน/หลัง · คำตัดสิน merge/ไม่ merge + เหตุผล · SHA + Pages · path แอป · build note `Output/Dale/2026-12-10-avegee-merge-pf2.md` · git status AGAPAE Agent สะอาด · ตอบ PASS หรือ FIX LIST
