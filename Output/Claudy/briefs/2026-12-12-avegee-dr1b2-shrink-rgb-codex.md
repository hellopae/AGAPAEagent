# ใบงาน Codex DR1b-2: ลดขนาดเว็บ AVEGEE — บีบเฉพาะสีของกลุ่มที่ล็อก (คงมิติและ alpha ทุกพิกเซล)

**เจ้าของ:** Codex · **ผู้สั่ง:** Claudy · 12 ธ.ค. 2569 · คุณเป้อนุมัติ ("ทำเลยครับ" เป้าราว 780 MB)
**worktree นี้เริ่มจาก branch DR1b-1** (ตัดไฟล์ + บีบกลุ่มที่ไม่ล็อกแล้ว)

## อ่านก่อน
- แผน Astra: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/runs/20261212T010143Z-e3384404/report.md` (ย่อหน้าท้ายข้อ 4 "ทางเลือกที่ให้เจ้าของตัดสินใจต่อ" — คุณเป้เลือกทางนี้แล้ว)
- ผล DR1b-1: `output/coordination/2026-12-12-dr1b1/sizes.md` ใน worktree (ถ้ามี) หรือวัดใหม่

## ขอบเขต
บีบ **เฉพาะ RGB** เป็น lossy (`cwebp -q 88 -m 5 -alpha_q 100 -exact`, เทียบ q90 เมื่อเส้นบาง) ของ 4 กลุ่ม โดย **มิติเท่าเดิมและ alpha ที่ถอดรหัสตรงทุกพิกเซล** (โค้ดที่อ่าน alpha เพื่อหาฐาน/จุดชน/crop/anchor จะได้ค่าเดิม) เก็บเฉพาะไฟล์ที่เล็กลง:
1. อาคารสถานี `img/map-v5/st-*.webp` (~52 MB)
2. atlas ศึก — ทุก `sprites[*].src` ใน `img/combat-animation-v1/manifest.json`, `img/boss-combat-v1/**`, `img/crew-combat-v1/**` (~39–42 MB)
3. ท่าวิญญาณและการ์ดตกใจ `img/soul-poses/**`, `img/soul-card-scared/**` (~40–41 MB)
4. คัตซีน lossless ที่เข้า `fitCutsceneImage` (เช่น `img/z*-events/cut-*.webp`, `img/hero-yama-*-cutscene*.webp`, `img/CyberHell/*cutscene*.webp`) (~29 MB) — คัตซีนที่เป็น lossy อยู่แล้วข้าม

**ยังห้ามแตะเด็ดขาด:** mask/walk mask/`*.flow.png`/`flow-*`/labels, terrain ที่เทสต์อ่าน RGB (`img/map-zone*/v*/r*-c*.webp`, `v7r`), ภาพห้อง `img/rooms-wide/` ที่สแกนสีหาโคม, `img/skills-v1/fx/`, `img/workers/**`, `img/worker-rig-v1/**`, `img/construction/**`, ภาพที่เทสต์ล็อก SHA/MD5 ตามตาราง Astra

## เทสต์ที่ล็อก hash/bytes
- ถ้าเทสต์ล็อก SHA-256/MD5/ขนาดไฟล์ของภาพในกลุ่มข้างบน ให้เปลี่ยนเป็นตรวจ **มิติ + alpha ที่ถอดรหัส** (หรือ hash ของ alpha channel) แทน — ห้ามลบเทสต์ ห้ามลดเงื่อนไขเรื่องขนาดภาพ/RGBA/ขอบเซลล์
- ถ้าเทสต์ล็อก bytes ด้วยเหตุผลอื่นที่ไม่ชัด ให้ข้ามไฟล์นั้นและจดไว้

## cache
- ไฟล์ที่เขียนทับต้องเปลี่ยน cache version/tag ของจุดโหลดใน commit เดียวกัน

## ถ้ายังไม่ถึง 780 MB
- รายงานตัวเลขที่ได้จริง และเสนอกลุ่มถัดไปพร้อมตัวเลข (เช่น วิดีโอ mp4 ฉากจบ, mp3) — **ไม่ต้องทำเอง** ให้ Claudy ถามคุณเป้

## หลักฐาน (ที่ `output/coordination/2026-12-12-dr1b2/`, เพิ่ม `.gitignore`, ห้าม commit)
- `sizes.md` ขนาด Stage ก่อน/หลังรายกลุ่ม (จำลอง rsync ตาม `scripts/deploy-exclude.txt` แล้ว `du -sb`)
- `alpha-check.json` ยืนยันมิติและ alpha ตรงทุกไฟล์ที่แก้
- ภาพเทียบก่อน–หลัง 3 ภาพต่อกลุ่ม (ครอปขยายหน้า/ขอบ/ตัวอักษร)
- รายการเทสต์ที่เปลี่ยนเงื่อนไขพร้อมเหตุผล
- `node --test tests/*.test.mjs` fail 0

## เกณฑ์รับงาน
1. Stage ≈ 780 MB หรือต่ำกว่า หรือรายงานตัวเลขจริงพร้อมข้อเสนอ
2. มิติและ alpha ตรงทุกพิกเซลทุกไฟล์ที่แก้
3. ภาพเทียบไม่เห็นความต่างที่ขนาดแสดงจริง
4. ไม่แตะไฟล์ห้ามแตะ
5. เทสต์เต็ม fail 0 และเทสต์ที่เปลี่ยนยังตรวจมิติ/alpha อยู่
