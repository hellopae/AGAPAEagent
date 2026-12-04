# ใบงาน Dale: รีวิว + merge B1 ฉากต่อสู้ (Toby) → push

**ผู้ทำ:** Dale · **วันที่:** 4 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` main = `3a39a1cd`
branch `toby/b1-battle` HEAD `6f3db2b2` (worktree `/Users/agapae/agapae-work/.toby-worktrees/b1-battle`) · รายงาน `Output/Toby/2026-12-04-avegee-b1.md` (รวมหัวข้อ "รอบ 2") · ใบงาน `Output/Claudy/briefs/2026-12-04-avegee-b1-battle.md` · หลักฐาน `Output/Review/2026-12-04-b1/`
คุณเป้อนุญาตล้าง branch ที่ merge แล้ว · ห้ามแตะ clone ของ Codex app, `.codex-worktrees/`, worktree/branch อื่นของ Toby
คุณเป้ตัดสิน 4 ธ.ค.: "ยมทัตทำดาเมจด้วย" · "เพิ่มปุ่มกล่องยาเพิ่ม สำหรับเติมเลือด"

## สรุปงานของ Toby
- BT1a พุ่งชนวิ่งชนจริง · BT1b การ์ด cutscene ยมทัต · BT2 วัดระยะหลังจัดฉาก หยุดที่ขอบศัตรู · ผู้นำทางร่วมคอมโบ (รอบ 2: ดาเมจ ×2 × atk)
- BT3a ยมทูตหันขวา (`src/battle-facing.js`) · BT3b ปิดพลิกการ์ดกวนอูโซน 2 · BT6 ยมทัต ×1.3 หนุมาน ×1.78 · BT7 `teaRest` ค้างของผู้นำทาง (`bossGuideCombatant`) · BT8 เรืองแสงตามรูปทรง (`drop-shadow`)
- รอบ 2: ปุ่มกล่องยาในจัดทีม (`src/medkit.js`, ไอเท็ม `health` 1 กล่อง → HP 100 ล้างพักฟื้น) + การ์ดยมทัตผู้นำทาง
- เทสต์เต็มรอบแรกตก 16 (14 ฐาน + 2 ที่ Toby แก้แล้ว: `30A`, `F9`) ยังไม่ได้รันเต็มซ้ำ · รอบ 2 ยังไม่ได้เปิดเกมจริง

## ขั้นตอน
1. รีวิว diff: ระยะหยุดคอมโบ/พุ่งชนไม่วิ่งทะลุ · การพลิกภาพไม่พลิกตัวอักษร · ดาเมจผู้นำทางไม่เปลี่ยนฮิตของคนอื่น · `medkit.js` ตัดไอเท็มถูก กดซ้ำตอนไม่มีกล่องไม่ทำอะไร ใช้ในศึกไม่ได้ · เซฟเก่าโหลดได้ · การแก้เทสต์ `30A` `F9` ตรงพฤติกรรมใหม่ · cache id ทั้งสองที่ใน importmap · ไม่มีโค้ดดีบัก
2. merge `--no-ff` · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` 1 รอบ · ข้อตก 14 ข้อต้องตรงรายชื่อ `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt` (ถ้า `G6 zones 2-4` ตก รัน `tests/t3-one-body.test.mjs` เดี่ยวยืนยัน)
3. เปิดเกม Chromium (1600 และ 390×844): ศึกโซน 1 กดพุ่งชน 1 ครั้ง + ประสานพิพากษา 1 ครั้ง (ยามาเห็นตลอด หยุดหน้าศัตรู ยมทัตวิ่งและทำดาเมจ) · เลือกเป้าเรืองแสง · หน้าจัดทีมบนแผนที่: ปุ่มกล่องยาบนการ์ดที่เลือดไม่เต็ม กดแล้ว HP เต็ม กล่องลด 1 · ที่ 390×844 ปุ่มในการ์ดไม่ล้น/ไม่ทับ · console ไม่มี error/404 ใหม่ (404 `crew-summon-hanuman-cutscene.webp` มีอยู่เดิม)
4. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่ (ถ้า Actions ล้ม `No artifacts named "github-pages"` ให้ `gh run rerun`)
5. ล้าง: `git worktree remove /Users/agapae/agapae-work/.toby-worktrees/b1-battle` · `git branch -d toby/b1-battle` · `git push origin --delete toby/b1-battle`

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน · 2. เทสต์ไม่มีข้อตกใหม่ (tests/pass/fail จริง) · 3. ตรวจในเกมข้อ 3 (ภาพไว้ที่ `Output/Review/2026-12-04-b1/dale/`) · 4. push + Pages ตรง SHA · 5. ล้าง branch
บันทึกผล `Output/Dale/2026-12-04-avegee-merge-b1.md`
