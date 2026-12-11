# AVEGEE · SL3 กระทะทองแดงโซน 1 — merge แล้ว PASS

Live: https://hellopae.github.io/AVEGEE/ · main ใหม่ `75c4fd29` (จาก `972cc2cd`) · Pages `version.json` = `75c4fd29` (Deploy Pages success) · asset `th-krata-{forge-v1,front-v2,jars-v1,shed-v1}.webp` บน Pages ตอบ 200
repo: `/Users/agapae/agapae-work/AVEGEE` · branch Codex `20261210T064135Z-450a534d` (`2288729c`)

## ที่ทำ
- merge `--no-ff` "SL3:" ทำไว้ตั้งแต่ 10 ธ.ค. (`75c4fd29`) · งานรอบนี้ (11 ธ.ค.) = ตรวจในเกมจริง + เทสต์เต็ม + push + ลบ worktree/branch (local + remote)
- แท็ก `?v` ของ ui.js ใน index.html ตรงกันทุกที่ (+`sl3`)
- diff main = 12 ไฟล์ (4 webp ใหม่ + `krata-control.js` `room.js` `room-open-areas.js` `index.html` + เทสต์) ไม่มีหลักฐานภาพเข้า main

## ตรวจ
- เทสต์เต็มบนต้นไม้ที่ push: `node --test --test-concurrency=4 tests/*.test.mjs` -> **2914 pass, fail 0, cancelled 0**
- ในเกมจริง (localhost จาก repo หลัง merge, Chromium + swiftshader, DPR 1) สคริปต์ `Output/Review/2026-12-10-sl3/check-game.py` ผ่านทั้งหมด ไม่มี pageerror ไม่มี 4xx
  1. พื้นเดิน: กดเข้ากลุ่มไห/เตาหลอม/โรงเล็ก/ตะกร้า/หน้าผาซ้าย-ขวา/ช่องว่างซ้ายบน = ยามาหยุดบนพื้นเสมอ · ตาราง 88 จุดบนพื้นเดินถึงครบ **unreached 0** (ไม่มีจุดติดค้าง)
  2. ชั้นหน้า: ราวหน้า นาค เสาตะเกียง ต้นไม้แดง หน้าผาหน้า ทับยามา (`front-rail.webp`, `red-tree.webp`, `carpet.webp`)
  3. สิ่งกีดขวาง: ไหซ้าย/เตาหลอม/โรงเล็ก — เดินอ้อมหลัง = ถูกบังบางส่วน หยุดที่ขอบ (`jars-behind`, `forge-behind`) · อยู่หน้า = ยามาทับ (`jars-front`, `forge-front`, `shed-front`) · กดข้ามจากหลังไปหน้า = หยุดหลังสิ่งนั้น
  4. กิจกรรมเดิม: จุดฝึกควบคุมไฟ (ปุ่มโผล่), ปุ่มเร่งไฟกดได้ที่จุดเร่งไฟ -> มินิเกมกระทะเปิด/ปิดได้, แท่น 3 แท่นเดินถึง (คลาดไม่เกิน .007), ทางออกพาปิดห้อง
  5. เงาเมฆ (เปิด/ปิดสภาพอากาศ เฟรมเดียวกัน, `cloud-krata.py`, แผนที่เงา `kr-ratio-t*.webp`): วิหาร/ลาน/เตา/โรงเล็ก/ราวหน้า ลงมา 0.47-0.95 ตามเมฆ · ฟ้า-ลาวาบนขวา และหน้าผาหน้าขวา = **1.000 ทุกจังหวะ** (ไม่มีเงา) · แผนที่เป็นก้อนนุ่ม ไม่มีขอบเหลี่ยม · main เดิมมีเงาแค่พื้นลาน
  6. FPS ห้อง (`fps-krata.py`, Chromium headed GPU จริง, สลับ main `972cc2cd` / SL3 2 รอบ): **DPR 1 และ 2 ทั้ง main และ SL3 = 60 FPS** (p50 16.6 ms, p90 ~18 ms)
- ไม่ได้ทดสอบมือถือ (canvas ห้อง ยึดจอคอมตามที่ Steam ก่อน) · ไม่ได้รันซ้ำบน Pages จริงทั้งชุด (ตรวจ SHA + asset ใหม่ 200 เท่านั้น เพราะโค้ดเดียวกับ localhost)
- หมายเหตุสคริปต์ (harness ไม่ใช่เกม): เวอร์ชันที่ Codex/เมื่อวานทิ้งไว้เพิ่มสถานี krata ซ้ำ, กดจุด y>.91 เข้าไปในโซนทางออกแล้วห้องปิด, กด Esc ปิดทั้ง dialog — แก้ใน `check-game.py` แล้ว (ใช้สถานีเดิม + วิญญาณจริงจาก G.queue, grid 1/20, จุดเดินสุดท้ายที่ y .90, ค่ายอมรับตำแหน่งหยุด .012)

## วิธีทวนผล (QA/คุณเป้)
เปิด https://hellopae.github.io/AVEGEE/ (Cmd+Shift+R) -> โซน 1 เข้ากระทะทองแดง -> (1) เดินรอบลาน: ออกนอกลาน/ลงหน้าผาไม่ได้ (2) เดินไปหลังไหซ้าย/เตาหลอม = ถูกบังบางส่วน, ไปหน้า = ยามาทับ (3) ราวหน้า นาค เสาตะเกียง ต้นไม้แดง ทับยามาเสมอ (4) ฝึกควบคุมไฟ / เร่งไฟ / แท่น / ทางออกยังใช้ได้ (5) รอเมฆผ่าน เงานุ่มคลุมวิหาร/ลาน/เตา ไม่คลุมฟ้า-ลาวา
ภาพให้ดู: `Output/Review/2026-12-10-sl3/` (`compare-krata-*.webp` เทียบภาพคุณเป้ 3 ใบ, `*-behind/front.webp`, `act-spot`, `minigame-open`, `kr-ratio-t*`)

## ย้อนกลับ
`cd /Users/agapae/agapae-work/AVEGEE && git revert -m 1 75c4fd29 && git push origin main` · คืน branch: `git branch codex/20261210T064135Z-450a534d 2288729c`
