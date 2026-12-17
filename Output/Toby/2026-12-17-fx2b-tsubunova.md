# FX2 รอบ B — ขยาย effect TsubuNova: สแกนไซเบอร์ · ตารางกริด · น้ำ · ราตรี · แสงศักดิ์สิทธิ์ (17 ธ.ค. 2569)

Repo `/Users/agapae/agapae-work/AVEGEE` · worktree `/Users/agapae/agapae-work/.toby-worktrees/fx2b` · branch `toby/fx2b-tsubunova` · ฐาน origin/main `0746421b` (รอบ A merge แล้ว) · ยังไม่ push ไม่ merge · ไม่ bump cache id · ไม่แตะ Codex worktree/`~/.codex`

## สิ่งที่ build
ใช้โครงรอบ A ต่อ (`prepareFlipbooks`, `MOVE_FLIP`, `moveFlip`, `flipbook()`, `scripts/tsubunova-convert.py`, notice 3 ที่) ไม่สร้างระบบใหม่ · เพิ่มตาราง `FLIP_PLACE` (ตำแหน่ง/ขนาด/ความเข้มต่อชีต) ให้ `moveFlip` ใช้กับชีตกลุ่มใหม่ — ชีตรอบ A ยังใช้โค้ดเดิมของมัน

| กลุ่ม | ท่า (key ในโค้ด) | เลขที่เลือก → ไฟล์ | ขนาด |
|---|---|---|---|
| สแกนไซเบอร์ | `scanBeam` (ลูเมน) · `deleteRow` | #44 hologram → `scan.webp` | 877,076 B |
| กริด | `restoreBackup` (ฮีลตัวเองของศัตรู, สีเดิมฟ้าเขียว) | #67 sound-check → `grid.webp` | 776,446 B |
| กริดม่วง | `revokeBolt` (สายฟ้าม่วง) | #67 เดียวกัน **ตั้ง hue 275° ตอนแปลงไฟล์** → `gridviolet.webp` | 817,876 B |
| น้ำ | `ryujin` · `jormungandr` (ผู้ช่วยตะเกียง) · `wrathTide` (ริวจิน) · `tailTide` (จอร์มุงกันด์) | #38 aqua-dash → `tide.webp` | 631,658 B |
| ราตรี | `lupin` (ผู้ช่วย) · `threeShadows` · `batStorm` (วาลดริก) · `lanternNight` (ฮัลวาร์ถูกสิง) | #32 sweet-dreams → `night.webp` | 634,186 B |
| แสงศักดิ์สิทธิ์ | `lucifer` · `eirlin` (ผู้ช่วยตะเกียง) | #4 sun-crown → `holy.webp` | 1,031,378 B |

ไฟล์ใหม่ 6 ไฟล์ ทั้งหมด 2048×1024 = 32 เฟรม 8×4 เซลล์ 256 px RGBA WebP ≤ 1.2 MB · **รวมที่เพิ่ม 4,768,620 B (4.55 MiB)** · ตัวที่โหลดจริงต่อศึกคือเฉพาะชีตที่ท่าในศึกนั้นใช้ (ดูข้างล่าง)

**ตัวเลือก "หรือ" ที่ลองในฉากจริง (ภาพ `x-candidates-*`)**
- **สแกน 44 vs 43**: #43 (โดมกริดทึบ) กลายเป็น "กรง" ครอบทีม ที่ 900 ms ทึบกว่า · #44 (วงแหวนสแกน + จุดแสง โปร่ง) ไม่บังตัว อ่านเป็น "สแกนทั้งแถว" → เลือก **#44**
- **กริด 67 vs 45**: #45 (บล็อกสี่เหลี่ยมกระจัดกระจาย) อ่านเป็นฝุ่นเทา-เขียว · #67 เป็นกริดสะอาด ตรงกับ "กู้จากสำรอง" → **#67**. กับ `revokeBolt` ที่ฉากเป็นม่วง ชีตฟ้าเขียวชนสี → ย้อมเป็นม่วงตอนแปลงไฟล์ (ครั้งเดียว วิธีเดียวกับ `sealgold` ของรอบ A: ตั้ง hue คง saturation/brightness/alpha) ไม่ย้อมในโค้ดเกม
- **น้ำ 38 vs 42**: #42 (หมอกขาว + น้ำพุโค้ง) จางเกือบมองไม่เห็นเมื่อซ้อนลำแสง/หัวมังกรของท่า · #38 (ทรงกลมน้ำ + ซ่าโค้ง) เห็นชัดกว่า → **#38**
- **ราตรี**: ลองแค่ #32 (ตามแผน) — เสี้ยวจันทร์ม่วงในทรงกระบอกแสง โปร่ง ไม่บังตัว · ความเข้ม .8
- **แสง 4 vs 62**: #62 (จานทองบนพื้น + กลีบผลึก) ปลายท่าเป็นรูปดอกบัว ชนกับบัวของบุญ (FX1) และทับเท้าตัวละคร · #4 (ทรงกลมเส้นทองบาง ๆ แบบรัศมี) ไม่บัง → **#4**
- `lanternNight`: ลองใช้ #4 (ทองเข้าสีโคม) แทน #32 — มองไม่เห็นเลยบนแสงทองของท่า (ภาพ `x-candidates-lanternNight-night-vs-holy`) → คง **#32** แม้ขาวม่วงจะไม่ตรงกับสีทองของโคม (ดูข้อสังเกต)

**โหลดตามต้องใช้**: 6 ไฟล์ไม่อยู่ใน `TEX_KEYS` ไม่อยู่ใน `FLIPBOOK_KEYS` (ชุด 3 ไฟล์ FX1 หลังเปิดสนาม 1.2 วิ ไม่เปลี่ยน) · ผูกเข้า `prepareFlipbooks` ที่ `ui.js` เรียกตอนวาดสนาม ด้วย id ท่าของศัตรู + ผู้ช่วยตะเกียงที่อยู่ในช่อง (`LAMP.slottedSummoners`) ตามรอบ A — ผู้ช่วยฝ่ายเรา (lupin / ryujin / jormungandr / lucifer / eirlin) ผูกผ่านทางนี้ ไม่ต้องแก้ ui.js
- ตรวจในเกมจริง (ไม่ใช่ harness): ศึกลูเมน (cyber-lumen) เล่นจนบอสใช้ `scanBeam` จริง → คำขอ `scan.webp`, `sealcircle.webp` ออกเองตอนเปิดสนาม (ลูเมนมี scanBeam + lockOn) แล้วตามด้วย 3 ไฟล์ FX1 · **ไม่มี** grid/gridviolet/tide/night/holy ถูกขอ (ภาพ `20-real-game-scanBeam-cast`) · ศึก soul ธรรมดา (harness) ได้เฉพาะ 3 ไฟล์ FX1
- ศึกไหนใช้กี่ไฟล์ (เลวร้ายสุดต่อศึก): ลูเมน/ไซเบอร์ ≈ scan + sealcircle (~1.6 MB) · ศึกที่ผู้เล่นใส่ผู้ช่วยหลายตัวพร้อมกันได้ไม่เกิน tide + night + holy ≈ 2.3 MB ถ้าครบทุกชีต · ศึกที่ไม่มีท่าพวกนี้ = 0
- ถ้าท่าถูกใช้ก่อนไฟล์โหลดเสร็จ = เล่นของเดิมรอบนั้น (ไม่มี stand-in) เหมือนรอบ A

## ท่าที่ข้าม + เหตุผล
- **`palmFromThrone`** — ลองแล้ว (ภาพ `x-palmFromThrone-tried-not-shipped`): ภาพออกมาดี ไม่บังตัว แต่ท่านี้คือ "ฝ่ามือเดียวฟาดลงจากบัลลังก์" heavyHit ตัวเดียว (power 2.0) = ท่ากายภาพ/ทุบ และคำว่า `palm` อยู่ในรายการ "ไม่ควรใช้" ของแผนท่า→effect เอง → ข้ามตามกติกาข้อ 4. **ถ้า Claudy/คุณเป้อยากให้ใส่ ใช้บรรทัดเดียว** `palmFromThrone:'fx-tn-holy'` ใน `MOVE_FLIP` (ชีต holy ใช้อยู่แล้ว) + ลบ 'palmFromThrone' ออกจากรายการ skipped ใน `tests/fx2b-tsubunova.test.mjs`
- **`karmaFracture`** — ท่า "กระจกกรรมสะท้อนคม" ของกานต์: recipe เป็น `slash` + เศษกระจกพุ่งเป็นรอยตัด (กายภาพ/ฟัน) ไม่ใช่ทรงกลมที่เกิดตรงจุด → ข้าม. ภาพ `x-karmaFracture-control-no-change-not-shipped` เป็นภาพควบคุม (ไม่เปลี่ยนเพราะไม่ผูก)
- **`colMove10`** (ด่าน 10 สังเวียน แสง/ปีก) และ `colMove6` (น้ำ) — ไม่อยู่ในตารางใบงาน ไม่ได้ใส่ (ไม่เดา key)
- หมายเหตุ: ใบงานเขียน "ryujin" และ "wrathTide" แยกกัน — `ryujin` = ท่าของผู้ช่วยตะเกียง, `wrathTide` = ท่าของบอสริวจิน (id ท่าบอสต่างจากผู้ช่วย) · "lucifer wings"/"eirlin spears" = ท่าของผู้ช่วย (key `lucifer`, `eirlin`); ท่าหอกของไอร์ลินฝั่งบอส (`spearRain`, `chosenSpear`) ไม่อยู่ในตารางจึงไม่ใส่

## ไฟล์ที่แตะ
- ใหม่: `img/fx/tsubunova/{scan,grid,gridviolet,tide,night,holy}.webp` · `tests/fx2b-tsubunova.test.mjs`
- แก้: `src/battle-fx-tex.js` (6 รายการ FLIP) · `src/battle-fx.js` (`MOVE_FLIP` +15 ท่า, ตาราง `FLIP_PLACE`, 1 สาขาใน `moveFlip`) · `THIRD-PARTY-NOTICES.md` + `img/fx/tsubunova/SOURCE-TsubuNova` (เพิ่มชื่อไฟล์ + ระบุ gridviolet ย้อมสี; ข้อความ MIT เหมือนเดิมทุกตัวอักษร; `src/third-party-notices.js` มีแต่ข้อความสัญญาอนุญาตไม่มีรายชื่อไฟล์ จึงไม่ต้องแก้) · `tests/fx2a-tsubunova.test.mjs` (1 บรรทัด: ตรวจ "ทุกท่าเป็น seal/storm" เฉพาะท่าของรอบ A ไม่ใช่ทุกท่าใน MOVE_FLIP อีกแล้ว)
- ไม่แตะ `scripts/tsubunova-convert.py` (ของรอบ A รองรับ `set:<องศา>` อยู่แล้ว) · ไม่แตะดาเมจ/MP/balance/จังหวะเทิร์น/cache id · MIT notice ยังตรง (ไฟล์ทุกตัวมาจาก zip เดียวกัน v2.6.0)
- commits: `30baa53f` (ไฟล์+notice) · `fee25ca5` (engine+tests)

## ผลเทสต์
เทสต์เฉพาะ FX (fx1+fx2a+fx2b) `tests 19 · pass 19 · fail 0`.
เทสต์เต็ม `node --test tests/*.test.mjs` หลัง commit สุดท้าย: `tests 3366 · pass 3366 · fail 0 · cancelled 0 · skipped 0 · duration 332.0 s` (3360 เดิม + 6 ข้อใหม่)
ข้อใหม่ 6 ข้อใน `fx2b-tsubunova.test.mjs`: ไฟล์มี/alpha/8×4 เซลล์ 256 px/≤1.2 MB · ไม่อยู่ใน TEX_KEYS/FLIPBOOK_KEYS · MOVE_FLIP ผูกครบ 15 ท่าถูกชีต ทุกท่ามีจริง (บอสสกิลหรือผู้ช่วย) ธีมไม่ใช่ fire/blade/impact/earth/wind/blood · karmaFracture/palmFromThrone ไม่อยู่ใน MOVE_FLIP · ผูกรอบ A ไม่เปลี่ยน · `prepareFlipbooks` ดึงเฉพาะชีตที่เกี่ยว ดึงครั้งเดียว ไม่ดึงเมื่อไม่มีท่า · ใช้โครงเดิม (`FLIP_PLACE` ครบ 6 ชีต, ไม่มี hook ของ harness หลุดมา) · notice + deploy allowlist

## เฟรมเวลา (headless Chromium 1280×720, rAF delta, 2 รอบต่อท่า ท่าละ 1.7 วิ; "ปิด" = บล็อกไฟล์ชีตนั้น = ท่าเดิมเป๊ะ)
| ท่า | ปิด avg / p95 / max | เปิด avg / p95 / max | engine work/เฟรม ปิด→เปิด |
|---|---|---|---|
| scanBeam | 16.5–16.6 / 18.5–18.7 / ≤25.2 | 16.6–16.7 / 18.6–18.9 / ≤20.6 | 0.94–1.06 → 0.99–1.12 ms |
| restoreBackup | 16.6 / 18.7 / ≤20.7 | 16.6 / 19.1–19.2 / ≤21.3 | 0.92–1.07 → 0.95–1.12 ms |
| revokeBolt | 16.6–16.7 / 18.3–18.4 / ≤20 | 16.5–16.6 / 18.7 / ≤20 | 0.91–1.10 → 0.92–1.08 ms |
| wrathTide | 16.6 / 18.9–19.0 / ≤22.3 | 16.6 / 18.5–18.8 / ≤20.1 | 1.03–1.10 → 0.96–1.04 ms |
| threeShadows | 16.5–16.6 / 18.8–19.0 / ≤22 | 16.5–16.6 / 18.6–18.9 / ≤19.4 | 1.00–1.10 → 1.06–1.08 ms |
| lucifer | 16.5–16.9 / 18.5–19.1 / (รอบแรก 58.6) | 16.6–17.0 / 18.5–18.8 / (รอบแรก 60.7) | 0.94–1.11 → 0.97–1.14 ms |
เฟรมยาว ~60 ms รอบแรกของ lucifer เกิดทั้งปิดและเปิด (ตอนเริ่มศึก ไม่ใช่ effect) เหมือนที่เจอ thor รอบ A · maxWork รอบแรก ~6–7 ms ทั้งสองฝั่ง · ข้อมูลดิบ `Output/Toby/fx2b-tsubunova/perf-frame-times-fx2b.txt`
(ที่ test ครบ 6 ท่า = 1 ท่าต่อชีต/กลุ่มเป็นตัวแทน; ท่าอื่นในกลุ่มใช้ชีตและตำแหน่งเดียวกัน)

## วิธีรัน/ทดสอบเอง
```
cd /Users/agapae/agapae-work/.toby-worktrees/fx2b
python3 scripts/serve-nocache.py 8983        # แล้วเปิด http://127.0.0.1:8983/index.html  (ผมปิดตัวของผมแล้ว)
node --test tests/*.test.mjs
```
ในเกม (ท่าศัตรูต้องรอบอสใช้ — มีแถบเตือนรอบก่อน):
- **scanBeam**: โซน 4 ศึกลูเมน (event cyberRescue) ตั้งรับจนลูเมน-01 ใช้ "ลำแสงตรวจสิทธิ์" → วงแหวนสแกนบนทีม ก่อนและหลังลำแสง · **deleteRow / revokeBolt / restoreBackup**: ท่าบอสโซน 4 (ลบทั้งแถว · สายฟ้าม่วงถอนสิทธิ์ · กู้คืนจากสำรอง) — ผมไม่ได้ไล่หาว่าบอสตัวไหนถือท่าไหนครบ ให้ดู `src/boss-skills-data.js` (กริดม่วงรอบทีมก่อนฟ้า · กริดฟ้ารอบตัวศัตรูที่ฮีลตัวเอง)
- **wrathTide**: ริวจิน (โซน 2) · **tailTide**: จอร์มุงกันด์ (โซน 3) · **batStorm**: วาลดริก (โซน 3) · **lanternNight**: ฮัลวาร์ถูกสิง · **threeShadows**: อยู่ใน `src/z3d-raw.js` (ไม่ได้ไล่หาเจ้าของท่า)
- **ผู้ช่วยตะเกียง** ryujin / jormungandr / lupin / lucifer / eirlin: ปลดล็อกแล้วใส่ช่อง → เรียกในศึก
- ดู Network: ศึกธรรมดาไม่ควรมี scan/grid/gridviolet/tide/night/holy · เปิดสนามที่มีท่าไหน เห็นเฉพาะชีตของท่านั้น
- ลดการเคลื่อนไหว (ตั้งค่าระบบ): effect เหลือเฟรมนิ่งจาง ๆ

## หลักฐาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fx2b-tsubunova/`
- `1-…`–`14-…-before-after-1280.jpg` ท่าละภาพ (แถวบน = เดิม · แถวล่าง = ใหม่ · ป้าย ms ที่ 0/200/420/600/900 · 1280×720 ครอบรอบเป้า) ลำดับ: scanBeam, deleteRow, revokeBolt, restoreBackup, ryujin, jormungandr, tailTide, wrathTide, lupin, threeShadows, batStorm, lanternNight, lucifer, eirlin
- `20-real-game-scanBeam-cast` (+`20b`) จากศึกลูเมนจริง · `21-scanBeam-390x844.jpg` · `22-` `23-` reduced motion (แถวบน) + fallback ไฟล์ไม่โหลด (แถวล่าง) · `0-candidate-sheets-contact.png` · `x-*` ตัวเลือกที่ลอง/ที่ไม่ส่ง · `perf-frame-times-fx2b.txt`
- ภาพเป็นเฟรมนิ่งเรียงเวลาจาก harness ที่เรียก `playBattleFx` ตรงบนศึกจริงด้วยนาฬิกา engine (`fxAdvance`) ไม่ใช่คลิป · ภาพ before/after 1–14 ถ่ายก่อนล้าง hook ทดสอบออกจากโค้ด (ค่าตำแหน่ง/ความเข้มเหมือน commit สุดท้ายทุกค่า; ภาพ "เดิม" = ปิดชั้นนี้ด้วย hook ชั่วคราว) · เฟรมเวลา/20/21/22/23 ถ่ายจากโค้ด commit สุดท้าย

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มี (asset สำเร็จรูป) · ถ้า Kittanate จะวาดทับ: ชื่อ `scan/grid/gridviolet/tide/night/holy.webp` สเปกเดียวกับ FX1 (2048×1024 · 8×4 · เซลล์ 256 px gutter 2 px · พื้นโปร่ง straight alpha) — จุดกึ่งกลางที่ ~50% ความสูงเซลล์ทุกไฟล์

## สิ่งที่ยังไม่ได้ยืนยัน / ต้องบอกตรง ๆ
- **ท่าส่วนใหญ่เห็นเฉพาะใน harness** (เรียก playBattleFx ตรงด้วยตำแหน่งตัวละครจริง) · เห็นในเกมจริงด้วย `scanBeam` เท่านั้น · `deleteRow, revokeBolt, restoreBackup, wrathTide, tailTide, threeShadows, batStorm, lanternNight` ไม่ได้รอให้บอสใช้ในเกมจริง · **ท่าผู้ช่วยตะเกียงทั้ง 5 (ryujin, jormungandr, lupin, lucifer, eirlin) ไม่ได้ทดสอบในเกมจริง** — เส้นทางโหลด (`LAMP.slottedSummoners` → ชีต) ครอบด้วยเทสต์สตริงของรอบ A + `prepareFlipbooks` เท่านั้น ยังไม่เห็น request จริงตอนใส่ผู้ช่วยในช่อง
- **effect ใหม่ค่อนข้างบาง**: ท่าพวกนี้มี effect เดิมแรงมาก (ลำแสง หัวมังกร สายฟ้า) ที่ ~420–600 ms ชั้นใหม่แทบมองไม่ออก เห็นชัดช่วงเตรียมท่า (~200 ms) กับช่วงหลังท่า (~900 ms) — กล่าวคือ "เปิดเป็นกริด/วงแหวน/ทรงกลมก่อน แล้วค่อยจาง" ไม่ได้เปลี่ยนจังหวะกลางท่า · กลุ่มน้ำ (#38) และกริดม่วงบางที่สุด · ผู้ตัดสินคือคุณเป้/Kittanate ว่าคุ้มกับ 4.55 MiB ไหม · ถ้าไม่คุ้ม ตัวที่เห็นต่างจากของเดิมน้อยสุดคือ `gridviolet` (818 KB) กับ `tide` (632 KB) — ถอดได้โดยลบรายการใน `MOVE_FLIP`
- **`lanternNight` สีไม่เข้า**: เสี้ยวม่วงขาวบนแสงโคมสีทอง (ภาพ 12) — คงไว้เพราะตามแผน (#32 ราตรี) และมองเห็น แต่ถ้า Kittanate เห็นว่าแปลก ถอด `lanternNight` ออกจาก MOVE_FLIP ได้
- สายตา: ตำแหน่งเป้าหมู่ในภาพ (3 ตัวเรียงเฉียงซ้อนกัน) เป็นที่ผมจำลองจากตำแหน่งยามา ไม่ใช่ทีมจริง 3 คน — ในทีมจริงที่ห่างกันกว่านี้ effect แต่ละตัวจะแยกกัน
- เวลา effect ตั้งจาก `contact` ของ harness (420 ms) ไม่ใช่เวลา impact จริงของแต่ละท่า — คลาดได้หลายสิบ ms
- เฟรมเวลาวัดใน headless Chromium เครื่องเดียว ไม่ใช่ GPU เก่า/Steam build/มือถือจริง · 390×844 ตรวจเฉพาะ scanBeam (ภาพ 21: effect อยู่รอบทีมยามา ไม่ล้นจอ)
- `restoreBackup`/ท่าที่ศัตรูใช้ในภาพ: ศัตรูเป็นวิญญาณธรรมดาที่ harness สุ่มมา (หน้าตาต่างกันระหว่างภาพเดิม/ใหม่) เล่นท่าบอสผ่าน `playBattleFx` ตรง
- 404 ในเอาต์พุต: ใน harness ช่วงเลือกตัวเลือกมี 404 จากไฟล์ตัวเลือกชั่วคราวของผมเอง (ลบทิ้งแล้ว ไม่มีใน commit) · การรัน final (perf, real game, 390, reduced, fallback) ไม่มี error นอกจากกรณีบล็อกไฟล์ตั้งใจ
- ยังไม่มีหน้าเครดิตในเกม (รอ Vera/Rae ตามรายงาน FX1)

## สิ่งที่ยังไม่ทำ
- ไม่ push branch / ไม่ merge (Dale) · นอกศึก (เลเวลอัป 56/5, ประตูวาร์ป 7, แสงเหนือ #8) ไม่ทำตามใบงาน · palmFromThrone / karmaFracture ไม่ส่ง (เหตุผลข้างบน) · ท่าบอสอื่นที่ใช้ธีมเดียวกันแต่ไม่อยู่ในตาราง (`spearRain`, `colMove6`, `colMove10` ฯลฯ) ไม่ใส่
