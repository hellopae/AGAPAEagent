# ใบงาน Dale — รีวิว+merge FA2 (โค้ดท่าศัตรู) แล้วเสียบภาพ FA1/FA3/FA4 เข้าเกม · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` · main ed959bf0 (เช็คก่อนว่ายังเป็น HEAD ล่าสุด และ checkout main สะอาด — ไฟล์ค้างที่ไม่ใช่ของงานนี้อาจเป็นของ Codex app **อย่าแตะ** ถามก่อน)

## ที่มา
คุณเป้ 13 ธ.ค. ขอท่าโจมตี/ไม้ตาย/ล้ม ศัตรูครบทุกตัว · pilot FA1 คุณเป้ผ่านแล้ว · แผน Astra `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-13-avegee-foe-anim-plan.md`
คุณเป้ตัดสิน: บอสล้มคว่ำไปข้างหน้า (แบบยมทัต FA1) ใช้ได้ · วิญญาณ = ยอมจำนน

## ขั้นตอน
1. **รีวิว `toby/fa2-foe-anim`** (commit 5f146507, worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2`) ตามใบงาน `Output/Claudy/briefs/2026-12-13-avegee-fa2-foe-anim-wiring-toby.md` + โน้ต `docs/handoffs/2026-12-13-fa2-foe-anim-wiring.md` · เน้น: ไม่มี atlas = พฤติกรรมเดิม · ไม่เปลี่ยนสมดุล · เทสต์ 3 ข้อที่ Toby แก้ regex (fn1-border, tw2-enemy-walk-vertical, fb3-t2-battle-look) แก้แค่ชื่อ/cache key จริง ไม่ได้ผ่อนเงื่อนไข · ข้อ 3 ของ Toby (KO ทีมถูก Signal ควบคุมตอนนี้หยิบ `crew:<zone>:<id>:ko`) = ตั้งใจตามแผน
   - ผ่าน → merge main (no-ff) · ไม่ผ่าน → FIX LIST เรียงเลข ส่งกลับ Claudy ไม่ต้องแก้เอง ยกเว้นข้อเล็ก
2. **merge branch ภาพ Codex** (มีแต่ไฟล์ภาพ + docs/art-reviews ไม่แตะ src) ตามลำดับ:
   - `codex/20261213T051826Z-b5494966` FA1 pilot (เปรต นักการเมืองใหญ่ ยมทัต group/ko)
   - `codex/20261213T053635Z-e9e7cc73` FA3 ปีศาจโซน 1 ×5
   - `codex/20261213T055042Z-38a900c2` FA4a วิญญาณโซน 1 ×4
   - `codex/20261213T060006Z-4177a7bd` FA4b วิญญาณโซน 1 ×4
   (FA5a/FA5b กำลังรัน **ไม่ต้องรอ** ไม่ต้อง merge)
3. **ลงทะเบียน**: `python3 scripts/add-foe-combat.py --check` แล้วรันจริง · ถ้า record จาก records.json ขาด `contact`/`face` ให้ค่าเริ่มต้นของสคริปต์ · ตรวจ manifest: ต้องมี `foe:mob-pret:*` `foe:soul-pol:*` `boss:th:zone-boss:{group,ko}` ปีศาจ 5 วิญญาณ 8 ครบทุก mode (ปีศาจ/วิญญาณ attack hurt heavy group ko) · 17 KO เดิมยังอยู่ · record เดิมอื่นไม่หาย (นับก่อน/หลัง)
4. **เทสต์ชุดเต็ม** `node --test --test-concurrency=6 tests/*.test.mjs` ผ่านทั้งหมด
5. **ดูในเกมจริงบนเครื่อง** (เซิร์ฟเวอร์ 8942 ตามที่คุณเป้อนุญาต — skill `avegee-preview`) จอคอม 1440×900: สู้เปรต 1 ฉาก + วิญญาณขัดขืน 1 ฉาก (ถ้าทำได้ นักการเมืองใหญ่) + ยมทัต ถ้าถึงได้ · เก็บภาพ/คลิปสั้นจังหวะ ตี · ฟาด/หอน · ล้ม/ยอมจำนน ลง `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/fa-merge/` · เช็ค: หันซ้ายถูก ไม่พลิกซ้ำ ขนาดตัวไม่กระโดดเมื่อเปลี่ยนท่า เท้าไม่ลอย KO ไม่ซ้อนกับการจาง ท่าไม้ตายเห็นหลังการ์ด (ยมทัต) · ถ้าเห็นปัญหาจังหวะ (Toby ข้อ 2) จดตัวเลขมา ไม่ต้องจูนเอง
6. push main · ไม่ลบ worktree Codex (คุณเป้ยังไม่ได้เล่นตรวจ)

## ข้อห้าม
ห้ามแก้ภาพ · ห้ามเปลี่ยนสมดุล · ห้าม force push · ห้ามแตะไฟล์ค้างที่ไม่ใช่งานนี้

## เกณฑ์รับงาน
1. FA2 merge แล้ว หรือ FIX LIST ชัดเจน
2. 4 branch ภาพ merge · manifest ครบตามข้อ 3 · record เดิมไม่หาย
3. เทสต์ผ่านทั้งหมด (แนบตัวเลข)
4. ภาพหลักฐานในเกมครบตามข้อ 5 + รายการสิ่งที่เห็นผิด (ถ้ามี)
5. main push แล้ว · โน้ตสั้นไทย `Output/Dale/2026-12-13-fa-merge.md`
