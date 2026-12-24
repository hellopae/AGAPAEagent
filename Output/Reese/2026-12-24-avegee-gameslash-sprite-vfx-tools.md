# เครื่องมือ sprite / VFX จาก gameslash 3 บทความ: มีอะไรนำมาใช้กับ AVEGEE ได้

ผู้จัดทำ: Reese | วันที่ค้น: 24 ธ.ค. 2569 | อ่านอย่างเดียว ไม่ได้ติดตั้งหรือรันโค้ดใด ๆ

## วิธีอ่านรายงาน

- **[repo]** อ่านจากไฟล์ใน repo หรือ GitHub API
- **[บทความ]** มาจากบทความ gameslash เท่านั้น
- **[ความเห็น]** ข้อเสนอของ Reese ยังไม่ได้ทดสอบ
- **[ไม่พบ]** หาไม่เจอในไฟล์ที่เปิดอ่าน

ข้อจำกัดของการตรวจ: หน้าเว็บถูกดึงผ่านเครื่องมือที่ให้โมเดลเล็กสรุปเนื้อหา ตัวเลขและสูตรระดับโค้ดจึงเป็นการถอดความ ไม่ได้ไล่ทีละบรรทัดด้วยตาเอง และบางไฟล์ยาวเกินจึงถูกตัด (README/tree ของ ASF, `gait_loop.py`, `cli_media.py`) ให้เปิดไฟล์ต้นทางยืนยันก่อนลอกค่าไปเขียนโค้ด

## 1. ตารางรวม

ดาว วันที่สร้าง และ push ล่าสุดมาจาก GitHub API [repo]

| เครื่องมือ | ผู้ทำ | สร้าง / push ล่าสุด | ดาว / commit | License โค้ด |
|---|---|---|---|---|
| [Agent Sprite Forge](https://github.com/0x0funky/agent-sprite-forge) (ASF) | 0x0funky | 23 เม.ย. / 24 ธ.ค. 2026 | 7,076 / 303 | MIT, "Copyright (c) 2026 0x0funky" |
| [pixelfx](https://github.com/patch-gg/pixelfx) | Patch | 30 ต.ค. / 13 พ.ย. 2026 | 13,972 / 10 | MIT, "Copyright (c) 2026 Patch" และ "(c) 2026 Hugo Duprez" |
| [beanfx](https://github.com/baenv/beanfx) | baenv ("bien") | 31 ต.ค. / 24 ธ.ค. 2026 | 89 / 63 | MIT |
| [spritefx](https://github.com/HoangLong256/spritefx) | Long Nguyen | 29 ต.ค. / 3 พ.ย. 2026 | 41 / 7 | MIT |
| [sprite-lift](https://github.com/PIXLORA-IO/sprite-lift) | PIXLORA | 23 ธ.ค. / 23 ธ.ค. 2026 | 0 / 8 | MIT, "Copyright (c) 2026 PIXLORA" |

### สิทธิ์ใช้ผลงานในเกมที่ขาย

- **ASF** [repo] "The MIT license below covers this repository's code and documentation." / "It does not cover what you generate with it." / "Images and videos from an image or video model are subject to that provider's terms" / "Do not trace or prompt for characters or people you do not own."
- **pixelfx** [repo] "MIT, code and effects. Use them in anything, commercial included." ฟอนต์ Patch Pixel ใน `gallery/fonts` ไม่อยู่ใต้ MIT ส่วน `sim.js` ดัดแปลงจาก Hugo Duprez และ `act.js` จาก Hollow Crown (rehan-remade) ตาม `NOTICE.md`
- **beanfx, spritefx, sprite-lift** [repo] เป็น MIT ส่วนข้อความเฉพาะเรื่องสิทธิ์ของภาพที่สร้างออกมา [ไม่พบ] ในไฟล์ที่อ่าน spritefx ระบุว่าไม่มีภาพของบุคคลที่สามรวมอยู่
- [ความเห็น] ถ้า copy โค้ดเข้าเกม ให้ใส่ข้อความ copyright และ MIT ไว้ในไฟล์ third-party notices ของเกม ASF แนะนำเพิ่มว่าถ้า render จาก pixelfx ให้เก็บ `CREDITS.txt` และให้เครดิต pixelfx ในเกม (`THIRD_PARTY_NOTICES.md`)

### สิ่งที่ต้องใช้

| เครื่องมือ | Runtime | ต้องใช้ image gen / API | Claude Code | ส่งภาพออกนอกเครื่อง |
|---|---|---|---|---|
| ASF | Python 3.10+, numpy, Pillow, scipy; ffmpeg 5.1+ (วิดีโอ); Blender 4.2+ (HD-2D, side view) | ใช้เมื่อสร้างภาพ: API key (OpenAI, Gemini, xAI, BytePlus, fal) หรือ Codex/Antigravity/Grok CLI ส่วนวิดีโอไม่ใช้ Codex | ได้ | ได้ ตอนสร้างภาพ (prompt + reference ไปยังผู้ให้บริการ) สคริปต์ตัด/QC ทำงานกับภาพเดิมได้ (`art_source: existing`) |
| pixelfx | Node 18+ ไม่มี dependency; ffmpeg เฉพาะทำ GIF/MP4 | ไม่ใช้ | ได้ (skill) | ไม่ เว้นแต่สั่ง publish ขึ้น Patch |
| beanfx | Rust + cargo | ไม่ใช้ image model (วาดด้วยโค้ด) | ได้ | โหมดปกติค้นเว็บ; `--fast` ข้าม; build ครั้งแรกดึง crate |
| spritefx | Python 3.11+, numpy, Pillow, jsonschema ไม่ต้องใช้ GPU | ไม่ใช้ | ได้ | ไม่พบการอัปโหลดในเอกสาร (ไม่ได้ตรวจโค้ด Python) |
| sprite-lift | Node 18+, pngjs, commander | ไม่ใช้ | เป็น CLI เรียกจาก agent ได้ (ไม่มี SKILL.md) | README ระบุว่าทำงาน offline |

## 2. Agent Sprite Forge

### ทำอะไรได้

สร้างภาพต้นแบบตัวละคร (master still), ชุดท่าจากวิดีโอ, sprite sheet ของ FX/prop, แผนที่แบบแยกชั้น และเกมตัวอย่างบนเบราว์เซอร์ 3 แบบ [repo]

### เทคนิคตัดพื้นหลัง (`shared/forge_matte.py`, `references/matte.md`, `processing.md`)

- สี key: magenta #FF00FF เป็นหลัก ตัวละครโทนม่วง/ชมพูใช้เขียวหรือน้ำเงิน
- **ประเมินสี key จริงจากภาพ** ไม่เชื่อว่าเป็น #FF00FF: เอาวงขอบกว้าง 8 px, เลือกพิกเซลที่ห่างจาก key ที่สั่งไม่เกิน 160 (ต้องมีอย่างน้อย 12%), หา median, แล้วหา median อีกรอบจากพิกเซลห่างไม่เกิน 48; ถ้า dominance ต่ำกว่า 60 ให้ถอยไปใช้ค่าที่สั่ง
- dominance ของ magenta = `min(R,B) - G`
- soft matte: เทียบสีในสเปซ `(Y, sqrt(w)·Cb, sqrt(w)·Cr)` แบบ BT.601; background ที่ระยะ ≤ 18 (`t_bg`), เขตผสมถึง 40 (`t_fg`); ภาพนิ่งใช้ `w_chroma=1.0`; ค่า alpha ได้จากการ project สีพิกเซลลงบนเส้น "สี key ถึงสีเนื้อข้างใน" แล้ว snap ด้วย `(a-0.04)/(0.96-0.04)`
- unmix สีขอบ: `F = (C - (1-a)·K) / a`
- despill: `excess = dominance`; พิกเซลที่ excess > 12 ให้ลบ excess ออกจาก R และ B; โหมด `edge` ทำเฉพาะแถบติดพื้นโปร่ง (รัศมี 1-3 px), โหมด `all` ทำทั้งตัว ใช้เมื่อสีตัวละครมีสีโทน key ไม่เกิน 0.5%; `_clamp_excess` ชดเชยความสว่างคืน
- ตัวตัดแบบเก่า: ระยะ RGB จาก magenta ≤ 100 ลบทุกที่, ≤ 150 ลบเฉพาะที่ต่อกับขอบภาพ
- เก็บกวาด: alpha ≤ 4 ตั้งเป็น 0; เกาะจางที่ไม่มีพิกเซล alpha ≥ 32 ในระยะ 2 px ถูกลบ; รูปิดสี key ข้างในถูกเจาะ
- ปกป้องสีออกแบบ: `--protect-color` ระยะ OKLab 0.03 (ม่วงอ่อน เช่น #b43cc8 เสี่ยงหายเมื่อใช้ magenta)
- เกณฑ์ QA: พิกเซลทึบสี key (alpha ≥ 128, ระยะ RGB ≤ 48) = 0; รูสี key ขนาด ≥ 16 px = 0; วงขอบนอกติดสี key ≤ 1%

### จัดเฟรมให้ขนาดและจุดเท้าเท่ากัน (`processing.md`, `scale_frames.py`)

- วัดรูปทรงเฉพาะ alpha > 16; connected components แบบ 8 ทิศ; ค่าเริ่มต้นเก็บทุก component (ตัวกรอง "เอาชิ้นใหญ่สุด" ทำให้อาวุธ/FX ที่แยกตัวหาย)
- เส้นพื้น = ขอบล่างของแถวต่ำสุดของ component หลัก (หอกที่ถือไม่ทำให้เท้าเลื่อน)
- แถบรองรับ = `max(2, 4% ของความสูง)`; anchor มีแบบ feet (median ของคอลัมน์รองรับ), stance (กึ่งกลางช่วงรองรับ), centroid, กำหนดเอง
- **scale เดียวต่อตัวละคร** = `ความสูงเป้าหมาย / ความสูงตัวในท่ายืนกลาง`; ห้าม crop หรือ resize ตาม bbox ของแต่ละเฟรม
- `--root-lock torso-x`: แถบลำตัว 40-60% ของความสูง, เลือกคอลัมน์ที่เติมเต็ม ≥ 80% ของแถว, เอาช่วงกว้างสุด, หา centroid; `dx = (torso_ref - torso_i) × scale`
- `--row-baseline`: ใช้เส้นพื้นต่อแถวของ sheet เพื่อรักษาการเด้ง/กระโดด
- ย่อภาพแบบ area filter บน premultiplied alpha และตรึง grid ให้ anchor ลงขอบพิกเซลพอดี (ทุกเฟรมใช้ phase เดียว) ไม่ upscale

### ตรวจคุณภาพเฟรม (`sheet_qc.py`)

- **identity_residual**: ตัดแถบหัว 35% บนของเฟรมแรก/master ย่อเหลือสูง ~32 px, เลื่อนค้น ±15%, ลอง 11 scale (0.90-1.10), วัดค่าเฉลี่ยผลต่าง premultiplied RGB; เตือนเมื่อเฟรมใด > 1.5 เท่าของ median
- **torso_drift**: เตือนเมื่อ max-min ของ torso x > 2 พิกเซลเกม
- **ขาสลับ**: เทียบเฟรม i กับ i+n/2 ว่าขาที่นำสลับกันหรือไม่ (จับกรณีครึ่งรอบซ้ำ)
- **spill ข้ามช่อง**: component ≥ 64 px ที่ล้ำเส้นช่อง = fail; ของที่ใกล้ขอบช่องกว่า 15% = warn
- เกณฑ์อื่น: ความแปรผันความสูง ≤ 0.08, การกระจาย anchor y ≤ 0.05, ความสูงเพี้ยนจาก profile ≤ 0.08
- ผู้ทำระบุเองว่าตัวเลขจับได้แค่อาการ ไม่รับรองกายวิภาคหรือการเคลื่อนไหว

### Prompt (`prompt-rules.md`, `action-recipes.md`, `plan_guide.py`)

- อนุมัติ master ก่อน; แนบรูปเรียงลำดับ: รูปแรกคือตัวตน รูปสองคือ style/สเกล
- บอกทิศหัน 3 แบบ; กำหนดกรอบเป็น % จากขอบ canvas; สั่ง "solid flat pure magenta #FF00FF" และ "solid, fully opaque pixels"; ห้ามข้อความ/กรอบ/grid
- ข้อความจากต้นทาง: "Image 1 is the exact character identity and art reference.", "Change only the pose in each cell", "Never zoom or resize a pose to fill its cell."
- สำหรับฮีโร่: วาดเฉพาะตัว "no slash arc, weapon trail, muzzle flash" แล้วทำ effect แยก
- แก้ภาพเกือบดีด้วยการ edit ทีละอย่าง ไม่สุ่มใหม่
- แนบภาพ guide (ไม่ให้วาดเส้นตาม): ช่องเว้นขอบ, กล่องปลอดภัยเว้น 15%, เส้นพื้นดำ, ขีด root ตำแหน่งคงที่, โครงขา NEAR สีส้ม / FAR สีน้ำเงิน; ระบุขา NEAR/FAR แทนซ้าย/ขวา

### ทำ loop (`gait_loop.py`, `scene_motion.py`)

- หารอบจากเมทริกซ์ระยะ L1 ระหว่างเฟรม (ให้น้ำหนักทั้งตัว:ขา:gradient ขา = 1:2:1); คะแนนหน้าต่าง = seam + 0.5·|ln wrap| + drift%/10 + asymmetry
- idle ใช้ pose + 0.5·velocity ≤ 1.0; ถ้าไม่ปิดรอบใช้ pingpong; ท่าเดินไม่ใช้ pingpong
- น้ำ/ไฟ: เล่นไปข้างหน้าอย่างเดียว ต่อรอบด้วย crossfade K=16 เฟรม น้ำหนักหัว `smoothstep((j+1)/(K+1))` ต้องมีต้นทาง ≥ 2K+2 เฟรม

### แผนที่ น้ำ และการบัง

- ลำดับ: ผัง (สีแบน) → วาดพื้นทีละผืนซ้อนขอบ (พื้นห้ามมีของตั้ง) → วาด "ของ" บนสีพื้นเดียว สเกลเดียวต่อ sheet → ตัด → วาง (`top-down.md`)
- ของแต่ละชิ้นมีจุดฐาน; ลำดับความลึกตามฐาน; collision เป็นข้อมูลแยก (ครึ่งกว้าง + ความลึก); ด่านเช็กว่าเดินถึงได้
- `extract_prop_pack.py`: anchor วัดจากแถบล่าง 25%; footprint แนะนำ = ความกว้างฐาน, ลึก = กว้าง × 0.5
- น้ำบนภาพนิ่ง (`build_motion_mask.py`, `scene_motion.py`): จากคลิป หาพิกเซลขยับ (luma หลัง blur 3×3 ต่างสูงสุด-ต่ำสุด > 10, ตัดจุด < 16 px) สร้าง mask ขอบ feather ด้วย smoothstep, มี core ป้องกันบังคับ 0; ผสม `(plate×(255-m) + frame×m)/255`
- shader น้ำไหล (`top-page/shaders.js`, WebGL2): flow map ให้ทิศต่อช่อง; สอง phase `fract(t×0.11)` และ `+0.5` เลื่อน texture ระดับน้ำ สลับด้วย threshold + noise; สีเป็นขั้น; ฟองริมฝั่งจากระยะถึงชายฝั่ง; คลื่นสะท้อนจาก sine 2 ตัว
- หญ้าไหว: `smoothstep(.40,.92, noise_ใหญ่×.74 + noise_เล็ก×.32)` เป็นลมกระโชก + sine ต่อชิ้น; แหวกเมื่อเดิน `f = max(0, 1 - r/17)`

### ข้อจำกัดที่ผู้ทำยอมรับ [repo]

- สคริปต์ไม่ตัดสินคุณภาพงานศิลป์ คนต้องตรวจ
- image-to-video เพี้ยนที่แขนขาเร็วและท่ากระโดด ต้องถ่ายซ้ำบ่อย
- เกมตัวอย่างทดสอบบน Windows เครื่องเดียว (RTX 4090) Chrome/Edge เท่านั้น ไม่ได้ทดสอบ Mac, Safari, มือถือ
- `docs/worlds-2026-12-24.md`: agent ยังต้องแต่งภาพด้วยมือและเขียนสคริปต์เอง "The tools alone did not produce the worlds."
- ผลวัด matte จากคลิปเดียว; key เขียว/น้ำเงินและภาพไม่มีเส้นขอบทดสอบเฉพาะข้อมูลสังเคราะห์
- ตัว export ไป engine (0.4.0) ไม่ได้ทดสอบ import จริง

### ความเสี่ยง

- `cli_media.py` เรียก `codex exec` แบบ `--sandbox read-only --ignore-user-config --ephemeral` ไม่พบ flag ข้ามการอนุมัติแบบ "dangerously" ในส่วนที่อ่าน (ไฟล์ถูกตัด อ่านไม่ครบ)
- เส้นทาง agy ใช้ `--mode accept-edits` และจำกัดเว็บด้วยคำสั่งใน prompt เป็นหลัก; การบังคับห้าม tool เป็นแบบ kill เมื่อพบ event
- เส้นทาง API มีค่าใช้จ่าย; ทุกเส้นทางส่ง reference art ให้ผู้ให้บริการภายนอก
- เวอร์ชัน 1.0 ออกวันที่ค้น (24 ธ.ค.) สูตรเรียก CLI ทดสอบกับ CLI ปลอมใน repo

### บทความเทียบกับ repo

- ตรง: ดาวเกิน 7,000, MIT, v1.0 วันที่ 24 ธ.ค., เวลา 36/35/37 นาที, ~2 ชม. และ 4 ชม. 20 นาที
- ระวังสับสน: 136 ภาพ + 19 คลิป เป็น "harbour street with its boss" (~2 ชม.) คนละฉากกับท่าเรือหิมะ 35 นาที ซึ่งใช้ 26 ภาพ + 2 คลิป
- "วาง prompt เดียวได้เกม" เกินกว่าที่บันทึกทดสอบรองรับ เพราะ agent ยังแก้งานมือและเขียนสคริปต์เพิ่ม
- ในเนื้อหาบทความที่ดึงได้ [ไม่พบ] ข้อจำกัดเรื่องทดสอบเฉพาะ Windows/Chrome/Edge

## 3. pixelfx

- **ทำอะไร** [repo] effect 244 แบบ (21 หมวดตาม README; SKILL.md บอก 20) เขียนเป็น JS ใช้ใน canvas ได้ตรง หรือ export sheet PNG + JSON แบบ Aseprite (มี fps, loop, pivot)
- **ใช้ในเกม**: `createFx(effect, {x,y})` → `fx.update(dt)` → `fx.draw(frame,"back"/"front")` → composite เป็น ImageData → ขยายด้วย `image-rendering: pixelated`
- **เทคนิค**: สอง buffer (สีทึบ + แสง additive); ramp สีมืดไปสว่าง; dither Bayer 4×4; สุ่มด้วย seed เท่านั้น ห้าม `Math.random()`; loop ด้วย `cycle`, `loopNoise`, `tileFbm`, `sin(phase×TAU×n)`; one-shot ต้องจบด้วยเฟรมว่าง
- **จังหวะท่าไม้ตาย**: เข้าเร็วออกช้า (`outQuart`/`outExpo`), เฟรมขาว 1-2 เฟรม, ตั้งท่าก่อน t=0, เปลี่ยนท่าตอนปล่อย, หยุดเฟรมตอนโดน (สูงสุด ~0.2 วินาที), เป้าหมายตอบสนอง, ฟื้นท่า
- **น้ำ/ลาวา**: หมวดน้ำมี 12 ไฟล์ (waterfall, whirlpool, wave-crash, ripples ฯลฯ) หมวดไฟ 12; **ไม่มีลาวา**
- **ข้อจำกัด**: เป็นสไตล์พิกเซล; repo ใหม่ (10 commit)
- **ความเสี่ยง**: SKILL.md มีขั้นตอน publish เกมขึ้น Patch (ติดตั้งด้วย `curl | sh`, login, publish สาธารณะ) เอกสารระบุว่าต้องได้รับอนุมัติจากผู้ใช้ก่อน; `package.json` ไม่มี dependency และไม่มี postinstall (devDependency: esbuild); ไม่พบ hooks ใน tree; ดาว 13,972 บน repo 10 commit ไม่ควรใช้เป็นหลักฐานคุณภาพ
- **บทความเทียบ repo**: 244 และ MIT ตรง; บทความเตือนเรื่องฟอนต์แล้ว แต่ในส่วนที่ดึงได้ไม่ได้กล่าวถึงเครดิต Hugo Duprez / Hollow Crown

## 4. beanfx

- **ทำอะไร** [repo] พิมพ์บรรยายหรือแนบภาพอ้างอิง ได้โปรแกรม Rust ที่วาด effect แล้ว export sheet + JSON + GIF + หน้า HTML; สไตล์ indexed (พิกเซลคม สีน้อย) หรือ soft (bloom, haze)
- **วิธี**: brief 6 บรรทัด → วาดเฟรม peak ก่อน → เฟรมที่เหลือ → ตรวจ → แก้ 1 รอบ
- **กฎฝีมือ** (`craft.md`): เฟรมขาว 1-2 เฟรม; เฟรมท้ายเหลือพิกเซล ≤ 5% ของ peak; ท่าชาร์จต้องเห็นแกนร้อนตั้งแต่เฟรม 0; ถ้ากระตุกใช้ 24-30 fps; ของซ้ำมี 3 ขนาด; วัสดุละ 3-5 โทน; glow gain 0.6/1.0/1.3; ตรวจที่ 1×
- **เวลา** (ผู้ทำวัดครั้งเดียวต่อชิ้น): ดราฟต์แรกเฉลี่ย ~8 นาที
- **ข้อจำกัด**: ตรวจจาก preview เท่านั้น ไม่ได้ทดสอบในเกม
- **ความเสี่ยง**: `setup.sh` ไม่พบ eval หรือ curl ที่ถูกรัน; `cargo build` ดึง crate (serde_json, png, gif, ndarray, libm); ตัวเลือก `--pixelfx` ทำ `git clone` แบบไม่ pin commit; repo เล็ก
- **บทความเทียบ repo**: ตรง แต่ "AI วาดให้" หมายถึงเขียนโค้ดวาด ไม่ใช่ image model จึงไม่กินโควตา ImageGen

## 5. spritefx

- **ทำอะไร** [repo] Claude เขียน JSON spec แล้ว Python render, ล็อก palette, ตรวจ และส่งออก strip + JSON + `_add`/`_base`/`_emissive`
- **เทคนิค**: เวลาเป็น tick 30 fps แบ่ง phase (เฟรมมืดตัดกัน → flash → peak → decay → linger); ค่า 0-1 เลือกขั้น ramp `floor(v×K)` มี hysteresis 0.2 ขั้นกันแถบสีสั่น; alpha 0/255 เท่านั้น ให้สลายรูปทรงแทนการจาง
- **ขนาด/เวลา**: hit 16-32 px 100-400 ms; ระเบิด/slash 32-64 px; aura 96-192 px; flash 33-100 ms; ควันยาว 1.5-2 เท่าของไฟ
- **slash**: พระจันทร์เสี้ยว หัวกว้างหางเรียว เต็มรูป 1-2 เฟรม โต 2-3 เฟรม แตกสลาย 4-5 เฟรม
- **น้ำ**: layer `water` เป็น FLIP fluid วาดเป็น metaball ขอบแข็ง; `stream` เป็นสายน้ำวิถีโค้ง; ไม่มีลาวา
- **loop**: noise เดินเวลาเป็นวงกลม (`loop_ticks`); flow ใช้สอง phase ห่างครึ่งรอบ
- **audit ที่น่าลอก** (`verify.md`): peak เริ่ม ≤ 35% ของเวลา; decay ≥ 1.5 × rise; เฟรมสุดท้าย 0 พิกเซล; seam ≤ 1.5 × median; pops ≤ 0.25; flicker ≤ 0.08; สีรวม ≤ 12 ต่อ sheet, ≤ 6 ต่อ layer; orphan = 0; speckle ≤ 10%; แกนสว่างกว่าขอบ ΔL ≥ 0.15; อ่านออกบนพื้น #1a1220 / #808080 / #d8d0bc อย่างน้อย 2 ใน 3; กะพริบ ≤ 3 ครั้ง/วินาที (WCAG 2.3.1)
- **ข้อจำกัด**: เกณฑ์ 4 ค่าปรับเทียบจากการวัด ที่เหลือผู้ทำระบุว่าเป็นค่าเสนอรอบแรก; ประเมินตัวเอง 20-45 นาทีต่อ effect
- **ความเสี่ยง**: repo เล็ก 7 commit ไม่ได้ตรวจโค้ด Python
- **บทความเทียบ repo**: "ชุดตามอาวุธ" มีเป็นตัวอย่าง prompt ("A slash, hit and trail set for my greatsword") แต่ README ไม่ได้บรรยายระบบเฉพาะสำหรับอาวุธ

## 6. sprite-lift

- **ทำอะไร** [repo] แยกชิ้นจาก sheet หรือภาพฉากเป็น PNG พื้นใส พร้อม manifest, overlay, contact sheet
- **โหมด sheet**: หา bucket สี 5-bit ที่พบมากสุดใน 92% กลางภาพ, median ±14, ระยะ RGB 26 เป็นพื้นใน (พื้นที่ ≥ 300 px), 28 เป็นขอบนอก; ลบเส้น grid; 8-connected; กรองข้อความ/เส้น/ชิ้น < 80 px; เจาะ pocket (ระยะ 22, พื้นที่ ≥ 24, fill ≥ 0.4, ระยะเฉลี่ย ≤ 14.5); รวมชิ้นบริวาร (พื้นที่ ≤ 25% ของชิ้นหลัก ห่าง ≤ 5 px); เรียงตามแถว
- **โหมดฉาก** (เมื่อชิ้นใหญ่สุดกิน ≥ 30%): flood จากขอบ (ต่างจากเพื่อนบ้าน ≤ 10); หาเส้นขอบด้วย black-hat (blur sigma 1, closing 7×7, > 28); ความหนาแน่นในกล่อง 41×41 > 0.10 เป็นวัตถุ; พื้นที่ ≥ max(800, 0.08%)
- **ข้อจำกัด**: alpha เป็น 0/255 เท่านั้น **ไม่มี anti-alias และไม่มี despill**; ชิ้นที่แตะขอบภาพถูกทิ้ง; ค่าในโหมดฉากปรับไม่ได้; ไม่มีการเติมพื้นหลังที่ถูกของบัง
- **ความเสี่ยง**: repo อายุ 1 วัน 0 ดาว; README ให้ใช้ `npx sprite-lift` แต่ **registry.npmjs.org ตอบ 404 และค้นใน npm ไม่พบชื่อนี้ (ตรวจ 24 ธ.ค.)** ห้ามรัน `npx sprite-lift` เพราะถ้ามีคนอื่นจองชื่อนี้ภายหลัง คำสั่งจะรันโค้ดของคนนั้น; `package.json` มี `prepare` ที่สั่ง build ตอน `npm install`
- **บทความเทียบ repo**: 91 ชิ้นและ 40 pocket ตรงกับ demo ของผู้ทำเอง; บทความแนะนำให้ clone (ปลอดภัยกว่า npx); ในส่วนที่ดึงได้ไม่ได้บอกเรื่องขอบ binary และอายุ repo

## 7. ข้อเสนอสำหรับ AVEGEE [ความเห็น ยังไม่ได้ทดสอบ]

ไม่ได้เปิดโค้ด AVEGEE ในรอบนี้ จึงยังไม่ได้เทียบว่าเครื่องมือในโปรเจกต์ทำข้อไหนอยู่แล้ว

**ควรทำก่อน (เขียนเอง ไม่ต้องติดตั้งอะไร ไม่กินโควตา Codex)**

1. ตัดพื้นหลัง: ประเมินสี key จากขอบภาพจริง → soft alpha → unmix → despill เฉพาะแถบขอบ → ตรวจตัวเลข 3 ข้อ (พิกเซลทึบสี key = 0, รู = 0, วงขอบติดสี ≤ 1%) และดูบนพื้นสว่าง/มืด ทำบน PNG ต้นฉบับก่อนแปลง webp
2. จัดเฟรม: scale เดียวต่อตัวจากท่ายืน, ตรึง anchor ที่เท้า/ลำตัว, ไม่ crop ตาม bbox รายเฟรม, ย่อแบบ premultiplied
3. สคริปต์ QC: head residual, torso drift, ความสูงแปรผัน, ภาพ onion skin ก่อนส่งคุณเป้
4. เพิ่มในใบงาน Codex: ภาพ guide (เส้นพื้น, ขีด root, กรอบ 15%), "Change only the pose", "Never zoom or resize", ไม่วาด effect ติดตัว, แก้ด้วย edit ทีละข้อ

**ควรลองแบบจำกัดวง**

5. pixelfx: copy เฉพาะ `src/core` กับ effect ที่ใช้ ลองกับท่าไม้ตาย 1 ท่าว่าเข้ากับสไตล์ภาพหรือไม่ เอาแนวคิด hit-stop และเฟรมขาวไปใช้ได้แม้ไม่ใช้โค้ด ห้ามให้ agent รันขั้นตอน publish
6. น้ำ/ลาวา: เขียนเองตามหลัก flow สอง phase + ฟองจากระยะชายฝั่ง + palette เป็นขั้น (ลาวาคือเปลี่ยน ramp และลดความเร็ว) โดยจำกัดด้วย mask
7. spritefx: ยืมรายการ audit มาตรวจ effect ทุกชิ้น โดยเฉพาะกะพริบ ≤ 3 ครั้ง/วินาที และการอ่านออกบน 3 พื้น (เกณฑ์สีน้อยเป็นของสไตล์พิกเซล ไม่จำเป็นต้องใช้)

**ยังไม่แนะนำ**

- ติดตั้ง ASF ทั้งชุด: เส้นทางทำท่าจากวิดีโอต้องใช้ Grok หรือ API วิดีโอ ซึ่งไม่ตรงกติกา Codex ImageGen
- ใช้ sprite-lift ตัดรั้ว/ต้นไม้จากภาพแผนที่: ออกแบบมาเพื่อ sheet, ขอบแข็ง ไม่เติมพื้นด้านหลัง และไม่มีอะไรยืนยันว่าแยกของในภาพวาดซับซ้อนได้
- beanfx: ต้องติดตั้ง Rust เพิ่ม ได้ประโยชน์ซ้อนกับ pixelfx/spritefx

หมายเหตุเรื่องตัดของจากแผนที่: ไม่มีเครื่องมือใดในชุดนี้ตัดของออกจากภาพที่วาดรวมไว้แล้วพร้อมเติมพื้นข้างหลัง วิธีของ ASF คือวาดพื้นกับของแยกกันตั้งแต่ต้น

## แหล่งอ้างอิง

บทความ
- https://gameslash.app/item/agent-sprite-forge-1-0-playable-2d-games
- https://gameslash.app/item/free-pixel-effect-skills-claude-code-pixelfx-beanfx-spritefx
- https://gameslash.app/item/pixloras-free-sprite-lift-tool-cuts-91-transparent-sprites-from-one-game-art-ab4e7321

Agent Sprite Forge (ฐาน: https://github.com/0x0funky/agent-sprite-forge/blob/main/)
- README.md, LICENSE, THIRD_PARTY_NOTICES.md, docs/worlds-2026-12-24.md, releases/tag/v1.0.0
- shared/forge_matte.py
- skills/video2dsprite/: SKILL.md, references/matte.md, references/finishing.md, scripts/gait_loop.py
- skills/generate2dsprite/: SKILL.md, references/{processing,prompt-rules,action-recipes,frames-and-clips}.md, scripts/{sheet_qc,scale_frames,plan_guide}.py
- skills/generate2dmap/: SKILL.md, references/top-down.md, assets/top-page/shaders.js, scripts/{build_motion_mask,scene_motion,extract_prop_pack}.py
- skills/generate2dmedia/: references/cli-routes.md, scripts/cli_media.py

อื่น ๆ
- https://github.com/patch-gg/pixelfx (README.md, NOTICE.md, LICENSE, package.json, skills/pixelfx/SKILL.md, docs/AUTHORING.md)
- https://github.com/baenv/beanfx (README.md, LICENSE, plugins/beanfx/skills/beanfx/{SKILL.md,craft.md,setup.sh,kit/Cargo.toml})
- https://github.com/HoangLong256/spritefx (README.md, SKILL.md, LICENSE, references/{spec,craft,verify}.md)
- https://github.com/PIXLORA-IO/sprite-lift (README.md, LICENSE, package.json, src/core/scene.ts)
- https://registry.npmjs.org/sprite-lift (404)
