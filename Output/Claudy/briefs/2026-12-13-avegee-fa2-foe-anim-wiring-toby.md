# ใบงาน Toby FA2 — ให้เกมเล่นท่าโจมตี / ไม้ตาย / ล้ม ของศัตรูจาก atlas ที่วาด · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` (main ed959bf0) · ทำใน worktree ใหม่ `/Users/agapae/agapae-work/.toby-worktrees/fa2` branch `toby/fa2-foe-anim` · **ห้าม merge/push main** (Dale รีวิว+merge) · commit ใน branch ได้

## ที่มา
คุณเป้ 13 ธ.ค. ขอท่าโจมตี ท่าไม้ตาย (โหยหวน/โจมตีหมู่) และท่าล้ม ให้ศัตรูครบทุกตัว (~134 ตัว)
แผน Astra (อ่านหัวข้อ 2, 4.3–4.5, 6, 7 ก่อนเริ่ม): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-13-avegee-foe-anim-plan.md`
ปัญหาหลักที่ Astra พบ: ต่อให้วาดครบ โค้ดตอนนี้ **ไม่หยิบ** atlas ของ mob/soul (`bossSpriteKey()` คืน null → ข้าม) · ไม่มี mode `heavy`/`group` · boss ไม่มีทางหยิบ `:ko` · วิญญาณสลับ `src` เป็นภาพตกใจก่อน KO → key ผิด (`foe:soul-pol-scared`)
**คู่ขนาน**: Codex กำลังวาด pilot FA1 (เปรต นักการเมืองใหญ่ ยมทัต) ตามใบงาน `Output/Claudy/briefs/2026-12-13-avegee-fa1-foe-anim-pilot-art-codex.md` — ใช้ชื่อ key/ไฟล์/mode ตามนั้น

## ขอบเขต (ทำตามแผน Astra 2.4)
1. **ตัวเลือก key กลาง** สำหรับศัตรู: บอสเดิม `boss:<zone>:<id>` · ทีมถูกควบคุม `crew:<zone>:<id>` · อื่น ๆ `foe:<standingStem>` · KO รองรับ `<key>:ko` และ key เก่า `foe:<stem>:ko` (17 ภาพเดิมต้องยังทำงาน) · ค้นหา record แยก mode ได้แบบ `<key>:<mode>` (`recordFor()` รองรับรูปแบบนี้แล้ว)
2. **เก็บ standing key ตั้งแต่สร้างศัตรู** (`standingSrc`/`combatKey`) ใช้ตลอดการต่อสู้ — ภาพตกใจ/caught-lie มุมล่างขวายังแสดงได้ตามเดิม แต่ key/สเกล/anchor ใช้ภาพยืน
3. **เลือก mode** ตามลำดับ: ko → hurt → ท่าเฉพาะ skill id (ถ้ามี) → group (groupHit ที่ `phase==='use'`) → heavy (heavyHit ที่ใช้จริง) → attack → idle/ภาพยืน · ไม่มีไฟล์ heavy/group → ถอยไป attack · ไม่มี atlas เลย → พฤติกรรมเดิมทุกอย่าง (ภาพยืนพุ่ง + FX, KO จาง/ภาพนอนเดิม) · ห้ามตัดสินจาก `b.ultimate` อย่างเดียว (แผน 2.4 ข้อควรระวัง)
4. **ทิศ**: atlas ศัตรูใหม่วาดหันซ้ายแล้ว (`face=1`) อย่าพลิกซ้ำด้วย `FOE_DRAWN_FACING_RIGHT` · atlas ยืมของ crew ยังเป็น -1 ตามเดิม
5. **จังหวะ**: contact ของ mode ใช้ข้อมูลเดียวกันทั้งตัวเล่นภาพ กล้อง FX (`poseContactMs` vs `strikeTime` ต่างกัน 120 ms — แผน 7.1) · ไม้ตายที่มีการ์ดเต็มจอ ต้องเห็นท่าตัวละครหลังการ์ด
6. **FX `foe_wail`** ใน `src/battle-fx.js` ต่อจาก `R.foe_ult` ใช้ texture วงแหวนเดิม ปล่อยคลื่นจากตัวศัตรูไปทางทีม ใช้กับ group ของ mob/soul (`wailSwarm`, `curseChorus`)
7. **KO ไม่ซ้อน**: atlas KO ที่วาดแล้วต้องไม่โดน CSS จาง/จมซ้อน (`src/battle-turns.css`)
8. **ปลดระเบิด `scripts/add-ko-poses.py`**: ห้ามลบ `:ko` record ที่ไม่ได้มาจากโฟลเดอร์ที่สคริปต์ดูแล (แผน 6.2)
9. **สคริปต์ลงทะเบียนใหม่** `scripts/add-foe-combat.py` (หรือ .mjs): อ่าน `img/foe-combat-v1/<stem>/<mode>.webp` + `img/boss-combat-v1/<zone>/<id>-{group,heavy,ko}.webp` + `records.json` จาก docs/art-reviews → เขียน record ลง manifest โดยไม่แตะ record อื่น · bump `?v=` ของ manifest ทุกที่ที่โหลด
10. **เทสต์**: ขยาย `tests/combat-sprites.test.mjs` `tests/f8-ko-pose-files.test.mjs` `tests/soul-poses.test.mjs` (+ไฟล์ใหม่ถ้าจำเป็น) ใช้ record ทดลองใน fixture (เช่นยืม atlas crew มาเป็น `foe:mob-pret:attack` ในเทสต์เท่านั้น) ครอบ: key ของ mob/soul/boss, soul หลังสลับภาพตกใจยังได้ key เดิม, fallback ไม่มี atlas = พฤติกรรมเดิม, เลือก group/heavy/attack ถูก, 17 KO เดิมยังหยิบได้ · `npm test` (หรือคำสั่งเทสต์ของ repo) ผ่านทั้งหมด

## ข้อห้าม
- ห้ามแก้ภาพ/วาดภาพ · ห้ามแก้ `img/combat-animation-v1/manifest.json` ใน branch นี้ (pilot ลงทะเบียนหลัง FA1 ผ่าน) ยกเว้นเทสต์ fixture แยกไฟล์
- ห้ามเปลี่ยนสมดุลเกม/ดาเมจ/เงื่อนไขสกิล · ห้ามเปลี่ยนพฤติกรรมฝ่ายเรา
- ทำงานใน worktree ของตัวเองเท่านั้น (ไฟล์ค้างใน main checkout อาจเป็นงาน Codex app — อย่าแตะ)

## เกณฑ์รับงาน (Dale รีวิว)
1. เทสต์เดิม + ใหม่ผ่านทั้งหมด (แนบผล)
2. ไม่มี atlas ใหม่ = เกมเหมือนเดิมทุกอย่าง (ยืนยันด้วยเทสต์ + เปิดฉากสู้เปรต/วิญญาณ/ยมทัตบนเครื่อง ถ่ายภาพหลักฐานลง `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fa2/`)
3. ข้อ 1–9 ครบ · โน้ตสั้นไทย `docs/handoffs/2026-12-13-fa2-foe-anim-wiring.md`: วิธีลงทะเบียน atlas ศัตรูใหม่ทีละตัว (ให้ Claudy/Codex ใช้ต่ออีก ~130 ตัว)
4. รายงานกลับ: branch, commit, ไฟล์ที่แก้, ผลเทสต์, จุดที่ยังไม่แน่ใจ
