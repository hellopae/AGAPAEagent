# ใบงาน Dale: ตรวจ + merge VO2 และ A4 เข้า AVEGEE main

## บริบท
- main = `45dfc7e1` · repo `/Users/agapae/agapae-work/AVEGEE`
- **VO2** (เสียงยามาอังกฤษ + เสียงชื่อท่าผู้ช่วย + เปลี่ยนชื่อ 6 ท่า): commit `3264191b` branch `codex/20261220T190229Z-8418d901` worktree `/Users/agapae/agapae-work/.toby-worktrees/.codex-worktrees/20261220T190229Z-8418d901` · ฐาน = `47cbe756` (toby/fb5-b1 ซึ่งอยู่ใน main แล้ว) · หลักฐาน `<wt>/output/coordination/2026-12-21-vo2/NOTES.md` · ใบงาน `Output/Claudy/briefs/2026-12-21-avegee-vo2-en-yama-helper-skill-voice-toby.md`
  - ⚠️ Codex ไม่ได้รันเทสต์เต็มรอบสุดท้าย (fail 2 แล้วแก้ ตรวจซ้ำ 91 ไฟล์) → ต้องรันเต็มบนผล merge
- **A4** (ท่าเดินพ่อค้าควันทอง/เอียร์ลิน/คุโรฮะ/ตัวถูกมัด + รูปกล่องคุยลุงแจว/พ่อค้า + ฉากกานต์หันเข้าหากัน): commit `d622ed33` branch `codex/20261220T194518Z-5c1d268d` worktree `/Users/agapae/agapae-work/.codex-worktrees/20261220T194518Z-5c1d268d` · ฐาน `45dfc7e1` · หลักฐาน `<wt>/output/coordination/2026-12-20-fb5/FB5-A4/` (contact sheets) · Codex ยังไม่ได้ตรวจกล่องคุยในเบราว์เซอร์จริง
- ห้ามลบ/แก้ worktree ใดๆ

## งาน
1. รีวิว diff ทั้งสอง (ของนอกขอบเขต, ไม่มี output/ หลุด, ไฟล์ m4a ต้นฉบับไม่เข้า git, ไฟล์เสียงใหม่ใน audio/voice/ ขนาดสมเหตุผล, cache id ครบ)
2. merge A4 → merge VO2 (แก้ conflict index.html cache tag ให้ทุก tag ครบตามรูปแบบที่ `cb1-cache-bump` ต้องการ)
3. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` บนผล merge fail 0
4. เบราว์เซอร์จริงพอร์ตชั่วคราว: กล่องคุยพ่อค้าควันทอง + ลุงแจว + ฉากกานต์ (หันเข้าหากัน) · พ่อค้าควันทองเดินในเมือง · เล่นภาษาอังกฤษ: ใช้ประสานพิพากษา + ผู้ช่วยชาย 2 ตัวร่ายท่า → log ว่าไฟล์เสียงที่เรียกเป็น en และชื่อท่าบนจอเป็นชื่อใหม่ (ยมทัต Flame Blade ฯลฯ)
5. push main → 8942 เสิร์ฟ main ใหม่
6. ภาพ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/fb5/merge3/` · รายงาน `Output/Dale/2026-12-21-fb5-merge3.md` (+ วิธีย้อนกลับ)

## เกณฑ์รับงาน
PASS = merge+push ทั้งสอง เทสต์เต็ม fail 0 ภาพครบ · หรือ FIX LIST เรียงเลข
