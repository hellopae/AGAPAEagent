# AVEGEE · PF3 วัด FPS แล้ว **ไม่ merge (FIX LIST)** · B9 **merge แล้ว PASS**

Live: https://hellopae.github.io/AVEGEE/ · main ใหม่ `efa0a51b` (จาก `3f983a77`) · Pages `version.json` = `efa0a51b` (Deploy Pages success)
repo ที่ใช้: `/Users/agapae/agapae-work/AVEGEE` (clone ใน home)

## 1. PF3 (`codex/20261209T234128Z-814d264c` @ `d10a7683`) — ไม่ merge
เกณฑ์: p50 DPR 2 ดีขึ้น >=20% (เป้า >=30 FPS) **และ** ที่อื่นไม่แย่ลง
- DPR 2 ชายแดน 3-4: **ผ่าน** 15 -> 30 FPS ทุกฉาก (ซ้ำ 4 รอบ)
- DPR 1 ชายแดน 3-4: **ไม่ผ่าน** main 60 FPS -> PF3 30 FPS (เดินช่วงต้น/เดินยาว ทุกรอบ, สะพาน 3 จาก 4 รอบ) = แย่ลงครึ่งหนึ่ง
- ตรวจตา/คลิกซูม/ลานประตู/แพ็กแอป/ลบ PF2: ไม่ทำ (ไม่ merge) · ภาพครอปยามาของ Codex (compare-behind-viaduct-dpr2.png) ดูแล้วคมเท่าเดิม แต่ยังไม่ได้ตรวจเองบนแอป

### ตาราง (Chromium for Testing 1243 headed, 1600x900, Retina; p50 ms / FPS)
เครื่องไม่เงียบ: Codex SL1 รันเทสต์ตลอด (load 5-12, ช่วงหนึ่งพุ่ง 112 → ทิ้งรอบนั้น) + Brave + uTorrent จึงตัวเลข main DPR 2 ต่ำกว่ารอบ PF2 (20 FPS) · เทียบแบบสลับ main/PF3 ในช่วง load ใกล้กัน
| ฉาก | DPR | main FPS (q1/q2) | PF3 FPS (q1/q2) |
|---|---|---|---|
| เดินช่วงต้น | 2 | 15.1 / 15.1 (r1,r2: 15.0/15.2) | 29.9 / 30.1 (r1,r2: 30.0/20.2*) |
| เดินยาว 12 วิ | 2 | 15.3 / 15.2 (r2: 19.8) | 29.9 / 30.1 (r1,r2: 29.9/29.5) |
| น้ำตก/สะพาน | 2 | 15.1 / 15.2 (r2: 19.8) | 30.2 / 30.6 (r1,r2: 29.9/29.9) |
| เดินช่วงต้น | 1 | 59.5 / 59.9 | 30.0 / 30.8 |
| เดินยาว | 1 | 58.5 / 59.9 | 29.9 / 30.3 |
| สะพาน | 1 | 57.8 / 59.9 | 30.3 / 58.5 |
| เมืองโซน 1 | 1 | 59.9 | 59.9 (ไม่แย่ลง) |
| ศึกโซน 4 | 1 | 59.9 | 60.2 (ไม่แย่ลง) |
(*รอบที่ load สูงสุด) เมือง/ศึก วัดรอบเดียวที่ DPR 1 · เมือง/ศึก DPR 2 ไม่ได้วัด (PF3 ไม่แตะ) · ข้อมูลดิบ+สคริปต์: `Output/Review/2026-12-10-pf3/` (`run-q.log` = รอบที่เงียบสุด)

### คอขวด DPR 1 ของ PF3 (จาก --profile)
JS main-thread เท่ากับ main (render ~1.7 s ทั้งคู่) แต่ `(program)`/native สูงขึ้น 1.3 s -> 2.3 s และ `getImageData` 150 -> 613 ms ในเดินช่วงต้น · สัญญาณคือค่าใช้จ่ายฝั่ง compositor/raster จากการแตกเป็นหลาย canvas (ground 1984x1284 + base/weather + canvas เล็กต่อสไปรต์ ~25 ใบ + `place()` ตั้ง style/transform ซ้ำ) ที่ DPR 1 ซึ่งเดิมเบาอยู่แล้ว ทำให้เฟรมเลย 16.7 ms ไป 33 ms (vsync ครึ่ง)

## FIX LIST (PF3 -> Codex/Claudy)
1. DPR 1 ชายแดนต้องกลับ 60 FPS: ถ้า dpr <= 1 ใช้เส้นทางเดิม (canvas เดียว) หรือรวมชั้นเหลือน้อยลง ไม่สร้าง canvas ต่อสไปรต์ · หาที่มาของ `getImageData` ที่เพิ่มขึ้น
2. คง DPR 2 = 30 FPS (ผ่านแล้ว) · หลังแก้วัดซ้ำทั้ง DPR 1 และ 2
3. branch/worktree PF3 และ PF2 เก็บไว้ (`.codex-worktrees/20261209T234128Z-814d264c`, `...224551Z-dcdc585a`) · PF2 ลบได้เมื่อ PF3 (หรือรุ่นแก้) merge
4. ทางเลือกให้คุณเป้ตัดสิน: merge PF3 ตามที่เป็นเพื่อให้ DPR 2 ลื่น 30 FPS ยอมให้ DPR 1 เหลือ 30 FPS — ผมไม่ merge เองเพราะเกณฑ์ใบงานข้อ "ที่อื่นไม่แย่ลง" ไม่ผ่าน

## 2. B9 (`3e509ce7`) — PASS, merge แล้ว
- `--no-ff` "B9: merge Codex 20261209T235941Z-25679f17 (...)" · diff 5 ไฟล์ (index.html ?v `-b9` x3 ตรง import map, final-event.js, i18n.js, ui.js, tests/b9-final-team-hint.test.mjs) · ไม่มีหลักฐานภาพเข้า main
- เทสต์เต็มหลัง merge: **2901 pass, fail 0** · push `efa0a51b` · Pages Deploy success
- ตรวจจริงบน URL จริง (มือถือ 390x844 DPR 2): boot ไม่มี pageerror, `needsFinalTeamHint` โหลดได้, `final.teamHint.line` = "ไปหานิราเพื่อจัดทีมได้สูงสุด 6 คน" · ภาพ dialog ของ Codex (team-hint-th.png) ดูแล้ว: หัว "ทีมยังไม่ครบ" ปุ่ม "รับทราบ" แล้วเปิดเตรียมตัวสู้ต่อ
- ลบแล้ว: worktree+branch B9 และอ้างอิงเก่า `20261005T002509Z-e0a65816` (มีไฟล์แก้ค้าง 3 ไฟล์ = ร่าง B9 แบบเก่า ที่มีปุ่ม "สู้เลย/ไปหานิรา" ต่างจากสเปกใหม่ — เก็บ patch ไว้ที่ `Output/Dale/2026-12-10-old-b9-draft-e0a65816.patch` เผื่ออยากหยิบข้อความ)

## แอป Electron
PF3 ไม่ merge -> ไม่แพ็กใหม่ · แอปเดิม `/Users/agapae/Documents/Work PAE/Claude/AVEGEE/output/AVEGEE-721c87c8.app` ยังอยู่ ไม่ย้ายลงถัง

## วิธีทวนผล (QA)
- B9: เปิด https://hellopae.github.io/AVEGEE/ เข้าศึกสุดท้าย โซน 4 ทีม <6 และมีคนว่าง -> ก่อน "เตรียมตัวสู้" ต้องมีหน้าต่าง "ทีมยังไม่ครบ" -> กด "รับทราบ" -> เปิดเตรียมตัวสู้ · ทีมครบ 6 หรือไม่มีคนว่าง -> ไม่ขึ้น
- PF3: `cd Output/Review/2026-12-10-pf3 && BASE=http://127.0.0.1:<port>/index.html python3 -I measure.py <phase> <1|2> --border-only` (เสิร์ฟด้วย `scripts/serve-nocache.py <port>` จาก root repo/worktree)

## ย้อนกลับ B9
`cd /Users/agapae/agapae-work/AVEGEE && git revert -m 1 efa0a51b && git push origin main` (แท็ก ?v ย้อนไปพร้อมกัน) · ถ้าต้องการ branch คืน: `git branch codex/20261209T235941Z-25679f17 3e509ce7`
