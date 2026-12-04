# Dale · AVEGEE merge B1 ฉากต่อสู้ (Toby) · 4 ธ.ค. 2569

ใบงาน `Output/Claudy/briefs/2026-12-04-avegee-merge-b1.md` · **ผล: PASS**

## สรุป
- merge `toby/b1-battle` (12 commit, HEAD `6f3db2b2`) เข้า `main` แบบ `--no-ff` → SHA ใหม่ **`0b20bb5b194c9de0cf69d2ad3861bfbf664596e7`** (ฐานเดิม `3a39a1cd`) · push `origin main` สำเร็จ ไม่ force
- Pages deploy สำเร็จ (Actions "Deploy Pages" 1m19s) · `https://hellopae.github.io/AVEGEE/version.json` = `{"build":"0b20bb5b","time":"2026-12-04T12:57:09.791Z"}` ตรง SHA · `src/medkit.js` บน Pages ตอบ 200
- ล้าง worktree `/Users/agapae/agapae-work/.toby-worktrees/b1-battle`, branch local `toby/b1-battle` (`-d` สำเร็จ ยืนยันว่า merge แล้ว), branch remote ลบแล้ว · ไม่แตะ `.codex-worktrees/` หรือ clone ของ Codex

## เกณฑ์รับงาน
1. **รีวิว diff ผ่าน** (ดูรายละเอียดด้านล่าง)
2. **เทสต์เต็ม** `node --test --test-concurrency=6 tests/*.test.mjs` หลัง merge 1 รอบ (12 นาที): **tests 2840 / pass 2826 / fail 14 / cancelled 0 / skipped 0** · รายชื่อ 14 ข้อที่ตก **ตรงกับ** `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt` ทุกบรรทัด (เทียบด้วย diff ชื่อเทสต์ ไม่มีส่วนต่าง) · `G6 zones 2-4` ไม่ตก · ไม่มีข้อตกใหม่ (`30A`, `F9` ที่ Toby แก้ ผ่าน) · เทสต์ใหม่ 12 ข้อใน `tests/b1.test.mjs` ผ่าน
3. **ตรวจในเกมจริง Chromium** (รัน static server จาก main หลัง merge, สคริปต์ Playwright ใช้ `scripts/scene-fx-evidence.py` เป็นฐาน) ภาพ/คลิปเฟรมที่ `Output/Review/2026-12-04-b1/dale/` — ผลด้านล่าง
4. push + Pages ตรง SHA ✔
5. ล้าง branch ✔

## รีวิว diff (ข้อ 1)
- ระยะหยุด/พุ่งชน: `flameCharge` เข้า `MELEE_ACTIONS`; ฉาก `breachFinale` ถูกยกเว้นไม่ใช้ท่านี้ · วัดระยะซ้ำหลัง `paint()` (หลัง `.turn-forward`) จากขอบศัตรูที่หันเข้าหาผู้วิ่ง ไม่ทะลุ (ยืนยันในเกม)
- การพลิกภาพ: พลิกที่ค่า `face` ของ atlas (`teamAtlasFace`/`foeAtlasFace`) และ cutscene การ์ดกวนอู (ภาพเท่านั้น ชื่อท่าเป็น HTML แยก) → ไม่พลิกตัวอักษร
- ดาเมจผู้นำทาง: เปลี่ยนเฉพาะ filter `!a.guestGuide` ใน `teamCombo` + ใช้ `game.allyStats` · ฮิตของคนอื่นไม่เปลี่ยน (เทสต์เทียบเป๊ะ) · เพดานบอส 60% คงเดิม
- `medkit.js`: ตัดไอเท็มถูก (กล่อง `health` ก่อน ชนิดใหญ่ท้ายสุด, `cost:1`), `canUseMedkit` ต้อง `!g.battle && !g.over && needsMedkit && มีกล่อง` → กดซ้ำตอนไม่มีกล่อง/ในศึกไม่ทำอะไร · ไม่มีฟิลด์ใหม่ในเซฟ (ใช้ `inventory/morale/recoverUntil/teaRest` เดิม) → เซฟเก่าโหลดได้ · `finishRecoveryRest` ใช้ `returnAt` ที่ `startRecoveryTeaRest` ตั้งเสมอ จึงไม่พังกับผู้นำทาง
- เทสต์ `30A` (รายชื่อการ์ดไม่พลิกเพิ่มกวนอูโซน 2) และ `F9` (cache id `command-wheel.css` เพิ่ม `-b1`) ตรงพฤติกรรมใหม่ ไม่ได้ผ่อนเงื่อนไขเพื่อให้ผ่าน
- cache id: ทุกโมดูลที่แก้ได้ `-b1` ใน importmap (รวมรายการ alias `?v=` เดิมของ `battle-facing`/`game`) + `<script src=ui.js>` + `<link>` CSS 2 ไฟล์ · `medkit.js` มีรายการ importmap `?v=b1` (เทสต์ "hand-over 7" ผ่าน)
- ไม่มี `console.log`/`debugger`/TODO ใน diff

## ผลตรวจในเกม (ข้อ 3)
| รายการ | 1600×900 | 390×844 |
|---|---|---|
| พุ่งชนเพลิง (ศึกโซน 1 มียมทัตผู้นำทางในทีม) | การ์ด cutscene ขึ้นก่อน · ยามาวิ่งไปถึงตัวศัตรู ตัวเลขดาเมจขึ้นตอนชน แล้ววิ่งกลับ ยามาเห็นตลอด | ผ่าน (ตำแหน่งวิ่ง→ชน→กลับต่อเนื่อง ไม่ทะลุ) |
| ประสานพิพากษา | นิรา 60, **ยมทัต 70**, ยามา 120 — ทั้ง 3 วิ่งเข้าไปหยุดชิดหน้าศัตรูทีละคน เห็นครบทุกเฟรม ยมทัตมีตัวเลขดาเมจจริง (35×2) | ผ่าน ดาเมจเท่ากัน |
| เลือกเป้า / เรืองแสง | ไม่มีกรอบสี่เหลี่ยม เรืองตามรูปทรง · ตัวที่ชี้เรืองแรงขึ้น (`drop-shadow` 3 ชั้น) | ผ่าน |
| หน้าจัดทีม ปุ่มกล่องยา | ขึ้น 3 การ์ด (ทัณท์ นิรา ยมทัต) เมื่อ HP ไม่เต็ม · กด → HP เต็ม 100 กล่อง 2→1 · กดที่ยมทัตผู้นำทาง → 100 กล่อง 1→0 · ไม่มีกล่อง: ปุ่มจาง `title` "ไม่มีกล่องยาในกระเป๋า" บังคับกด HP ไม่เปลี่ยน | ปุ่ม 44×44 อยู่ในการ์ด (`scrollWidth ≤ clientWidth` ทุกการ์ด) ไม่ล้นไม่ทับ |
| console | ไม่มี error/404 ใหม่ (`errs` ว่างทั้งสองความกว้าง; 404 `crew-summon-hanuman-cutscene.webp` เดิมไม่ปรากฏเพราะไม่ได้เรียกหนุมาน) | เหมือนกัน |

**ไม่ได้ตรวจ:** BT3a/3b/6/7 ในเกม (ใบงานข้อ 3 ไม่กำหนด; Toby มีหลักฐานของตัวเองใน `Output/Review/2026-12-04-b1/` และมีเทสต์ครอบ) · fps ≤3% (Toby วัดไม่ได้ เครื่องโหลด, ผมไม่ได้วัดเช่นกัน — แนะนำ Chris/คุณเป้ดูบนเครื่องไม่โหลด) · ตรวจจอ 360px ด้วยตา ไม่ได้ทำ

## วิธีตรวจ / ย้อนกลับ
- ตรวจ: เปิด `https://hellopae.github.io/AVEGEE/` (รีเฟรชแข็ง) → ใส่ผู้นำทางโซน 1 ในทีม → ศึก: พุ่งชนเพลิง และประสานพิพากษา · เปิด "จัดทีม" บนแผนที่ ดูปุ่มกล่องยาบนการ์ดที่ HP ไม่เต็ม
- ย้อนกลับ: `git revert -m 1 0b20bb5b` แล้ว push `main` (merge commit; parent 1 = main เดิม `3a39a1cd`) — branch ถูกลบแล้ว แต่ commit ของ Toby ยังอยู่ใน history (`6f3db2b2`)
- ข้อสังเกตนอกขอบเขต: 404 `crew-summon-hanuman-cutscene.webp` ยังอยู่ (มีมาก่อน); ท่ายืน atlas ของกวนอูโซน 2/4 ติดขอบเฟรม (ข้อ 3 ใน "สเปกอาร์ต" ของ Toby) รอ Codex วาดใหม่
