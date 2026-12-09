# AVEGEE · merge PF1/FX1/ZM1 (Codex 20261209T183517Z-7c981f27) + วัด FPS จริง

**ผล: PASS (มีข้อสังเกตสำคัญเรื่อง FPS ที่ DPR 2)** · push main `721c87c8` (merge `--no-ff`, ฐาน `e27cd778`) · Pages `version.json` = `721c87c8` ยืนยันแล้ว
Live: https://hellopae.github.io/AVEGEE/ · แอป Electron: `/Users/agapae/Documents/Work PAE/Claude/AVEGEE/output/AVEGEE-721c87c8.app` (macOS x64, Electron 45.6.1)

## Merge
- ชนที่ `index.html` 2 จุด (import map + แท็ก `<script ui.js>`) -> รวม suffix สองฝั่ง `...dec10-ko-hover-v2-pf-border34-r2` ทั้งสองจุดตรงกัน
- หลักฐานของ Codex (4.5 MB: cpuprofile, log เทสต์) ไม่เข้า main -> ย้ายเฉพาะที่จำเป็นไป `Output/Review/2026-12-10-perf-border34/codex-run/`
- ลบ worktree + branch `codex/20261209T183517Z-7c981f27` (local + remote) · ไม่แตะ run FN1 `20261209T190532Z-55ad6632` · พอร์ต 8942 ยังอยู่

## รีวิว diff
- cache พื้นชายแดน/ลานประตู (`drawRouteTerrain`) key = ขนาดแผนที่ + DPR -> ล้างอัตโนมัติเมื่อจอ/ซูมเปลี่ยน, ใช้ `LossWeakMap` ล้างเมื่อ GPU reset, เพดาน 16M พิกเซล, ทยอยสร้าง 1 ไทล์/เฟรม, `mapDprCap` เดิม
- cache อาคารเมือง (`drawBuildingRaster`) ล้างตามโซน (`registerGpuCache`), เก็บเมื่อเห็นขนาดซ้ำ 2 ครั้ง
- ไม่มี console/debugger/โค้ดดีบัก · FX1 ใช้ `frontierWeatherWeights(trailProgress)` ตามตำแหน่งยามา · ZM1 ซูมเส้นทาง 1.90/2.24, ลานประตู 1.25/1.55

## FPS จริง (Chromium for Testing 1243 headed, 1600x900, `?mapdpr=`, เครื่อง MacBookPro16,1 16 logical CPU)
สคริปต์: `Output/Review/2026-12-10-perf-border34/measure-chromium-dale.py` (ดัดแปลง measure.py ของ Codex: ผ่านหน้า "รับทราบ" ตอนเริ่มเกม, เดินยาวด้วยคลิกต่อเนื่อง, โหมด `--border-only`) · ข้อมูลดิบ `chromium-headed-fps-summary.json` · โหลดเครื่องระหว่างรัน `load-during-runs.txt`

**ข้อจำกัดที่ต้องรู้:** เครื่องแชร์กับ Codex FN1 (เทสต์ชุดเต็ม + headless chromium) ทำให้ load average 5–27 ตลอด ผลที่เชื่อถือได้คือรอบที่ load 3–5 (q1/q2) · รอบแรกที่ load 26 ถูกทิ้ง

### ชายแดน 3–4 DPR 2 (รอบเงียบสุด q1 / q2, สลับ before-after-before-after)
| ฉาก | p50 ms ก่อน (q1/q2) | p50 ms หลัง (q1/q2) | FPS ก่อน | FPS หลัง | >50 ms ก่อน→หลัง (q1) | >100 ms ก่อน→หลัง (q1) |
|---|---|---|---|---|---|---|
| เดินช่วงต้น (4 วิ) | 64.9 / 65.8 | 51.5 / 66.2 | 15.4 / 15.2 | 19.4 / 15.1 | 48 → 48 | 4 → 3 |
| เดินยาว (12 วิ) | 50.7 / 50.8 | 50.3 / 51.0 | 19.7 / 19.7 | 19.9 / 19.6 | 141 → 137 | 2 → 4 |
| น้ำตก/สะพาน | 50.6 / 65.6 | 50.4 / 65.5 | 19.8 / 15.2 | 19.8 / 15.3 | 40 → 37 | 0 → 0 |
(p95 ก่อน/หลังใกล้กัน 67–68 ms ยกเว้นช่วงต้นที่มีเฟรมโหลดไทล์/ภาพครั้งแรก 100–150 ms)

**อ่านผล:** ที่ DPR 2 ก่อนกับหลังไม่ต่างกันอย่างมีนัยสำคัญ ทั้งคู่ 15–20 FPS (ค่าเป็นขั้นของ vsync 16.7 ms x3-4) · CPU profile (`--profile`, DPR 2, หลัง merge): main thread ว่าง (idle) ~85% ของเวลา, `drawImage` self แค่ ~60–500 ms ต่อ 7–12 วิ -> **คอขวดคือ GPU/compositor ฝั่ง backing 3200x1800 (DPR 2) ไม่ใช่ JS** การลดงาน resample ฝั่ง JS ของ PF1 จึงไม่เห็นผลบนเครื่องนี้ (รอบ load 5 ครั้งแรก r1 หลัง 20 vs ก่อน 12 FPS แต่ทำซ้ำไม่ได้ในรอบเงียบ q1/q2 -> ถือเป็น noise)
ตัวเลือกถ้าต้องให้ DPR 2 ลื่นจริง: ลดเพดาน DPR ของชั้นแผนที่ชายแดน (เช่น `mapDprCap` 1.5) — Codex ห้ามแตะรอบนี้ ต้องให้ Claudy/คุณเป้ตัดสินเรื่องความคมกับ FPS

### อื่น ๆ
| ฉาก | DPR | ผล (Chromium จริง) |
|---|---|---|
| ชายแดน 3–4 ทุกฉาก | 1 | p50 ~33 ms (30 FPS) ทั้งก่อนและหลัง ภายใต้ load ~10 (ก่อน 2 รอบ: p95 35–50, หลัง: p95 35–66) -> ไม่ต่าง ไม่แย่ลง |
| ศึกโซน 4 | 2 | ก่อน 59.9 FPS (p95 18.5) · หลัง 59.9 FPS (p95 18.5) · >100 ms = 0 |
| เมืองโซน 1 เดิน 7 วิ | 2 | ก่อน 59.5 FPS (p95 34, >100 ms: 1) · หลัง 58.5 FPS (p95 102 ภายใต้ load 26, >100 ms: 12) -> ไม่มีรอบเงียบที่เทียบ town คู่ จึงสรุปได้แค่ "ไม่เห็นว่าแย่ลง" |
| probe ก่อนแก้ DPR 1 (main, เครื่องเงียบ) | 1 | town 59.9, border 57.8, bridge 57.8, battle 59.9 FPS |

## ตรวจด้วยตา (Chromium DPR 1, ภาพใน `Output/Review/2026-12-10-perf-border34/r*-p*-{far,near}-dpr1.png`)
- ชายแดน 3–4 ที่ 12% / 45% / 85%: หิมะ+หมอก+ฝนกระจายทั้งจอ ไม่มีเส้นแบ่งเอฟเฟกต์กลางจอ พื้นคม ไม่แตก ไม่มีรอยต่อไทล์
- ซูมใกล้ (2.24): ยามาขึ้นกลางจอ ทั้งชายแดน 1–2, 2–3, 3–4 พื้นไม่แตก
- ลานประตู 4 โซน (ZM1 ซูม 1.25/1.55): **ไม่ได้ตรวจในเกมจริง** — ฟังก์ชัน `openFrontierWalk` ไม่ถูก export จาก ui.js เรียกจากสคริปต์ไม่ได้ (`openBorder` เปิดแค่เมือง) ใช้ภาพ `codex-run/zoom-courtyards.webp` ของ Codex (ตัววาดซอฟต์แวร์) + เทสต์ `t3-border-zoom`/`perf-1110` ที่ผ่านแทน -> ให้ Chris/คุณเป้ลองกดซูมในแอปจริง

## เทสต์
`node --test --test-concurrency=4 tests/*.test.mjs` บน merge: **tests 2875 · pass 2858 · fail 17 · cancelled 0** (main เดิม 2872/2855/17; +3 เทสต์ใหม่ของ Codex ผ่านหมด)
รันไฟล์ 15 ไฟล์ที่ตกซ้ำบน `main` (e27cd778) -> 17 ชื่อที่ตก **เหมือนกันทุกชื่อ** (diff ว่าง) -> ไม่มีข้อตกใหม่
ชื่อ 17 ข้อ: C1 imported release aliases · e1 history authored assets · f2-ui คู่มือนาฬิกา · fb-ui-1110 town vignette + import map ?v= · FB2-10/15 · interrogation-picker handbook · M1 camera · N1 counter-scaled + release entries · N4 flow · P3 star badge · prison-break three foes · Q2 guide HTML · T4 dev upgrade · theme-v4 simple sentence · z1-v5-fx2 ground set v7r

## Electron
- แพ็กสำเร็จจาก SHA `721c87c8`: `/Users/agapae/Documents/Work PAE/Claude/AVEGEE/output/AVEGEE-721c87c8.app` (ใช้ `--template` ชี้ `AGAPAE Agent/Output/Review/2026-12-05-steam-offline` เพราะ path default ของสคริปต์ผิดเมื่อรันจาก `agapae-work/AVEGEE`)
- เปิดแอปผ่าน `--remote-debugging-port` ได้ ไม่ crash (Codex เปิดไม่ได้เพราะ sandbox) แต่ **ไม่ได้วัด FPS ในแอป**: แอปเปิดมาเป็นเซฟเดิมที่เล่นอยู่ (เหรียญ 505, โซน 1) — สคริปต์วัดต้องเขียน `G` (ตั้ง boss cleared, ย้ายโซน) จึงอาจทับเซฟจริงของคุณเป้ ตัดสินใจไม่แตะ · ปิดแอปที่ผมเปิดแล้ว
- ขอให้คุณเป้ลองเอง: เดินชายแดน 3–4 ในแอป (DPR 2 บน Retina ควรเทียบกับตัวเลข Chromium ข้างบน)

## ตรวจหลัง push
- Deploy Pages (run `PF1/FX1/ZM1: merge ...`) success · `https://hellopae.github.io/AVEGEE/version.json` = `{"build":"721c87c8"}` · index.html บน Pages มี `-pf-border34-r2` · `src/route-scenery.js` 200

## วิธีทดสอบ (Chris/คุณเป้)
1. https://hellopae.github.io/AVEGEE/ -> เปิดชายแดน 3–4 -> เดินสะพาน/น้ำตก ซูม +/- ดูว่าพื้นคม, ยามาอยู่กลางจอ, หิมะ/ฝนกระจายทั้งจอ ค่อย ๆ เปลี่ยนตามระยะเดิน
2. ลานประตูทุกโซน กดซูม +/- (1.25 / 1.55)
3. เมืองโซน 1 เดินและเลื่อนกล้อง อาคารไม่หาย/ไม่เบลอ

## ย้อนกลับ
`git revert -m 1 721c87c8` บน AVEGEE main แล้ว push (ไม่ force) — จะกลับไป `e27cd778` (BT1-3/UI1 ยังอยู่)
