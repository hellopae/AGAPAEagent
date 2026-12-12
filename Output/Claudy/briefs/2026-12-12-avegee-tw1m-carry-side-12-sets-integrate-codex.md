# ใบงาน Codex TW1m: ท่าเดินข้างแบกของครบ 12 ชุด + ต่อเข้าเกม

รันด้วย `--model gpt-6.3-astra --effort high` · `--project /Users/agapae/agapae-work/AVEGEE` (main `d10cfe1e`)

## บริบท
- คุณเป้ผ่านต้นแบบ **TW1l** แล้ว (12 ธ.ค.): "โอเคแล้วครับ ทำต่อได้เลย"
- **วิธี TW1l (ล็อกแล้ว ห้ามเปลี่ยน):**
  - ท่อนบน (ไหล่ ลำตัว แขน มือ ของ) **ภาพเดียวต่อชุด** ใช้ทั้ง 8 เฟรม
  - หัว = หัว walk F1 ภาพเดียว
  - หัว + ท่อนบนขยับเป็นก้อนเดียว: dx = 0, dy = 2cos(π(F−1)/2) − 2 (จำนวนเต็ม, F1/F5 ต่ำสุด, F3/F7 สูงสุด)
  - ขา = ท่าเดินมือเปล่าเฟรมเดียวกันจาก atlas บน main
  - ImageGen edit เฉพาะแถบคาง–คอ–คอเสื้อ และแถบเอว–สะโพก (ใช้ผลเฉพาะในมาสก์ เกลี่ย 3 px)
  - halo = 0 (ขอบหัว Y สูงกว่าชั้นรอง > 40 = halo)
  - หันซ้าย = สะท้อนหันขวา
- ทำเสร็จแล้ว 2 ชุด: **asia-shards** และ **cyberhell-thorns** → ใช้ผล TW1l ตามเดิม ไม่ต้องทำใหม่
- เหลือ 10 ชุด:
  - th: carry, thorns, shards
  - asia: carry, thorns
  - west: carry, thorns, shards
  - cyberhell: carry, shards
- ถ้าโหลดชุดใหม่ไม่ได้ ให้กลับไปใช้ sprite sheet carry เดิมบน main (คุณเป้อนุญาตไว้)

## ไฟล์ต้นทาง (พาธเต็ม อ่านได้ ห้ามแก้)
- **TW1l** (วิธีและผล 2 ชุด):
  - `/Users/agapae/agapae-work/.codex-worktrees/20261212T121927Z-d28ebf1f/output/coordination/2026-12-12-tw1l/`
  - `compose.py`, `final.py`, `neck.py`, `waist.py`, `source.py`, `verify.py`, `export.py`, `masks/`, `rgba/`, `prompts.json`, `metrics.md`
  - commit `a351d85b`
- **TW1j** (วิธีวาดท่อนบนที่คุณเป้ผ่านเรื่องแขน):
  - `/Users/agapae/agapae-work/.codex-worktrees/20261212T105524Z-4ba64c72/output/coordination/2026-12-12-tw1j/`
  - `compose.py`, `build.py`, `verify.py`, `verify_motion.py`, `objects/`, `masks/`, `raw/`, `rgba/`
- **TW1k** (มาสก์หัว วิธีวัดสะโพก วิธีตรวจ halo GIF เส้นอ้างอิง):
  - `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261212T120335Z-c962309e/output/coordination/2026-12-12-tw1k/`
- **แผน Astra** (ทางวาด/การโหลด/เกณฑ์วัด):
  - `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/runs/20261212T042159Z-d1d906ec/report.md` ข้อ 6–8
  - ข้อต่างจากแผน: **TW1d ไม่ได้ merge** ฐานของแถวขึ้น/ลงและ fallback คือไฟล์ carry `-v1` บน main ปัจจุบัน
- **ท่าเดินมือเปล่า (ผ่านแล้ว):**
  - th: `img/workers/worker-th-side-walk-v3.webp` + `TH_WALK_PARTS` ใน `src/worker-meal-rig-assets.js`
  - asia/west/cyberhell: `img/workers/worker-<zone>-walk-meal-v4.webp` + `WORKER_REGION_RIGS.<zone>.walk` ใน `src/worker-region-rig-assets.js`
- **ของที่แบก (ใช้เป็นแบบรูปทรงเท่านั้น):** แถวขวาของ `img/workers/worker-<zone>-carry{,-thorns,-shards}-v1.webp` บน main และ TW1c `6828cc95`

## ระยะ A: ภาพ 10 ชุด
1. **ท่อนบนหันขวา 1 ภาพต่อชุด (ทำแบบ TW1j):**
   - ประกอบบนไหล่และแขนเสื้อของ walk F1 โซนนั้น
   - ใช้ ImageGen edit วาดแขน มือ และของให้เข้ากับตัว
   - **สี ลาย และสัญลักษณ์ของแขนเสื้อต้องตรงกับท่าเดินมือเปล่า** (ห้ามได้แขนสีอ่อน/เบลอแบบ TW1c)
   - ของที่แบกใช้รูปทรงและขนาดจากชีตเดิม ขนาดคงที่ทุกเฟรม
   - th ถาด: ตรวจทั้งภาพต้นฉบับและหลังคูณสเกลวาด 1.041
   - ลองได้ไม่เกิน 4 รอบต่อชุด
2. **ประกอบ 8 เฟรมด้วยวิธี TW1l ทุกข้อ** (หัว walk F1, dy เดียวกัน, ขา walk ตรงเฟรม, เกลี่ยแถบคอและเอว)
   - วัดแถบสะโพกต่อชุดตามวิธี TW1l แล้วบันทึก
   - ถ้าโซนไหนวัดได้ว่าระยะ bob 4 px ไม่เข้ากับสะโพก ให้รายงาน แต่ยังคงสูตรเดิม
3. **ตรวจทุกชุด:**
   - halo = 0
   - แขน มือ และของเหมือนกันทุกเฟรมหลังหัก dy (ยกเว้นแถบที่เกลี่ย)
   - ขาที่ไม่ถูกบังตรงกับ walk 0 px ต่าง
   - ไม่มีขอบตัดตรงที่ปลายถุงมือ กางเกง หรือเอว
   - ตัวละครชิ้นเดียว ไม่มีรูเมื่อ alpha ≥ 128
   - เท้าค้ำพื้นถึงแถว y = 319 เหมือน walk

## ระยะ B: ต่อเข้าเกม
1. **Atlas ด้านข้างต่อโซน:** `img/workers/worker-<zone>-carry-side-v1.webp` + `.json`
   - เก็บเฉพาะหันขวา 3 ชนิดของ × 8 เฟรม crop ตามกรอบจริง พร้อม padding กันสีรั่ว
   - ใน `.json` ระบุ rect และ offset ในช่อง 320 จุดเท้า (160, 320)
   - ไฟล์ภาพต้องเป็น `.webp`
2. **`src/workers.js` เฉพาะทาง carry ของ worker:**
   - แถว 0/1 (ข้าง): ใช้ atlas ใหม่ หันซ้ายวาดสะท้อนแบบท่าเดินมือเปล่า
   - **เลือกเฟรมตามระยะเดิน** แบบท่าเดินมือเปล่า (`walkDistance`, 24 px ต้นฉบับต่อเฟรม คิดสเกลวาดด้วย)
   - หยุดเดิน = F1
   - แถว 2/3 (ขึ้น/ลง): ใช้ `drawStrip()` กับชีตเดิมบน main แบบเดิมทุกอย่าง
   - atlas ยังโหลดไม่เสร็จหรือโหลดพลาด: ใช้ชีต carry เดิมแถว 0/1
   - ห้ามแตะ Dam, cook และ cargo ของ worker ที่ไม่ใช่ทาง carry
3. รัน `node scripts/make-preload-catalog.mjs` แล้วตรวจว่า diff มีเฉพาะ asset ใหม่ และ atlas เข้ากลุ่มโซนถูก
4. **เทสต์ใหม่:**
   - เลือกเฟรมตามระยะ
   - หยุดเดิน
   - กลับทิศ
   - เปลี่ยนข้าง → ขึ้น/ลง
   - atlas ยังไม่พร้อม หรือโหลดพลาด → fallback
   - ไฟล์ใหม่ครบ 4 โซน และขนาดรวมอยู่ในงบ
5. รัน `node --test tests/*.test.mjs` ให้ผ่านทั้งหมด

## หลักฐาน (`output/coordination/2026-12-12-tw1m/` ห้าม commit)
- ต่อชุด (12 ชุด): `<set>-right-contact-320.png`, `<set>-right-320.gif`, `<set>-left-320.gif`, `<set>-right-320-guide.gif`
- `all-12-sets-48px.gif`: ทั้ง 12 ชุดที่ขนาดในเกม
- `metrics.md`:
  - แถบสะโพก รอบที่ลอง และ prompt ต่อชุด
  - halo ความตรงแขน/ขา ต่อชุด
  - ขนาดไฟล์ atlas ใหม่ทุกไฟล์ และยอดรวม
  - ผลเทสต์
  - **ชุด/เฟรมที่ยังไม่ผ่าน บอกตามจริง**
- **commit บน branch:** atlas ใหม่ + json + โค้ด + เทสต์ + catalog + `docs/art-reviews/2026-12-12-tw1m/*.md`

## ข้อห้าม
- ห้าม warp และห้าม mesh (เลื่อนหรือสเกลทั้งก้อนเท่านั้น)
- ห้ามใช้พิกเซลแขนจาก TW1c เป็นผลสุดท้าย
- ห้ามแก้ท่าเดินมือเปล่า ชีต carry เดิม หรือ worktree อื่น
- ไม่ merge ไม่ push

## เกณฑ์รับงาน
1. ครบ 12 ชุด (2 ชุดจาก TW1l + 10 ชุดใหม่) ซ้าย/ขวา ทำด้วยวิธี TW1l
2. แขนแต่ละโซนสี ลาย และสัญลักษณ์ตรงกับท่าเดินมือเปล่า
3. ทุกชุด halo 0 ขาตรง walk ขึ้นลงเป็นก้อนเดียวนุ่ม
4. ในเกมเดินข้างใช้ atlas ใหม่และเลือกเฟรมตามระยะ ขึ้น/ลงยังเหมือนเดิม และ fallback ทำงาน
5. เทสต์ผ่านทั้งหมด ขนาด atlas ใหม่รวมไม่เกิน 5 MB
6. บอกตามจริงว่าชุด/เฟรมไหนยังไม่ผ่าน
