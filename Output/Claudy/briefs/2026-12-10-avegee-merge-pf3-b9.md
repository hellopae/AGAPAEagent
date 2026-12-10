# ใบงาน Dale — วัด+merge PF3 แล้ว merge B9 (ทีละอัน)

## บริบท
- main `3f983a77` fail 0 · วิธีวัด FPS เดิม: `Output/Dale/2026-12-10-avegee-merge-pf2.md` + สคริปต์ใน `Output/Review/2026-12-10-pf2/`
- ⚠️ ระหว่างนี้ Codex SL1 (ศาลาน้ำชา) อาจรันเทสต์อยู่ → วัดแบบสลับ main/branch หลายรอบ ดู load แล้วใช้รอบที่เงียบที่สุด

## 1. PF3 — `codex/20261209T234128Z-814d264c` (`d10a7683`) · รายงาน `Output/Codex/runs/20261209T234128Z-814d264c/report.md`
- แยกชั้นชายแดน: ตัวละคร+ข้อความ DPR เต็ม · รั้ว/สะพาน/เสา ≤1.5 · FX ≤1 · cache ชั้นนิ่ง
- คุณเป้ตัดสิน: รั้วลด 1.5 ได้ · **ยามา/ตัวละคร/ข้อความต้องคมเท่าเดิม**
- วัด GPU จริง DPR 2 ชายแดน 3–4 (เดินต้น/เดินยาว/น้ำตก) + DPR 1 + เมืองโซน 1 + ศึกโซน 4
- **merge เมื่อ:** p50 DPR 2 ดีขึ้น ≥20% (เป้า ≥30 FPS) และที่อื่นไม่แย่ลง · ตรวจตา: ยามาคมเท่า main (ครอปเทียบ), รั้วบังถูก, คลิกเดินถูกที่ซูม 1.90/2.24, ลานประตูอย่างน้อย 1 โซน
- ไม่ผ่าน → ไม่ merge รายงานตัวเลข+คอขวด แล้วไปข้อ 2 ต่อ

## 2. B9 — `codex/20261209T235941Z-25679f17` (`3e509ce7`) · รายงานใน run folder
- หน้าต่าง "ทีมยังไม่ครบ / ไปหานิราเพื่อจัดทีมได้สูงสุด 6 คน / รับทราบ" ก่อนหน้า "เตรียมตัวสู้" — ขึ้นเฉพาะทีม <6 และมีคนว่าง · ดูภาพของ Codex ใน worktree `output/Toby/2026-12-10-b9/`
- merge แล้วลบ worktree อ้างอิงเก่า `/Users/agapae/agapae-work/.codex-worktrees/20261005T002509Z-e0a65816` + branch (คุณเป้ตกลง: ลบหลัง B9 เข้าเกม)

## ทั่วไป
- merge `--no-ff` ข้อความขึ้นต้น "PF3:" / "B9:" · รวม ?v สองฝั่ง แท็ก ui.js ตรง import map · หลักฐานภาพไม่เข้า main
- เทสต์เต็มหลัง merge ครบ fail 0 · push · Pages SHA
- ลบ worktree+branch ของ run ที่ merge แล้ว · ถ้า PF3 merge แล้ว ลบ PF2 (`20261209T224551Z-dcdc585a`) ด้วย เพราะถูกแทน
- ถ้า PF3 merge: แพ็กแอป Electron ใหม่ (`--template "…/AGAPAE Agent/Output/Review/2026-12-05-steam-offline"`) ไว้ clone Codex `output/AVEGEE-<sha>.app` แล้ว `/usr/bin/trash` แอปเก่า `AVEGEE-721c87c8.app`
- build note `Output/Dale/2026-12-10-avegee-merge-pf3-b9.md` + revert · git status AGAPAE Agent สะอาด · ตอบ PASS/FIX LIST + ตาราง FPS
