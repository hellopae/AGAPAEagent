# ใบงาน Dale — วัด + merge PF3 รอบ 2

- branch `codex/20261210T044725Z-7c1f66fc` (`276ff646`) = PF3 (`d10a7683`) + main `efa0a51b` + แก้ DPR ≤1 กลับ canvas เดียว · รายงาน `Output/Codex/runs/20261210T044725Z-7c1f66fc/report.md`
- รอบก่อน (`Output/Dale/2026-12-10-avegee-merge-pf3-b9.md`): DPR 2 15→30 ✅ · DPR 1 60→30 ❌ · ใช้สคริปต์เดิม `Output/Review/2026-12-10-pf3/`
- main ตอนนี้ `b607b78e` (มี SL1) → merge main เข้า/รวม ?v
- ⚠️ Codex SL2 กำลังรัน → วัดสลับ main/branch หลายรอบ ใช้รอบ load ใกล้กัน **ห้าม pkill chromium ที่ไม่ใช่ของคุณ** (SL2 อาจใช้อยู่)

## เกณฑ์ merge
DPR 2 ชายแดน 3–4 ดีขึ้น ≥20% (เป้า ~30) **และ** DPR 1 ชายแดน ~60 เท่า main **และ** เมืองโซน 1/ศึกโซน 4 ไม่แย่ลง · ตรวจตา: ยามาคมเท่า main (ครอป DPR 2), รั้วบังถูก, คลิกเดินถูก (ซูม 1.90/2.24), ลานประตู 1 โซน

## ถ้าผ่าน
merge `--no-ff` "PF3:" · เทสต์เต็ม fail 0 · push · Pages SHA · ลบ worktree+branch PF3 (`814d264c`), PF3r2 (`7c1f66fc`), PF2 (`dcdc585a`) · แพ็กแอป Electron ใหม่ (`--template "…/AGAPAE Agent/Output/Review/2026-12-05-steam-offline"`) → clone Codex `output/AVEGEE-<sha>.app` แล้ว `/usr/bin/trash` `AVEGEE-721c87c8.app`

## ไม่ผ่าน
ไม่ merge · ตาราง FPS + คอขวด · FIX LIST

build note `Output/Dale/2026-12-10-avegee-merge-pf3r2.md` · git status สะอาด · ตอบ PASS/FIX LIST + ตาราง FPS
