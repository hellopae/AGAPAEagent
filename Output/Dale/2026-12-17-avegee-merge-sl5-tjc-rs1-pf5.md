# Build note: AVEGEE merge SL5 → TJC → RS1 → PF5 (17 ธ.ค. 2569)

ผล: **PASS** (มีข้อสังเกต 2 ข้อ ดูท้ายไฟล์) · main หลัง merge = `57cf377f` · push แล้วที่ `hellopae/AVEGEE` main

## สิ่งที่เปลี่ยน
| ลำดับ | merge commit | จาก branch (ลบแล้ว) |
|---|---|---|
| 1 SL5 | `5193f02c` | `codex/20261216T114125Z-a13b6f51` (`290e6a86`) |
| 2 TJC | `5cecd21b` | `codex/20261216T120118Z-7f07bc0b` (`2d8d900c`) |
| 3 RS1 | `3e2fe72c` | `codex/20261216T122203Z-ce929981` (`6b14d483`) |
| 4 PF5 | `57cf377f` | `codex/20261216T124604Z-11dfeb0f` (`fa967802`) |

repo: `/Users/agapae/agapae-work/AVEGEE` (ไม่แตะ `Documents/.../AVEGEE`) · ฐานเดิม `6f6124da`

## ข้อ 1 รีวิว diff
- ไม่มี `output/` ติด commit ทั้ง 4 run (ตรวจ `git diff --name-only` แล้ว)
- แตะเฉพาะขอบเขตใบงาน: SL5 (room-art-assets/room-open-areas/room.js + ภาพ th-lan-*), TJC (ui.js + combat-skill-assets + ภาพ rush/front 8 ไฟล์), RS1 (station-clouds/room-fx/room-open-areas/room.js/map-ambient), PF5 (perf-monitor/preload/zone-rooms/terrain/lighting/map-ambient/...)
- RS1 ไม่มี override `th-lan-v2` ใน `STATION_CLOUDS` อยู่แล้ว จึงไม่ชนกับของ SL5

## ข้อ 2 conflict ที่แก้
- `.gitignore` (ทุก merge ตั้งแต่ TJC): เก็บบรรทัด `/output/coordination/2026-12-16-<run>/` ของทุก run
- `index.html` (RS1): แท็ก `?v=` ของ `room.js` = `...-t3g-sl5-rs1`, `room-open-areas.js` = `...-sl4-sl5-rs1`; เพิ่ม `station-clouds.js` ของ RS1 ไม่ซ้ำ alias (ตรวจ import map ไม่มี key ซ้ำ JSON ถูกต้อง)
- `index.html` (PF5): `preload.js` ใช้ของ PF5; `room.js` = `...-sl5-rs1-pf5`; `map-ambient.js` (2 alias) = `...-r2-rs1-pf5`; `ui.js` เก็บ `tjc` ของ TJC + ใส่ `-pf5` ตำแหน่งเดียวกับ PF5 (หลัง `-pf4`) ไม่ต่อท้าย เพราะเทสต์ (fn1/tv5/tv6/sd5/tw2) บังคับให้ลงท้าย `...-sd5-sd7`
- `src/room.js` (PF5): import ทั้ง `residentRoom` (PF5) และ `LAN_LAYERS` (SL5)
- `src/room-open-areas.js`: git รวมเองได้ มี `th-lan-v2` ของ SL5 + 33 ห้องของ RS1 (WIDE ที่มี `station:true` ถูกใช้โดย `th-lan-v2` ด้วย)

## ข้อ 3 เทสต์เต็ม
`node --test --test-concurrency=6 tests/*.test.mjs` → **3319 pass / 0 fail** (รอบแรก 8 fail เพราะแท็ก ui.js ผิดตำแหน่ง แก้แล้วรันใหม่ทั้งชุด)

## ข้อ 4 พรีวิว 8942 + ตรวจในเบราว์เซอร์ (Chrome จริง ผ่าน Playwright)
- เซิร์ฟเวอร์ 8942 (python http.server เดิม PID 4832) รันจาก `~/agapae-work/.preview/main` ซึ่งเป็น worktree ของ repo `Documents/.../AVEGEE` (.git ของ worktree อยู่ที่นั่น) — ไม่ได้ kill; ดึง commit จาก repo ทำงานผ่าน `git fetch <path> main:refs/preview/...` แล้ว `checkout --detach` เป็น `57cf377f` (ลบ ref ชั่วคราวแล้ว) ไม่แตะ working tree/branch ของ Documents
- ลานตรากตรำ (ไทย): เดินชนลังซ้ายและหินขวาแล้วหยุดที่ฐาน · ยามาเดินไปหลังรูปปั้นยักษ์ถูกบัง · คลิกทางออกล่างแล้วออกห้อง · ปุ่มวัดพละกำลังเปิดเกมแบกหิน · จุดฝึก + Space เปิดเกมยกก้อนหิน · เงาเมฆอยู่ในลาน ไม่ขึ้นลาวา/ท้องฟ้า (`lan-*.jpg`)
- โซน 3 (กระทะ) และโซน 4 (ป่าดาบ): เงาเมฆอยู่ในอาคาร ฟ้า/ภูเขาไม่มี · เกล็ดหิมะ **กลม นุ่ม ไม่เป็นสี่เหลี่ยม** (zoom DPR 2 `wx2-west-krata-zoom.jpg`) · ฝนตกทั้งฉาก · ฟ้าผ่าเห็นแสงวาบ (ความสว่างจาก ~72 ขึ้น 91 แล้วกลับ) · หยุดเกม (`G.paused=true`) ความสว่างนิ่งคงที่ ไม่มีแสงค้างและไม่มีหิมะ/ฝนวิ่ง
- ประสานพิพากษา (โซนไทย ผ่านด่านบอสชายแดน): เพื่อนพุ่งทีละคน → ยามาพุ่ง (you outbound) → ภาพ rush → ภาพ front → ยามาฟัน → คลื่นดาบ/ตัวเลขดาเมจ → ยามากลับ → ปุ่ม "กลับไปคุมโซน" ขึ้นหลังท่าจบ (`tjcth-*.jpg`) · โซน asia รันซ้ำได้ลำดับเดียวกัน 3 ภาพ/การ์ด
- โหลดโซน: หน้าโหลดมีแถบ % พร้อมนับพื้น/ห้อง (13% → 76% ใน ~4 วินาที `perf-load-*.jpg`) · preloadZone asia/west/cyberhell/th เสร็จ 3.3–4.8 วินาที ห้อง 11/11 `degraded:false`
- `?perf=1`: กล่องวัดขึ้นมุมขวาบน กด "บันทึก 30 วินาที" ได้ไฟล์ JSON 740 KB (`avegee-perf-sample.json`)
- console/page error: 0 · 404: 1 รายการ ดูข้อสังเกตข้อ 1
- หลักฐาน: `Output/Dale/evidence-1217/` (jpg ย่อแล้ว 7.5 MB)

## ข้อ 5 push / deploy
push `6f6124da..57cf377f` main แล้ว · Deploy Pages **ล้ม** เพราะ `artifact over 1 GB` (staged 1,031,868,460 ไบต์) — ล้มแบบเดียวกับ PF4/T3R ก่อนหน้า ตามคำสั่ง **ไม่ถือว่างานตก** · ตรวจที่ 8942 ตามที่ตกลงไว้

## ข้อ 6 ลบ worktree/branch
ลบ worktree + branch local + branch remote ของ 4 run แล้ว (`git worktree list` และ `git branch -a` ไม่เหลือ) ไม่แตะ worktree อื่น

## ข้อสังเกต (ไม่ใช่ต้นเหตุจาก 4 run นี้)
1. 404 ตอนเปิดเกมแบกหิน/ยกหินจากปุ่มด้านบนห้อง: `http://127.0.0.1:8942/src/minigames/training/img/rooms-wide/th-lan-v2.webp` — `ui.js` ตั้ง `--room-image: url("img/...")` แล้ว `training.css` ใช้ `var()` ทำให้ path ถูกแก้เทียบกับตำแหน่ง css เกิดตั้งแต่ F4A (`3a7149e3`) มีอยู่แล้วใน `6f6124da` ผลคือพื้นหลัง overlay ฝึกหายเฉยๆ แนะนำใบงานเล็กแยก (ใช้ path แบบ absolute หรือ `new URL(..., document.baseURI)`) — ผมไม่แก้เพราะใบงานห้ามแก้เพิ่มนอก conflict
2. หลัง `startPlay` ใน harness เกม `G.paused=true` ทำให้หิมะ/ฝนในห้องไม่ขยับจนกว่าจะปล่อยพัก (RS1 ตั้งใจให้ห้องหยุดเมื่อเกมหยุด) — ในเกมจริงควรเล่นต่อปกติ ถ้าคุณเป้เจอห้องสถานีไม่มีหิมะ/ฝนทั้งที่ไม่ได้กดพัก ให้แจ้ง

## วิธีตรวจต่อ (Chris/คุณเป้)
เปิด http://127.0.0.1:8942 กด Cmd+Shift+R · เปิด `?perf=1` เพื่อดูกล่องวัด · ห้องสถานีโซน 3/4 รอฟ้าผ่านาน ~4–5 วินาที

## วิธี rollback
`git revert -m 1 57cf377f 3e2fe72c 5cecd21b 5193f02c` (เรียงจากใหม่ไปเก่า) หรือ reset ไป `6f6124da` (ยังไม่มีใครดึง ต้อง force push ต้องถามคุณเป้ก่อน) · พรีวิว: `git -C ~/agapae-work/.preview/main checkout --detach 6f6124da`
