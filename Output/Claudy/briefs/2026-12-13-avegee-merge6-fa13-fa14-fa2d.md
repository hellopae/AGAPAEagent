# ใบงาน Dale — merge รอบ 6: FA2d (โค้ด Toby) + ภาพ FA13 (บอสไซเบอร์) + FA14 (สังเวียน) · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` main c3867ccb (รอบก่อนของ Dale) · เช็คว่าไม่มีใคร push เพิ่ม · ไฟล์ค้างใน checkout main ที่ไม่ใช่งานนี้ **อย่าแตะ** · เซิร์ฟเวอร์ 8942 ห้ามปิด · kill เฉพาะ pid ที่ตัวเองเปิด ห้าม pkill แบบกว้าง · ใน Bash ใช้ `command ls`

## ขั้นตอน
1. **รีวิว `toby/fa2d-boss-ko-finale`** (commit 630e7d55 · Toby แก้บั๊ก FA2c ปุ่มผลบอสชายแดนไทยไม่ขึ้นด้วย — Claudy รับ เก็บไว้ · worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2d`) ตามใบงาน `Output/Claudy/briefs/2026-12-13-avegee-fa2d-boss-ko-before-finale-toby.md` + โน้ต/ภาพของ Toby ใน `Output/Toby/` · ผ่าน → merge no-ff · ไม่ผ่าน → FIX LIST
2. merge ภาพ no-ff ตามลำดับ (ภาพ + docs/art-reviews เท่านั้น):
   - `codex/20261213T105948Z-76d2e207` FA13a แฟนธอม 404 + ลูแปง (`foe:boss-phantom404-cyberhell:*` `foe:char-lupin:*`)
   - `codex/20261213T111142Z-a58361ad` FA13b บอสหลักไซเบอร์ (`boss:cyberhell:{zone-boss,boss-frontier,boss-tester,hero-boss,leader-possessed}:*`)
   - `codex/20261213T112509Z-91538789` FA14a สังเวียนด่าน 1–5 (`foe:col-s1..s5:*`)
   - `codex/20261213T113608Z-e5229244` FA14b สังเวียนด่าน 6–10 + หุ่นฝึกดาบ (`foe:col-s6..s10:*` `foe:sword-practice-dummy:*`)
3. `add-foe-combat.py --check` แล้วรันจริง · record ก่อน/หลัง · record เดิมไม่หาย · เช็คว่าศึกจริงหยิบ key ตรง (ลูแปง: `char-lupin` หรือ `char-worker-lupin`? · `boss:cyberhell:boss-frontier` มีข้อยกเว้นพลิก idle + ไฟล์ `-v2`)
   - ⚠️ **ทิศลูซิเฟอร์ (col-s10)**: ภาพยืนดิบหันขวา แต่ `foeNeedsMirror()` คืน false → ในสนามภาพยืนอาจหันขวา ขณะที่ท่าใหม่หันซ้าย = กระตุกกลับด้านตอนเริ่ม/จบท่า · ตรวจในเกม ถ้าพลิกจริง แก้ให้ภาพยืนหันซ้าย (เพิ่มกฎใน `src/battle-facing.js` ข้อเล็ก ≤20 บรรทัด + เทสต์) ตรวจตัวอื่นที่ภาพดิบ R (col-s1 s3 s6 s7 s8 s9) แบบเดียวกัน
4. เทสต์ชุดเต็มผ่าน (ปรับเทสต์นับ record ได้ · N2 sprite-bleed ตก → dry-run `clean-combat-atlas-bleed.py` ก่อน แล้วรายงาน)
5. ดูในเกม (8942, 1440×900): สังเวียน 2–3 ด่าน (heavy หนึ่ง group หนึ่ง + ko + ทิศไม่กระตุก รวมลูซิเฟอร์) · แฟนธอม 404 group · บอสโซนไซเบอร์ ko (**บอสนอนค้างให้เห็น ≥1 วิ ก่อนตัดเข้าเนื้อเรื่อง ตาม FA2d**) · ยมทัตจบศึก (เหมือนกัน) · หุ่นฝึกดาบ ko · หลักฐาน `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge6/` (เขียนให้เสร็จก่อนรายงาน)
6. push main · ไม่ลบ worktree · โน้ตไทย `Output/Dale/2026-12-13-fa-merge6.md`
7. **deploy เว็บ**: ตามที่คุณเป้สั่ง "push ขึ้นเวปและ local" — main push แล้ว workflow Pages จะ deploy เอง ตรวจสถานะ run (`gh run list -R <repo> -w pages.yml -L 1`) รายงานผล · ขนาด staged ~>1 GB อาจล้ม → **คุณเป้ตัดสินแล้ว: เต็มก็ตรวจ local พอ** ไม่ต้องแก้ allowlist/บีบภาพ
8. local: ยืนยัน 8942 เสิร์ฟ main ล่าสุด (manifest `?v=` ใหม่โหลดจริง)

## เกณฑ์รับงาน
1. FA2d merge (หรือ FIX LIST) · 4 branch ภาพ merge · manifest ครบ · record เดิมไม่หาย · ทิศสังเวียนไม่กระตุก
2. เทสต์ผ่าน · 3. หลักฐานในเกม + รายการที่เห็นผิด · 4. push + สถานะ deploy + local ล่าสุด
