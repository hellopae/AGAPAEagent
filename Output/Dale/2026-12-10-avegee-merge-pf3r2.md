# AVEGEE · PF3 รอบ 2 — PASS, merge แล้ว

Live: https://hellopae.github.io/AVEGEE/ · main ใหม่ `d880fce5` (จาก `b607b78e`) · Pages `version.json` = `d880fce5` (Deploy Pages success)
repo: `/Users/agapae/agapae-work/AVEGEE` · แอป Electron: `/Users/agapae/Documents/Work PAE/Claude/AVEGEE/output/AVEGEE-d880fce5.app`

## ผลวัด FPS (Chromium for Testing headed, 1600x900, p50; ชายแดน 3-4 เดินช่วงต้น / เดินยาว / สะพาน)
สลับ main/PF3 รอบ load ใกล้กัน 2 รอบ (q1, q2) · main = worktree `b607b78e`, PF3 = ต้นไม้ที่ merge main แล้ว

| DPR | ฉาก | main q1/q2 | PF3r2 q1/q2 |
|---|---|---|---|
| 2 | เดินช่วงต้น | 15.0 / 15.0 | 29.9 / 29.9 |
| 2 | เดินยาว | 15.0 / 15.1 | 29.9 / 29.9 |
| 2 | สะพาน | 15.0 / 15.0 | 30.4 / 30.2 |
| 1 | เดินช่วงต้น | 59.9 / 59.9 | 59.9 / 59.5 |
| 1 | เดินยาว | 59.9 / 59.9 | 59.9 / 59.9 |
| 1 | สะพาน | 59.5 / 59.5 | 59.9 / 59.5 |
| 1 | เมืองโซน 1 | 59.9 / 59.9 | 59.9 / 59.9 (2 รอบ) |
| 1 | ศึกโซน 4 | 60.2 / 59.9 | 59.9 / 60.2 (2 รอบ) |

DPR 2 ดีขึ้น 100% (15 -> 30) · DPR 1 เท่า main · เมือง/ศึกไม่แย่ลง · เกณฑ์ merge ผ่านครบ
เมือง/ศึก DPR 2 ไม่ได้วัด (PF3 ไม่แตะ)

## ตรวจตา (DPR 2 และ 1, main เทียบ PF3 พิกเซลต่อพิกเซล)
- ยามา: ครอปเดินช่วงต้น + ซูม 2.24 คมเท่า main (`Output/Review/2026-12-10-pf3r2/shots/cmp-yama-dpr2-*.png`, ซ้าย main ขวา PF3)
- รั้วบัง/ต้นไม้/ราวสะพาน: ลำดับการบังเหมือน main (`cmp-fence-dpr2.png`) · diff เฉลี่ยต่ำ (ต่างเฉพาะหิมะ/ไฟที่ขยับ)
- คลิกเดิน ซูม 1.90 และ 2.24 (DPR 1 และ 2): ยามาไปถึงจุดที่คลิกคลาดไม่เกิน 0.0002 หน่วยเส้นทาง เท่า main
- ลานประตูโซน 1 (makeFrontierWalk zone th): ภาพ DPR 1 และ 2 เหมือน main (diff 0.00)
- pageerror: 0 ทุกรอบ

## Merge
- `git merge --no-ff` ชนเฉพาะ index.html (แท็ก ui.js) → ใช้แท็กของ main (`...-b9-sl1-20261210-fn1-t1-handbook`) + ต่อท้าย `-pf3-r2` ทั้งใน import map และ script src (ตรงกัน)
- เทสต์เต็มหลัง merge: **2910 pass, fail 0** (`node --test tests/*.test.mjs`)
- diff 13 ไฟล์ ไม่มีภาพหลักฐานเข้า main · push `d880fce5`
- ตรวจบน URL จริง: มือถือ 390x844 DPR 2 และเดสก์ท็อป 1600x900 DPR 2 โหลดได้ ไม่มี pageerror · แท็ก ui.js ตรงรุ่นใหม่ · ชายแดน 3-4 DPR 2 แยกหลายชั้น canvas ตามที่ออกแบบ

## ล้างงาน
- ลบ worktree + branch (local + origin) PF3 `814d264c`, PF3r2 `7c1f66fc`, PF2 `dcdc585a` และ worktree วัดชั่วคราว · ไม่แตะ worktree SL2 `20261210T052425Z-b8a8f69f` (Codex ใช้อยู่)
- แพ็ก Electron ใหม่ `AVEGEE-d880fce5.app` (macOS x64, template steam-offline) เปิดได้ ไม่ crash 10 วินาที · ย้าย `AVEGEE-721c87c8.app` ลงถัง

## วิธีทวนผล (QA)
- ชายแดน 3-4 บนจอ Retina/DPR 2: ควรลื่นขึ้นชัดเจน (30 FPS) ยามาคมเท่าเดิม · จอ DPR 1 ยังลื่น 60
- สคริปต์: `cd Output/Review/2026-12-10-pf3r2 && ./run-r2.sh q1` (ต้องเสิร์ฟ main ที่พอร์ต 8831 และ PF3 ที่ 8832 ด้วย `scripts/serve-nocache.py`) · `visual.py <main|pf3> <port> <dpr>`

## ย้อนกลับ
`cd /Users/agapae/agapae-work/AVEGEE && git revert -m 1 d880fce5 && git push origin main` (แท็ก ?v ย้อนไปพร้อมกัน) · branch เก่าถูกลบแล้ว กู้ได้จาก `git branch codex/20261210T044725Z-7c1f66fc 276ff646` (SHA ยังอยู่ใน history ที่ merge)
