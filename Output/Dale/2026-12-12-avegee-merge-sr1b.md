# Dale build note — AVEGEE merge SR1b (12 ธ.ค. 2569)

**ผล: PASS** · merge commit `628cdb1b` ("SR1b: merge Codex 20261211T195536Z-2dfe9213 ...") บน `main` ของ `/Users/agapae/agapae-work/AVEGEE` · push แล้ว `1e5c7a68..628cdb1b`

## อะไรเปลี่ยน
- วิญญาณหน้าซ้ำ 15 ตัว ใช้ภาพ `-v3`: th (worker/officer/clerk) · asia/west/cyberhell (worker/officer/cleric/clerk) + ท่า cry/scared/caught-lie/necessity v3 25 ไฟล์ + การ์ดตกใจ 15 ไฟล์
- คัตซีนเข้าเมืองปัจฉิม `cut-arrive-west-v3.webp` (วิญญาณ 3 ตัว: กรรมกรหมวกแก๊ป / นักธุรกิจร่างใหญ่ / นายทหารหนวด) และฉากลานน้ำแข็ง `cut-freeze-west-v2.webp`
- `src/regional-spirits.js` (alias ชี้ -v3 เฉพาะ archetype ที่วาดใหม่), `battle-facing.js` (ทิศหัน v3), `soul-poses.js` + `soul-pose-manifest.js`, `z2-events.js`, `z3c-arrival.js`, `z3c-frontier.js`, manifest/preload-catalog/import map (?v= suffix -sr1b), tests

## ผลตรวจ (ข้อ 1–8)
1. รีวิวโค้ด PASS: alias ถูกตัว · manifest/preload/import map ครบ · v3 หันทิศผ่าน `V3_SOUL_FACING_RIGHT` (เฉพาะไฟล์ -v3) · เซฟเก่าใช้คีย์ semantic (`spirit-worker` ฯลฯ) resolve ผ่าน alias จึงโหลดได้ · soul-pose-manifest --check ผ่าน
2. ไฟล์ v2 เดิมครบ: diff = เพิ่ม 58 / แก้ 17 / ลบ 0; v2 ตอบ 200 ที่ localhost
3. merge `--no-ff` เข้า main ล่าสุด (main ไม่ขยับจาก base ไม่มีไฟล์ชน)
4. เทสต์เต็มชุด `node --test --test-concurrency=8 tests/*.test.mjs`: **2939 pass / 0 fail / 0 cancelled** (963 วินาที)
5. ตรวจในเกม localhost:8942 (Chromium headless, เซิร์ฟเวอร์เดิมไม่ถูกปิด; เสิร์ฟจาก agapae-work/AVEGEE):
   - West: `rescue:spirit:1–3` = spirit1→`West/spirit-worker-west-v3`, spirit2→`spirit-business-west-v2`, spirit3→`spirit-officer-west-v3` (3 ตัวต่างกัน ตรงกับตัวในคัตซีน v3; แผนที่แสดงครบ ไม่มี pageerror/404)
   - หน้าสอบสวน West: worker/officer/cleric/clerk ขึ้น `img/West/spirit-*-west-v3.webp` ครบทั้ง 4; officer กดซักแล้วขึ้นท่า `soul-poses/officer-west-scared-v3.webp`
   - ข้อจำกัด: หน้าต่างเรื่อง `z3-arrive` ไม่ขึ้นใน harness (อยู่ในคิว) จึงยืนยันภาพคัตซีนจากการอ้างใน `z3c-arrival.js` + ไฟล์ตอบ 200 + ดูไฟล์ภาพตรง ไม่ได้จับภาพหน้าต่างจริง
6. push main ตาม git-push-protocol (fetch ไม่มีของใหม่, ไม่ force)
7. ลบ worktree + branch `codex/20261211T195536Z-2dfe9213` local และ remote แล้ว (ไม่แตะ TW1c/TW3/SR2)
8. note นี้

## ตรวจสอบเอง
เปิด `http://localhost:8942/index.html` → ไปโซนปัจฉิม → หน้าสอบสวนวิญญาณกรรมกร/เจ้าหน้าที่/นักบวช/เสมียน ต้องเป็นภาพ -v3

## Roll back
`git revert -m 1 628cdb1b` แล้ว push (ภาพ v2 ยังอยู่ จึงย้อนได้สะอาด)
