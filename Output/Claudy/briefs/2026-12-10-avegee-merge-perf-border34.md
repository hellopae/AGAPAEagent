# ใบงาน Dale · รีวิว + merge PF1/PF2/FX1/ZM1 (Codex) + วัด FPS จริง → push

**ผู้ทำ:** Dale · **วันที่:** 10 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` (main หลัง merge BT1-3/UI1)
branch `codex/20261209T183517Z-7c981f27` HEAD `58942cc5` (รวมรอบ 1 `263dae54`) · worktree `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261209T183517Z-7c981f27`
ใบงาน `Output/Claudy/briefs/2026-12-09-avegee-perf-border34-codex.md` · รายงาน `Output/Codex/runs/20261209T183517Z-7c981f27/report.md` + `<worktree>/output/review/2026-12-09-perf-border34/report.md`
ห้ามแตะ Codex run ที่กำลังรัน (FN1) · พอร์ต 8942 ห้ามปิด

## สิ่งที่ Codex ทำและยังไม่ได้ยืนยัน
- ลดการปรับขนาดภาพพื้น/อาคารซ้ำระหว่างเลื่อนกล้อง (`art, frontier, route-scenery, scene, terrain-detail`) · ตัววาดซอฟต์แวร์ p50 ชายแดน 3–4 DPR 1: 65.7 → 16.8 ms
- **Codex เปิด Chromium จริงไม่ได้ (sandbox) → FPS ในเกมจริงยังไม่ยืนยัน** ← หน้าที่หลักของรอบนี้
- FX1 หิมะ/ฝนกระจายทั้งกล้อง ผสมตามตำแหน่งยามา · ZM1 เส้นทาง 1.90×/2.24× ลานประตู 1.25×/1.55×

## ขั้นตอน
1. merge main ล่าสุดเข้า branch ก่อน (หรือ merge แล้วแก้ชน) — `index.html` `?v=` ชนกับ BT/UI ได้ → **รวม suffix ทั้งสองฝั่ง** และแท็ก `<script>` entry ต้องตรง import map
2. รีวิว diff: ภาพพื้นไม่เบลอ/ไม่หาย (`mapDprCap` เดิม) · cache ที่เพิ่มถูกล้างเมื่อขนาดจอ/ซูมเปลี่ยน · ไม่มีโค้ดดีบัก · ไม่เอา log เทสต์ก้อนใหญ่เข้า main (ย้ายหลักฐานไป `AGAPAE Agent/Output/Review/2026-12-10-perf-border34/`)
3. **วัด FPS จริง** Chromium headed 1600×900 ที่ DPR 2 และ DPR 1: main ก่อน merge vs หลัง merge · ชายแดน 3–4 เดินยาว 20 วิ (ช่วงสะพาน/น้ำตก) · ศึกโซน 4 · เมืองโซน 1 เดิน · บันทึก p50/p95 frame time + จำนวนเฟรม >50 ms และ >100 ms · ถ้าแพ็ก Electron ได้ (`scripts/package-electron-mac.py <sha>`) วัดชายแดน 3–4 ในแอปอีกรอบ
4. ตรวจด้วยตา: ชายแดน 3–4 ไม่มีเส้นแบ่งเอฟเฟกต์กลางจอ · ซูม 2 ระยะใกล้ยามาขึ้นทุกแผนที่ชายแดน พื้นไม่แตก
5. เทสต์: ไม่มีข้อตกใหม่เทียบ 13 ข้อเดิม (`Output/Claudy/briefs/2026-12-10-avegee-t1-red-tests-codex.md`) — เครื่องช้า ใช้ไฟล์ที่ diff แตะ + ไฟล์ import map/cache ถ้าชุดเต็มเกิน 40 นาที
6. merge `--no-ff` ขึ้นต้น `PF1/FX1/ZM1:` · push ตาม `docs/git-push-protocol.md` · Pages ตรง SHA
7. ถ้าเป็นไปได้ แพ็กแอป Electron ใหม่จาก SHA ที่ push ไว้ที่ Codex clone `output/AVEGEE-<sha>.app` ให้คุณเป้ลอง (บอก path)

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. ตาราง FPS ก่อน/หลัง (Chromium จริง) · 2. FX1/ZM1 ผ่านด้วยตา + ภาพ · 3. เทสต์ไม่มีข้อตกใหม่ · 4. push + Pages ตรง SHA · 5. path แอป Electron ใหม่ (ถ้าแพ็กได้)
บันทึกผล `Output/Dale/2026-12-10-avegee-merge-perf-border34.md`
