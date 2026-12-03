# 📋 BACKLOG — งานมอบหมายของทุก Agent

> จัดทำโดย Senior Architect (Fable 5) เมื่อ 5 ก.ค. 2026 — Opus 4.8/Claudy เป็นผู้รัน
> กติกา: ทำตามลำดับ Priority | งานเสร็จ = ติ๊ก ✅ + ใส่วันที่ + path ผลงาน | รีวิวทุกสัปดาห์ด้วย skill `weekly-review`
> P0 = ทำทันที | P1 = สัปดาห์นี้ | P2 = เดือนนี้ | P3 = เมื่อมีเวลา/รอเงื่อนไข

---

## 🔥 P0 — งานค้างที่ต้องปิดก่อนทุกอย่าง

- [x] **🔴 P0 (เปิด-ปิดวันเดียว 10 ก.ย. 2569): "hook ตัวที่ 2/3 ไม่ยิง" — ✅ พิสูจน์แล้วว่า ไม่ใช่บั๊ก**
  Dale รายงานว่า `.gate-state.json` ค้าง 29 ก.ค. และ `.skill-state.json` ไม่มีไฟล์เลย แล้วตั้งสมมุติฐานว่า
  hook หลายตัวใน block เดียวแย่ง stdin กัน → ตัวหลังได้ของว่าง
  **Claudy ทดสอบจริงแล้ว สมมุติฐานนี้ผิด** (10 ก.ย. 2569 — ใช้เวลา ~25 นาที)
  - ใส่ตัวบันทึก `scripts/hook-log.mjs` เข้าทั้ง 4 hook (บันทึก hook/mode/**จำนวนไบต์ที่อ่านจาก stdin**/pid/session)
    อ่านผลด้วย `node scripts/hook-log-report.mjs`
  - รัน `claude -p` จากโฟลเดอร์โปรเจกต์ 2 ครั้ง (ครั้งที่ 2 delegate `libby-index` จริง) ผล:
    **hook ยิงครบทุกตัวทุก block และทุกตัวอ่าน stdin ได้ครบเท่ากัน** —
    `PreToolUse` gate 660 ไบต์ + status 660 ไบต์ · `SubagentStop` gate 738 + status 738 · `Stop` gate + skill 613/869
  - **`.gate-state.json` และ `.skill-state.json` ถูกเขียนใหม่จริงทั้งคู่** และ hook-skill เด้งถามเรื่องเก็บ skill ตามที่ออกแบบ
  - เหตุที่ state ค้าง 29 ก.ค.: **บนแมคเครื่องนี้ไม่มี session ที่เปิดจากโฟลเดอร์โปรเจกต์เลยตั้งแต่ 29 ก.ค.**
    (`~/.claude/projects/-Users-agapae-Documents-Work-PAE-Claude-AGAPAE-Agent/` มี transcript แค่ 2 ไฟล์ = เทสต์ของวันนี้
    ขณะที่โฟลเดอร์ของ session ที่เปิดจาก home มี 22 ไฟล์เฉพาะเดือน ก.ย.)
    → **นี่คืออาการเดียวกับ P0 ที่ปิดไป 1 ส.ค. ไม่ใช่บั๊กตัวใหม่** — เปิดจาก home = ไม่โหลด `.claude/` = ไม่มี hook เลย
    _(commit รูปแบบ `worklog: <Agent> — …` ที่มีในวันที่ 8 และ 10 ก.ย. แสดงว่า hook ทำงานอยู่ที่อื่นที่ไม่ใช่แมคเครื่องนี้
    น่าจะเป็น session จากเว็บ/cloud ซึ่งมีไฟล์ระบบของตัวเอง — ข้อนี้เป็นสมมุติฐาน ยังไม่ยืนยัน)_
  - **สรุปที่ต้องจำ:** ผลของ Dale ถูกในแง่ "gate ไม่ได้บังคับอะไรจริงในช่วง 6 สัปดาห์ที่ทำงานจาก home"
    แต่ **สาเหตุที่เขาเดาผิด** และ **ไม่มีอะไรต้องแก้ในโค้ด** — ห้ามเสียเวลารื้อ `hook-chain.mjs` ตามข้อเสนอเดิม
  - ✅ ทางแก้ที่ทำแล้ว: เพิ่มฟังก์ชัน `agapae` ใน `~/.zshrc` — พิมพ์ `agapae` แล้วมันจะ `cd` เข้าโฟลเดอร์
    แล้วเปิด `claude` ให้เอง (แก้ที่ต้นเหตุคือความเคยชิน ไม่ใช่ที่โค้ด hook)
  - ตัวบันทึกยังอยู่ในระบบ ไม่มีต้นทุน (append บรรทัดเดียว, `.hook-log.jsonl` gitignore)
    ถ้าสงสัยว่า hook ไม่ทำงานอีก ให้รัน `node scripts/hook-log-report.mjs` ก่อนตั้งสมมุติฐานใด ๆ

- [x] **🔴 hook ไม่ยิงเมื่อเปิด session จากนอกโฟลเดอร์โปรเจกต์** ✅ ปิด 1 ส.ค. 2569
  **สรุปที่ Kittanate ตัดสิน:** เปิด Claude Code จากโฟลเดอร์นี้ตรง ๆ แล้วไม่มีปัญหา —
  ไม่ต้องแก้ให้ hook ทำงานข้าม cwd · **กติกาถาวร: เปิด session จาก `AGAPAE Agent/` เสมอ**
  (ถ้าวันไหนเปิดจากที่อื่นแล้วเจออาการเดิม = เปิดใหม่จากโฟลเดอร์นี้ ไม่ต้องไล่ดีบัก)
  _หมายเหตุตามจริง: ปิดด้วยการยืนยันจาก Kittanate ไม่ได้รันงานทดสอบ delegate ใหม่ในวันปิด_
  _(รายละเอียดอาการเดิมเก็บไว้ด้านล่างเป็นบันทึก)_
  อาการ: `.claude/agents/` ไม่ถูกโหลด → เรียก `subagent_type` จริง (เช่น `vera-design`) ไม่ได้เลย
  → ต้อง delegate ผ่าน `general-purpose` ซึ่งไม่อยู่ใน MAP ของ hook → **worklog/status/Firestore/push ไม่ทำงานทั้งสปรินต์**
  หลักฐาน: งาน MiroFish 30 ก.ค. หายจาก `worklog.json` ทั้งชุด (entry ล่าสุดค้างที่ 29 ก.ค.) —
  Vera เจอตอนสำรวจ dashboard · Dale และ Chris ยืนยันซ้ำ · ซ่อมย้อนหลังด้วยมือแล้ว 13 entry (31 ก.ค.)
  **นี่คือสาเหตุเดียวกับที่ P0 "ทดสอบ agent ใหม่ 3 ตัว" ข้างล่างยังปิดไม่ได้** — ไม่ใช่ปัญหาคนละเรื่อง
  → ทางแก้ที่ต้องทำ: เปิด Claude Code จากโฟลเดอร์นี้ตรง ๆ แล้ว delegate 1 งานด้วย `subagent_type` จริง
  เพื่อยืนยันว่า hook ยิง · ถ้าต้องรันจากที่อื่นเป็นประจำ ให้ Dale หาทางให้ hook ทำงานได้โดยไม่พึ่ง cwd

- [x] ~~**แท็บ Meeting — บันทึกการประชุมบน dashboard**~~ ❌ **ยกเลิกทั้งชุด 8 ส.ค. 2569 (Kittanate สั่ง)**
  เหตุผล: ไม่เอาโหมดที่ให้ agent ถกเถียงกัน — กลับไปใช้แบบเดิมคือ **Claudy มอบหมายงานตามความเหมาะสม แล้วสรุปผลงาน**
  ถอดออกแล้ว: `scripts/build-meeting.mjs` · `meetings.json` · แท็บ Meeting + การ์ด Meeting ใน Widgets (`index.html`)
  · ชิป "⚖ ประชุม" ใน Work Log · หัวข้อใน `scripts/README.md`
  เหลือไว้: เอกสารงานเดิมใน `Output/` (เป็นผลงานจริงของทีม) · โค้ดเก่าอยู่ใน git history
  ค้าง: doc Firestore `agents/meetings` ไม่มีอะไรอ่านแล้ว ลบทิ้งได้เมื่อสะดวก
  _(บันทึกเดิมตอนสร้างเก็บไว้ด้านล่าง)_
  ~~✅ 31 ก.ค. 2569 (Kittanate สั่ง 31 ก.ค.)~~
  แก้ปัญหาที่ Work Log เดิมโชว์แค่ "ใครทำไฟล์ไหนเสร็จ" แต่ไม่โชว์ว่าใครเสนออะไร **เห็นต่างกับใครตรงไหน**
  ขอบเขตที่ Kittanate ตัดเอง: **ไม่ใช่ live chat / ไม่ใช่ multi-round debate** (เปลือง token) —
  เป็นการสกัดจุดยืนจากไฟล์ที่ agent เขียนไว้แล้ว รัน 1 ครั้งตอนปิดโจทย์
  ไปป์ไลน์: Vera (UX) → Dale (schema + `scripts/build-meeting.mjs` + `index.html`) → Libby (บันทึกใบแรก) → Chris QA
  ผลงาน: `Output/Vera/2026-07-31-meeting-tab-ux.md` · `Output/Dale/2026-07-31-meetings-schema.md` ·
  `Output/Dale/2026-07-31-meeting-tab-build.md` · `Output/Libby/2026-07-31-meeting-record-mirofish.md` ·
  QA: `Output/Chris/2026-07-31-qa-meeting-tab-and-mirofish.md`
  ⚠️ Work Log เดิม **อยู่คู่กัน ไม่ถูกแทน** (Vera ตัดสิน: Work Log คือ audit trail ที่ DoD gate พึ่งอยู่)

- [x] **ปิด pipeline บทความ "5 ความผิดพลาดงานพิมพ์"** ✅ 6 ก.ค. 2569 — v2 โดน fact-check FAIL
  (blocker: วิธีเช็ค color mode ใน Illustrator/InDesign ผิด) → Rae แก้เป็น v3 → Reese ✅ PASS →
  Chris ✅ PASS · ผลงาน: `Output/Rae/2026-07-06-5-print-mistakes-article-v3.md` ·
  factcheck: `Output/Reese/2026-07-06-print-mistakes-v3-factcheck.md` ·
  QA: `Output/Chris/2026-07-06-qa-print-mistakes-article-v3.md`
  ✅ (1) นโยบาย "ตรวจไฟล์ฟรี" — Kittanate สั่งตัดออก → Rae แก้แล้ว → Chris delta re-QA ✅ PASS 6 ก.ค. 2569
  (`Output/Chris/2026-07-06-qa-print-mistakes-v3-edit-recheck.md`) — บทความพร้อม ship
  ✅ (2) เผยแพร่แล้ว — Kittanate ลงบทความบนเว็บ Tanapat.co.th (แจ้ง 6 ก.ค. 2569) — **ปิดงานสมบูรณ์**

- [x] **ทดสอบ agent ใหม่ 3 ตัว (Libby / Mind / Dale)** ✅ ปิด 1 ส.ค. 2569 —
  ทั้ง 3 ตัวมีผลงานจริงผ่าน pipeline แล้ว (Mind ผ่าน QA · Dale build แท็บ Meeting · Libby บันทึกใบแรก 31 ก.ค.)
  และเงื่อนไข hook ปิดไปพร้อมข้อบนแล้ว → ไม่ต้องรันงานทดสอบแยกอีก
  _(บันทึกการวินิจฉัยเดิมเก็บไว้ด้านล่าง)_
  ~~เดิม: delegate งานเล็ก 1 ชิ้นต่อตัวผ่าน Task tool~~
  แล้วเช็คว่า hook อัปเดต dashboard ครบ (ตามขั้นทดสอบใน SOP-09) — งานเล็กที่ใช้ทดสอบ = งาน P1 ของแต่ละตัวด้านล่าง
  ⚠️ สถานะ 6 ก.ค. 2569 (ค่ำ): งาน P1 ของทั้ง 3 ตัวเสร็จครบ (Mind ผ่าน QA แล้ว) แต่ hook ยังไม่เคย
  ยิงอัตโนมัติ — วินิจฉัยเจอ 2 สาเหตุ: (1) matcher ใน `.claude/settings.json` เป็น `"Task"` แต่ tool
  delegate ปัจจุบันชื่อ `Agent` → **แก้เป็น `"Task|Agent"` แล้ว** (2) session ที่เปิดจากนอก project
  folder จะไม่โหลด agent files ใน `.claude/agents/` ทำให้ต้อง delegate ผ่าน general-purpose ซึ่งไม่อยู่
  ใน MAP ของ hook → **วิธีปิด: session หน้าเปิด Claude Code จาก folder นี้ตรง ๆ แล้ว delegate 1 งานเล็ก
  ด้วย subagent_type จริง (เช่น chris-qa) เพื่อยืนยัน hook ยิง** จึงติ๊กปิดได้
  · งานตาม: Libby อัปเดต output-index.md ให้รวมไฟล์ใหม่รอบ QA loop นี้ (ทำ session หน้า ประหยัด token)

- [ ] 🛑 **[พัก — Kittanate สั่งยกเลิกไปก่อน 1 ส.ค. 2569]** **เกียรติบัตร Express — 2 ปุ่มอัปโหลดใหม่**
  ยังไม่เริ่ม pipeline · งานเตรียมทั้งหมด (สำรวจโค้ด + artwork 303×216mm + ผลวัด slot) ทำไว้ครบแล้ว
  พร้อมหยิบต่อได้ทันทีเมื่อ Kittanate สั่งรื้อฟื้น — **ห้ามเริ่มเองจนกว่าจะได้ไฟเขียว**
  _(รายละเอียดโจทย์เดิมทั้งหมดอยู่ด้านล่าง — เก็บไว้ไม่ตัด)_

  ~~เดิม (สั่ง 16 ก.ค. 2569)~~ — repo:
  `Documents/Work PAE/Claude/CertExpress` (คนละ folder กับที่นี่ — agent อ่าน/เขียนข้ามได้)
  **(A) ปุ่มอัปโหลด Artwork เอง** ใช้เป็นพื้นหลัง template (Kittanate จะส่งไฟล์ artwork ที่เคยทำให้)
  **(B) ปุ่มอัปโหลดรูปลายเซ็นผู้อำนวยการโรงเรียน**
  · ไปป์ไลน์ตาม Workflow 2: Vera (spec) → Rae (copy) → Mind (กติกาสี/ไฟล์) → Dale (build) → Chris (QA)
  · **ใช้งานนี้เป็นตัวปิด P0 ข้างบนด้วย** — delegate ด้วย `subagent_type` จริง แล้วเช็คว่า hook ยิง

  _ผลสำรวจโค้ดโดย Claudy 16 ก.ค. 2569 (ไม่ต้องไล่อ่านซ้ำ):_
  - **(B) ง่ายกว่า** — `src/cert/layoutConstants.js:23` จองที่ไว้แล้ว: `ช่องว่างเซ็นจริง y 158–172`
    (สูง 14mm) เหนือ `SIGNER.nameY=174` พอดี · ต่อของเดิมได้ตรง ๆ: store มี `SET_LOGO` +
    `logoRect()` ใน `certLayout.js:44` เป็นแม่แบบกล่องภาพแบบ contain อยู่แล้ว — ทำ `signatureRect()`
    ทรงเดียวกัน · ต้องรองรับ signer2 ด้วย (2 คน = ซ้าย-ขวา, slot คนละ xc)
  - **(A) ยากกว่าที่คิด — 3 ประเด็นที่ Vera/Mind ต้องตัดสิน:**
    1. **สีตัวอักษร** — ทุก template มี `inkColors` 5 slot ที่ Mind คำนวณ contrast ≥4.5:1 มาแล้ว
       (`templates.js:22`) artwork ที่ user อัปโหลดไม่มีชุดสีนี้ → พื้นหลังเข้ม = ตัวหนังสืออ่านไม่ออก
       ต้องเลือก: ให้ user เลือกสีเอง / auto-detect ความสว่าง / ล็อกชุดสี default + คำเตือน
    2. **ขนาดไฟล์** — artwork ต้องเป็น **bleed 303×216mm** (`layoutConstants.js:10`) ถ้า user ส่ง
       ขนาด trim 297×210 มา ภาพจะถูก crop ขอบหาย 3mm รอบด้าน — ต้องมี validation + copy อธิบาย
    3. **ชนิดไฟล์** — ของเดิมเป็น SVG ทั้งหมด และ `rasterizeArtwork()` (`pdfExport.js:78`) วาดผ่าน
       canvas → PNG 300dpi · PNG/JPG ที่ user อัปโหลดต้องเช็คว่าความละเอียดพอ (≥3508×2480px)
       ไม่งั้นงานพิมพ์แตก — ตามกฎ 300dpi ใน HANDOFF §5
  - โครงรองรับดีอยู่แล้ว: `templates.js` เป็น manifest (คอมเมนต์เอง: "เพิ่ม template ใหม่ =
    เพิ่ม entry + ไฟล์ artwork — ไม่แตะโค้ด layout") · `computeCertLayout()` ใช้ร่วม preview+PDF
    สูตรเดียว → แก้ที่เดียวได้ทั้งจอและ PDF
  - copy ใหม่ทุกคำต้องเข้า `src/copy.js` (Vera DoD ข้อ 1: ห้ามแต่งข้อความในคอมโพเนนต์)

  _ผลตรวจไฟล์จริงของ Kittanate โดย Claudy 16 ก.ค. 2569 — **เปลี่ยนโจทย์ข้อ (A) อย่างมีนัยสำคัญ**:_
  ไฟล์ที่ส่งมา 4 ไฟล์บน Desktop · `เกียรติบัตร-9ใบ.pdf` (output ที่ลองทำจากเว็บ ✅ ออกมาถูกต้อง
  โลโก้โรงเรียนวัดสุทธิวราราม + ผอ.ประพันธ์ ศรีวัฒนา · **ช่องว่างเหนือชื่อผู้ลงนามเห็นชัด = ที่ของลายเซ็นพอดี**)
  · artwork เก่า 3 ไฟล์ = งานสำนักงานเลขาธิการสภาผู้แทนราษฎร (แดง-ทอง + ตราสภา + QR)
  > 🟢 **อัปเดต 16 ก.ค. 2569 (บ่าย) — ข้อ 1–3 ปิดแล้ว Kittanate แก้ artwork ให้ครบ**
  > artwork ตัวใช้งานจริง + ผลวัดทั้งหมด: **`Output/Kittanate-source/`** (มี README อธิบายครบ)
  > · ขนาด 303×216mm ✅ · ลบข้อความออกหมด ✅ · ลบตราสภา+ภาพวัดออก (ไม่ผูกกับงานสภา) ✅
  > · **วัดแล้ว 9/10 slot โล่งสนิท 0.00%** พื้นหลังสว่าง 224–235 → contrast ~10:1 **ปัญหาสีตกไป**
  > · เหลือ `signerRight` ชนริบบิ้น 2.15% → **Kittanate ตัดสิน: เอาผู้ลงนามคนเดียวไปก่อน ไม่บล็อก MVP**
  > · **ไฟล์ต้นทางทั้งหมดอยู่ที่ `CertExpress/Files/`** (Kittanate ย้ายมาเอง 16 ก.ค. 2569)
  >   artwork ตัวใช้งาน = `Files/Certificate A4 303x216mm.ai` · ผลวัด+สเปกอยู่ที่
  >   `Output/Kittanate-source/README.md` (ไม่เก็บไฟล์ซ้ำ)
  >   ⚠️ `Files/` ยัง **untracked ใน git** — รอ Kittanate ตัดสินว่าจะ commit ไหม
  >   (`Lists Certificate 2.indd` 41MB ควรพิจารณาแยก หนักและเบราว์เซอร์อ่านไม่ได้อยู่ดี)
  > · **เหลือให้ Vera ตัดสินจริง ๆ ข้อเดียว:** artwork ที่อัปโหลดต้องเว้นที่ตาม SLOTS เดิม (ง่าย/จำกัด)
  >   หรือทำ slot ปรับตำแหน่งได้ (ยืดหยุ่น/งานใหญ่) — ตัวนี้ผ่านเพราะ Kittanate เว้นกลางหน้าให้พอดี
  >   แต่ artwork ตัวอื่นในอนาคตไม่การันตี

  _(ข้อ 1–3 ด้านล่างเก็บไว้เป็นบันทึกว่าเจออะไรมา — แก้ครบแล้ว)_
  1. ~~**artwork เก่า "ไม่ใช่พื้นหลัง" แต่เป็นเกียรติบัตรที่เสร็จแล้ว**~~ — ข้อความถูก bake ติดในไฟล์
     ทั้งชื่อหน่วยงาน / "เกียรติบัตรนี้ให้ไว้เพื่อแสดงว่า" / "ได้เข้าร่วมโครงการ" / เนื้อหา / วันที่ /
     ชื่อ+ตำแหน่งผู้ลงนาม · ถ้าอัปโหลดเข้าไปตรง ๆ แอปจะวาดข้อความของตัวเองทับ = **ข้อความซ้อนกันพัง**
     → Kittanate ต้อง export artwork เวอร์ชัน **ลบข้อความออกหมด เหลือแต่กราฟิก** ก่อน
     (`Lists Certificate 2 edit.pdf` = ผลลัพธ์ data-merge มีชื่อผู้รับแล้ว · `Certificate A4 edit3c.ai`
     = ตัวเปล่าที่เว้นเส้นชื่อไว้ แต่ข้อความอื่นยัง bake อยู่)
  2. **ไม่มี bleed** — ทั้ง 3 ไฟล์ MediaBox=TrimBox=BleedBox=`[0 0 841.89 595.276]pt` = **297×210mm เป๊ะ**
     แต่แอปต้องการ **303×216mm** (`layoutConstants.js:10`) → ถ้าใช้ของเดิม ขอบหาย 3mm รอบด้าน
     กรอบแดง-ทองจะโดนตัด · ต้องขอให้ขยาย artboard เป็น bleed หรือแอปต้องรองรับ artwork ไร้ bleed
  3. **เลย์เอาต์คนละพิกัดกับ SLOTS ของ Vera** — artwork เก่าวางตราสัญลักษณ์ **มุมขวาบน** แต่แอปวาง
     โลโก้ **กึ่งกลางบน** (`SLOTS.logo.xc=148.5, y=22`) · ชื่อหน่วยงานของเดิมอยู่สูงกว่า `SLOTS.orgName.y=52`
     · มีคำนำหน้า "ว่าที่ร้อยตำรวจตรี" อยู่ซ้ายเส้นเซ็น (แอปไม่มี slot นี้)
     → ต่อให้ลบข้อความออกแล้ว กราฟิกก็ยังชนที่ข้อความของแอป · **นี่คือคำถามใหญ่ที่ Vera ต้องตัดสิน:**
     บังคับให้ artwork ที่อัปโหลดต้องเว้นพื้นที่ตาม SLOTS เดิม (ง่าย/จำกัด) หรือทำ slot ปรับตำแหน่งได้
     ต่อ artwork (ยืดหยุ่น/งานใหญ่ขึ้นมาก)
  4. **ชนิดไฟล์ที่ทำได้จริงในเบราว์เซอร์** (แอปเป็น client-side ล้วน ห้ามส่งไฟล์ขึ้นเซิร์ฟเวอร์ —
     คำสัญญาใน `copy.js` 'app.privacyBadge'):
     - `.indd` (41MB) → **เป็นไปไม่ได้** เบราว์เซอร์อ่านไฟล์ InDesign ไม่ได้ ต้องตัดทิ้งจาก scope
     - `.ai` → **ทำได้** Claudy ทดสอบแล้ว ไฟล์นี้ save แบบ PDF-compatible เปิดเป็น PDF ได้ปกติ
       และแอป**มี `pdfjs-dist ^6.1.200` อยู่แล้ว** (ใช้ดึงรายชื่อจาก PDF) → reuse rasterize ได้เลย
     - `.pdf` → ทำได้ ทางเดียวกับ `.ai`
     - `.png/.jpg/.svg` → ได้ native (ของเดิมเป็น SVG หมด)
     - ⚠️ `.ai` ไฟล์นี้มี gradient (`/Shading Sh0–Sh4`) + pattern (`/Pattern P0`) — ตรงกับที่ Mind §7
       เตือนไว้ใน `pdfExport.js:4` · แต่เส้นทาง rasterize ผ่าน canvas ของเบราว์เซอร์รองรับอยู่แล้ว

---

## 🎭 Claudy (Orchestrator)

- [ ] P0: สองรายการข้างบน — Claudy เป็นเจ้าภาพ
- [ ] P1: รัน `weekly-review` ครั้งแรก ตั้ง baseline รายงานสัปดาห์
- [ ] P2: เสนอ Kittanate ว่า template แรกที่จะดันให้ "พร้อมขายจริงบน Etsy" ควรเป็นตัวไหน
  (ใช้ผล research sprint ของ Reese ประกอบ — ดู backlog Reese P1)
- [ ] เสมอ: ทุก session เปิดด้วย HANDOFF.md → BACKLOG.md → เช็ค git/dashboard สุขภาพดี

## 💡 Minnie (Ideas)

- [ ] P1: **Idea cards ชุดเทศกาลครึ่งปีหลัง 2026** — 5 cards ต่อเทศกาล:
  วันอาสาฬหบูชา/เข้าพรรษา, วันแม่ (12 ส.ค.), วันออกพรรษา/กฐิน, ลอยกระทง, ปีใหม่/ส.ค.ส. 2570
  (วันที่ตามจันทรคติให้ตั้งเป็น research question ให้ Reese verify — ห้าม fix วันเอง)
- [ ] P2: Idea cards หมวด **institutional certificates** (จุดแข็งเดิมของ TANAPAT 40 ปี):
  ใบประกาศโรงเรียน/วัด/หน่วยงาน แบบ printable + custom
- [ ] P3: Concept "template bundle" — ขายเป็นชุดตามเทศกาลแทนขายแยกชิ้น

## 🔍 Reese (Research & Fact-check)

- [x] P0: Fact-check บทความ print-mistakes ✅ 6 ก.ค. 2569 — v2 FAIL → v3 PASS (12✅/2💬)
- [ ] P1: **Research sprint: "printable ไทย/พุทธหมวดไหนขายได้จริงบน Etsy"** — ตาม SOP-05
  ผลลัพธ์ต้องชี้ได้ว่า template แรกที่ควรผลิตจริงคือหมวดไหน ราคาเท่าไหร่
- [ ] P1: Verify วันสำคัญทางพุทธครึ่งปีหลัง 2026 (พ.ศ. 2569) จากปฏิทินหลวง/แหล่งทางการ
  → ส่งให้ Libby เก็บเป็น reference กลาง `Output/Libby/thai-buddhist-dates-2569.md`
- [ ] เสมอ: fact-check ทุกงานที่มี claims ก่อนถึง Chris (กฎบังคับ)

## ✍️ Rae (Writer)

- [x] P0: แก้บทความ print-mistakes เป็น v3 ตาม fact-check ✅ 6 ก.ค. 2569
- [ ] P1: **Listing copy template** — โครงมาตรฐาน title/description/tags สำหรับ Etsy + Gumroad
  (ไทย+อังกฤษ) ให้งาน template ต่อ ๆ ไปหยิบใช้ได้เลย → `Output/Rae/listing-copy-template.md`
- [ ] P2: เขียนข้อความอวยพร/ทำบุญมาตรฐาน 3 ระดับภาษา (พิธีทางการ / ทั่วไป / อบอุ่น)
  เป็นคลังให้ template หยิบใช้ — ทุกชิ้นต้องผ่าน fact-check เรื่องคำศัพท์ศาสนา

## 📐 Vera (UX/Layout)

- [ ] P1: **Layout spec การ์ดทำบุญ A5** ตัวแรก (รอผล research ของ Reese เลือกหมวด) —
  spec เต็มตาม SOP-03 ขั้น 5 ให้เป็น "spec ต้นแบบ" ที่งานต่อไป copy โครงได้
- [ ] P2: Audit dashboard (`index.html`) บนมือถือ — จอแคบ 360px มีอะไรพัง/อ่านยากบ้าง
  ส่ง findings ให้ Dale แก้
- [ ] P3: Spec โครง planner ปฏิทินพุทธ พ.ศ. 2570 (เริ่มได้หลังการ์ดทำบุญตัวแรกจบ)

## 🎨 Mind (Visual) — agent ใหม่ เพิ่งเปิดใช้

- [x] P1 (งานทดสอบ agent): **Brand asset starter pack** ✅ 6 ก.ค. 2569 — palette กลาง +
  illustration style + กติกา iconography พุทธ → `Output/Mind/2026-07-06-brand-starter.md` (r3)
  ผ่าน pipeline เต็ม: Reese fact-check ✅ → Chris QA r2 ❌ FAIL (B1 ขอบเขตสีม่วง) → แก้ r3 →
  Reese delta ✅ → Chris re-QA ✅ PASS — ใช้เป็น brand guideline จริง
  · action item ค้าง: งานพิมพ์จริงชิ้นแรกที่ใช้น้ำตาลไม้สัก #4A3728 ต้องมี physical proof ก่อนอนุมัติ
- [ ] P2: Asset spec สำหรับการ์ดทำบุญตัวแรก (ตาม spec ของ Vera เมื่อเสร็จ)
- [ ] P3: Preview image guideline สำหรับ Etsy listing (mockup style ให้สม่ำเสมอทุกสินค้า)

## ✅ Chris (QA)

- [x] P0: Re-QA บทความ print-mistakes v3 ✅ PASS 6 ก.ค. 2569 — 2 blockers เดิมปิดครบ
- [ ] P1: อ่าน `SOP/SOP-08-qa-standards.md` แล้วใช้เป็น checklist หลักทุก verdict ตั้งแต่นี้ไป
  (ถ้าเจอเกณฑ์ที่ควรเพิ่ม — เสนอผ่าน Claudy อย่าแก้ SOP เอง)
- [ ] เสมอ: gate สุดท้ายของทุก pipeline

## 📚 Libby (Index) — agent ใหม่ เพิ่งเปิดใช้

- [x] P1 (งานทดสอบ agent): **สร้าง `Output/Libby/output-index.md`** ✅ 6 ก.ค. 2569 — index ครบ
  34 ไฟล์จาก 6 agent folders พร้อมโยง chain: research → draft → factcheck → QA
- [x] P1: สร้างโครง `Output/Libby/template-library.csv` ✅ 6 ก.ค. 2569 — header ตาม scaffold รอ template แรก
- [ ] P2: ตรวจไฟล์ที่ชื่อไม่ตรง convention `YYYY-MM-DD-slug.md` แล้วรายงาน (อย่า rename เอง)

## 📊 Nick (Analytics)

- [ ] P1: **Baseline report** — สถานะ 3 แอปที่ deploy แล้ว (Quotation Assistant, Print Order
  Assistant v2, InvestAI v2): URL ใช้งานได้ไหม, มี analytics เก็บอยู่หรือยัง, ถ้าไม่มี เสนอวิธีเก็บแบบเบาที่สุด
- [ ] P2: นิยาม metric ชุดแรกของธุรกิจ template (views→sales conversion, revenue/template)
  เตรียมไว้ก่อนเปิดขายจริง
- [ ] P3: รายงานยอดขาย Etsy/Gumroad เดือนแรกหลังเปิดขาย

## 🔧 Dale (DevOps) — agent ใหม่ เพิ่งเปิดใช้
- [ ] P3 (พักไว้ 26 พ.ย. 2569 — คุณเป้: "จดบันทึกงานไว้ก่อน" ไปทำ AVEGEE ต่อ · Codex น่าจะติดลิมิต):
  **App Agent AGAPAE บนเครื่อง** — Artifact ที่กด Share → **Install as app** (Beta) ใน Claude Desktop ได้
  อ่าน status.json/worklog.json สดจากเครื่อง + แจ้งเตือน + ตัวเลขบน Dock + ไอคอนแถบเมนู (อ่านอย่างเดียว)
  ใบงาน `Output/Claudy/briefs/2026-11-26-agent-desktop-app.md` → `apps/agent-desktop/index.html`
  ลำดับ: Codex `--write` (โหมด both) → Dale รีวิวตามเกณฑ์ 10 ข้อ → Claudy เผยแพร่ด้วย Artifact tool
  พร้อม `capabilities: {desktop: {}}` → คุณเป้กด Install as app · ทำเมื่อคุณเป้สั่ง "ทำแอป Agent ต่อ"
- [ ] P3 (รอเกม AVEGEE เสร็จ — คุณเป้สั่ง 11 ต.ค. 2569 "รอเกมเสร็จจริงก่อนค่อย up จะได้ไม่ต้องอัปหลายรอบ ใช้ git ไปก่อน"): อัป AVEGEE ขึ้น itch.io (บัญชี avegee มีแล้ว) — ชุดเกมฉบับย่อใต้เพดาน HTML5, Visibility Restricted ก่อน, ตั้ง butler, ติ๊กเนื้อหา 18+ · คุณเป้ล็อกอิน/กดเผยแพร่เอง

- [x] P1 (งานทดสอบ agent): **Repo health check** ✅ 6 ก.ค. 2569 — ผ่าน 5/5 (.nojekyll, hook
  ไม่ crash, Pages โหลด 200, avatars ครบ 11, remote/hooks ถูกต้อง) + เพิ่ม card Dale ที่ขาดใน
  `index.html` → `Output/Dale/2026-07-06-repo-health.md`
- [ ] P2: แก้ประเด็นที่ Vera เจอจาก mobile audit ของ dashboard
- [ ] P3: วางโครง TANAPAT web app ตัวใหม่ (Target stack: React+TS / Express / PostgreSQL) —
  **เริ่มเมื่อ Kittanate สั่งเท่านั้น** ตอนนี้แค่เตรียม checklist การตั้งโปรเจกต์ไว้

## 🎮 Toby (Game & Interactive App) — agent ใหม่ เปิดใช้ 14 ส.ค. 2569
- [ ] P2 (phase มือถือ — คุณเป้สั่ง 10 ต.ค. 2569 "ตอนนี้เน้นบนคอมก่อน"): AVEGEE จอแนวตั้ง 390px ฉากต่อสู้ ยมทูตตัวซ้ายสุดถูกตัดขอบจอ (x≈-7) — เจอใน I1-B (`Output/Toby/2026-10-10-avegee-i1b.md`)

โจทย์เต็ม: `Output/Kittanate-source/2026-08-14-cat-in-room-brief.md`
โฟลเดอร์โปรเจกต์: `/Users/agapae/Documents/Work PAE/Claude/Cat in Room`

- [ ] P1: **prototype เว็บตัวแรกของ "Cat in Room"** — เกมเลี้ยงแมวในห้องบรรยากาศไทย
  core action = หิ้งพระ/สวดมนต์/นั่งสมาธิรายวัน (Kittanate ตัดสิน 14 ส.ค. 2569)
  ⛔ **เริ่มไม่ได้จนกว่าจะมี** concept จาก Minnie + core loop/UX จาก Vera + ผ่าน Chris [culture]
  MVP = ห้อง 1 ห้อง · แมว 1 ตัว · ของขยับได้ 5–8 ชิ้น · core action 1 อย่าง · เซฟ localStorage
- [ ] P2: ระบบ asset ที่เพิ่มสัตว์ชนิดใหม่ได้โดยไม่แตะโค้ด (schema + naming convention)
  — คอขวดของโปรเจกต์คือมือคนวาด ไม่ใช่โค้ด
- [ ] P2: โครง Capacitor wrapper สำหรับพอร์ตขึ้น iOS/Android
- [ ] เสมอ: ทุก build ต้อง portrait-first (390×844 รองรับแคบสุด 360px)
  และ Kittanate ต้องกดเล่นได้จริงก่อนถือว่าจบ

## 📣 Addy (Marketing & Demand Gen)

_สร้าง 21 ส.ค. 2569 — ดู `Output/Addy/2026-08-21-addy-charter.md` สำหรับที่มาทั้งหมด_

- [ ] **P0: baseline จากใบสั่งงาน — งานแรกก่อนแตะแคมเปญใดๆ**
  เครื่องว่างเพราะฤดูกาล / หมวดหด / หรืองานเล็กลง — ทั้ง Reese และ Nick ยืนยันตรงกันว่า
  ถ้าข้ามขั้นนี้จะได้ agent ที่ดูขยันแต่พิสูจน์ไม่ได้ว่าช่วยหรือไม่ช่วย
  ⛔ ทุกข้อข้างล่างเรียงลำดับใหม่ทันทีที่รู้คำตอบ
- [ ] **P0: ชีตนับมือ M2 (คำขอราคาต่อสัปดาห์ แยกช่องทาง) + M3 (อัตราปิดใบเสนอราคา)**
  วัดได้พรุ่งนี้ ไม่ต้องต่อระบบ วันละ 1 นาที · 4 สัปดาห์แรกคือ baseline ห้ามตัดสินก่อนหน้านั้น
- [ ] **P1: เช็คช่องทางจัดซื้อภาครัฐ** — งานพิมพ์นับเป็นพัสดุในโควตา 30% ของ e-GP หรือไม่
  และ TANAPAT ขึ้นทะเบียน Thai SME-GP แล้วหรือยัง (ต้องการ Kittanate ตอบ)
  ⛔ ห้ามลงแรงช่องทางนี้ก่อนได้คำตอบทั้งสองข้อ
- [ ] P1: Prospect list 30–50 ราย ในหมวดที่กระดาษยังเป็นตัวสินค้า พร้อมคอลัมน์ "โทรแล้ว/ยัง"
- [ ] P1: Capability brief รายหมวด (กล่อง/ฉลาก/องค์กร/หนังสือ) — **ห้ามใส่ตัวเลขต้นทุน**
- [ ] P2: Google Business Profile checklist + keyword map
- [ ] P2: ระบบตาม quote D+3/D+10 + บันทึกเหตุผลที่แพ้ → ส่ง log ดิบให้ Nick
- [ ] เสมอ: เปิดช่องทางใหม่ได้ไตรมาสละ 1 ช่อง มีวันตัดสินและเกณฑ์เขียนไว้ล่วงหน้า
- [ ] เสมอ: ทุก deliverable จบที่ "สิ่งที่ต้องลงมือทำต่อ" — ห้ามส่ง "แผน" เป็นของชิ้นสุดท้าย

## 📰 News (Cloud Routine)

- [ ] เสมอ: รันอัตโนมัติ 09:00 — Claudy เช็คทุกเช้าว่ามี worklog entry + อีเมลถึง Kittanate
- [ ] P2: ถ้าพลาด ≥2 วันในสัปดาห์เดียว → Dale ตรวจ routine + รายงาน Kittanate (ตาม SOP-06)

---

## 🔵 Dot (ChatGPT Dots · เฝ้างานบนคลาวด์) — เปิดใช้ 3 ธ.ค. 2569

- [ ] **ตั้งค่า** คุณเป้วาง `Output/Dot/tasks/00-dot-setup.md` ใน ChatGPT (GitHub เฉพาะ agapae-dot-inbox)
- [ ] **D0** ทดสอบกล่องรับงาน — Issue #2
- [ ] **D1** ตรวจเกม AVEGEE บนเว็บจริงทุกวัน 08:00 — Issue #1
- [ ] ขึ้น dashboard แบบ Codex (status.json, SEED_AGENTS, Firestore) — Dale หลังงาน AVEGEE ที่ค้าง · avatar `avatars/Dot.png` + `office/sprites/dot.png` merge แล้ว (C17)
- ไอเดียรออนุมัติ: D2 e-GP งานพิมพ์ · D3 อีเมลใบเสนอราคา · D4 เฝ้าตลาด Steam/template (ดู `scripts/DOT-AGENT.md`)

## เงื่อนไขการเพิ่ม/แก้ backlog

- Kittanate เพิ่มงานได้ตลอด — Claudy จัด priority ให้แล้วแจ้งกลับ
- Claudy เพิ่มงานที่ค้นพบเองได้ใน P2/P3 แต่ P0/P1 ใหม่ต้องแจ้ง Kittanate
- งานที่ block กันให้เขียนระบุ (เช่น "รอผล research ของ Reese") — อย่าเริ่มงานที่ input ยังไม่พร้อม

## OpenAI workers — เพิ่มตามคำขอคุณเป้ 13 ก.ย. 2569

- **Codex / codex-engineer**: ช่วย Dale และ Toby ตรวจโค้ด เสนอแพตช์ และทดสอบ
- **Astra / astra-architect**: วิเคราะห์สถาปัตยกรรมและทางเลือกให้ผู้คุมงาน
- เรียกตรงผ่าน `scripts/openai-worker.py` ได้โดยไม่ใช้ Claude; descriptor ฝั่ง Claude ยังต้องใช้โควตา Claude
- เว็บเป็น dashboard แสดงผล ไม่ใช่คิวสั่งรัน งาน CLI จบที่ `ready_for_review`; ไม่มีการอ้าง Reese/Chris PASS อัตโนมัติ
- วิธีใช้และข้อจำกัด: `scripts/OPENAI-WORKERS.md`
