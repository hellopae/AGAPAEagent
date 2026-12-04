# Dale: merge N3b (toby/n3b-followup) เข้า main — 4 ธ.ค. 2569

**ผล: PASS** · main ใหม่ `3a39a1cdc9ec1ca47af743ed4687f9b04ef11ef5` (merge `--no-ff` บน `83677893`)
Live: https://hellopae.github.io/AVEGEE/ · `version.json` = `{"build":"3a39a1cd","time":"2026-12-04T09:46:13.164Z"}` · Actions "Deploy Pages" success

## 1. รีวิว diff (ผ่าน)
- กลับด้าน: `STATION_FLIP.asia = ['tea','dab']` (krata ไม่กลับ). `drawStation` ใน `src/scene.js` เพิ่ม `mirrored(g,d)` (เฉพาะ zone asia) กลับนั่งร้านก่อสร้างและตำแหน่งเปลวไฟรอบจุดเท้าเดียวกัน โซนอื่นไม่เปลี่ยน. ภาพ/พื้นที่ชน/ป้ายใช้ flag `flip` เดิม ไม่แตะตัวอักษร
- บ้านห้าเหลี่ยม: ขนาดคำนวณจากกรอบ alpha ของ sprite (`HOUSE_VIS` + `ASIA_N3B_PENTAGON`) เก็บจุดกลางที่มองเห็นไว้ ตำแหน่งบ้านหลัง 4 ถูกเลื่อนซ้าย 56 หน่วยเพื่อไม่ทับสะพาน D (ยืนยันในเกม ข้อ 3)
- เงา: `floorClipAllZone` เปิดเฉพาะ zone asia ครอบทุกชนิด (บ้าน สถานี โคม คบ หิน) ผ่านระบบ bake เดิมของ E3. fallback เมื่อ bake ไม่ได้ = `paintShadowLayers` ชุดเดียวกับเส้นทางเดิม (ไม่ทำให้เงาหาย). เพิ่ม `auditShadowOverhang` เป็นเครื่องมือหลักฐาน (เรียกเฉพาะสคริปต์)
- ด่าน 1→2: `withWallBands` เติมแถบ walkable (493–6xx, แถวเหนือกำแพง) ที่สร้างจาก mask ของคุณเป้ + alpha ของชั้นกำแพง แล้วต่อ run เดิม; mask ต้นฉบับไม่แตะ. รั้วเฉียง 3 ชิ้นตัดเป็นแถบ 12 หน่วย (`stripDepth` + `stripPiece` ใน `route-scenery.js`) แต่ละแถบมี depth ของตัวเอง ภาพเดิมไม่ถูกวาดใหม่
- เทสต์ที่ปรับ: `ui28a`, `30d`, `e1-building-flip`, `fb-ui-1110` (tea/dab flip ตามพฤติกรรมใหม่), `e3-shadow-clip` (zone 2 = ทุก caster ยกเว้น dais, ทุกโซนอื่นยังเฉพาะต้นไม้), `f12-input` (หา strip ที่ครอบ x ของ Yama + ต้องเป็น strip ≥3) — เข้มพอ ไม่อ่อนลงเกินจำเป็น. เทสต์ใหม่ `tests/n3b.test.mjs`
- cache id: `town-layout` (ทั้งสองรายการใน importmap), `town-shade` (สองรายการ), `town-asia-n3`, `route-geometry`, `route-scenery`, `frontier-layout-th-asia`, และ `border12-wall-bands` (รายการใหม่ ?v=n3b) ครบ ไม่มีโค้ดดีบักใน src (`console.log` อยู่ในสคริปต์ evidence เท่านั้น)

## 2. เทสต์เต็ม (1 รอบ) — `node --test --test-concurrency=6 tests/*.test.mjs`
**tests 2826 / pass 2812 / fail 14** (439 วินาที) — เท่ากับก่อน merge และชื่อ 14 ข้อตรงกับ `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt` ทุกข้อ (B12 pause, B3 helper, BALANCE-2, sim sanity, registered owner floor, FB2-v2, hand-over 7, J4, L2, MAP-Z4, after the farewell, merchant pooled rice, successful interrogation, T3/14). `G6 zones 2-4` ไม่ตก. ตรวจสาเหตุของ hand-over 7 / registered owner floor / MAP-Z4 ตรงกับสาเหตุเดิม (ไม่เกี่ยวโมดูลใหม่ — `border12-wall-bands` มี import-map entry แล้ว). **ไม่มีข้อตกใหม่**

## 3. ตรวจในเกม (Chromium headless 1366/1440, เซิร์ฟเวอร์ nocache ใน repo จริง)
- เมืองโซน 2 (`asia`): flip จริง `dab=true tea=true krata=false`; ยืนที่เท้า tea/dab/krata กด E แล้ว dialog เปิด; `findPath` จาก spawn ถึงทั้ง 3 สถานี (5/15/18 จุด); ภาพ `town-tea.png` เห็นป้าย "เข้าไป" ที่ tea
- บ้านห้าเหลี่ยม slot 4 อยู่ซ้ายของสะพาน D ไม่ทับปลายสะพาน (`town-house4.png`)
- ด่าน 1→2 เดินลง (ArrowDown) จากเหนือกำแพงที่ x=560/620/700/780: หยุดที่ (572,444) (620,444) (699,441) (719,440) = ตรงกับ `item4-walk-after.json` ของ Toby ทุกค่า (ก่อนแก้หยุดที่ y≈426–437); ภาพ `dale-wall-x620.png` กำแพงบังขา Yama หยุดที่ฐาน
- console: pageerror 0, console.error 0, HTTP ≥400 0 (ทั้งสองสคริปต์)
- ภาพหลักฐานของ Dale: `/private/tmp/claude-501/s/058479440300/scratchpad/ev/` (ชั่วคราว ไม่เก็บใน repo)
- ข้อจำกัด: ตรวจที่ 1366–1440 บนเซิร์ฟเวอร์ local; ไม่ได้เปิดบน URL จริงด้วยเบราว์เซอร์ (ยืนยัน live ด้วย version.json + Actions success)

## 4. Push + Pages
fetch แล้ว origin/main ยังเป็น `83677893` (ไม่ต้อง rebase) → `git push origin HEAD:main` ไม่ force → Actions "Deploy Pages" success รอบเดียว (ไม่ต้อง rerun) → version.json = `3a39a1cd`

## 5. ล้าง
ลบ worktree `/Users/agapae/agapae-work/.toby-worktrees/n3b-followup`, branch local `toby/n3b-followup` (`-d` ผ่าน = merge แล้ว), remote `origin/toby/n3b-followup`. `toby/n3b-merit` ยังอยู่ ไม่แตะ. `.codex-worktrees/` ใน AVEGEE (untracked) ไม่แตะ

## Rollback
`git revert -m 1 3a39a1cd` แล้ว push main (ห้าม force) — ผลลัพธ์กลับไปที่ `83677893` ทุกประการ (N3 live)

## หมายเหตุสำหรับ Claudy
- เงาที่ตัดตามพื้นยังเปิดเฉพาะ zone 2 ทุกชนิด โซนอื่นเฉพาะต้นไม้ (ตามรายงาน Toby รอตรวจแยก)
- ไม่ผ่าน Reese/Chris (งานโค้ด gate = รีวิว Dale)
