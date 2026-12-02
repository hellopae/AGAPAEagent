# Dale: AVEGEE merge E1/E2 (Toby) + งานวาด Codex ที่คุณเป้ผ่านแล้ว · 3 ธ.ค. 2569

repo: `/Users/agapae/agapae-work/AVEGEE` · main `6cdad053` -> **`64640868c76f8ade2307644064af8d43a5d4ae21`** (push แล้ว ไม่ force)

## ผลรีวิว
- Toby `toby/e12` (50 ไฟล์): แก้เฉพาะโค้ดเอฟเฟกต์ (`src/` 11 ไฟล์ + `frontier-fx-mix.js` ใหม่), สคริปต์ bake, flow/mask data (`img/map-zone1/v5-fx/shader/*.flow.png` 26 ไฟล์, `foam-ice-edge.webp`, `img/frontier-route/zone2-3-v5-flow.webp`, `zone3-4-v3-flow.webp`) ไม่แตะภาพศิลป์ · importmap cache id ครบทุกโมดูลที่แก้ (+ `frontier-fx-mix.js` ใหม่) · ไม่มี console.log/debugger/TODO
- เทสต์ที่ Toby แก้ 4 ไฟล์: แก้เฉพาะ assertion ที่ผูกกับ "แบ่งครึ่งซ้าย/ขวา" (clip 736/864, rect .48) แล้วแทนด้วยเงื่อนไขแบบ mix ทั้งภาพ; ยังคงตรวจ reduced-motion, budget มือถือ, ผลเปลี่ยนตามเวลา, ceiling snow ≥3×160 · `scene-fx` แค่ขยาย regex cache id ให้รับ `-eN-xxx` · ไม่พบการลดการตรวจอื่น
- Codex 4 สาขา: แตะเฉพาะ `img/` กับ `docs/art-reviews/` · ขนาด px เดิมทุกไฟล์ (z3 1254x1254, intro-zone2 1672x941, cage 1536x864, harbor 1672x941) · ไฟล์ใหม่ `cut-yomathat-flame-lamp-asia.webp` 1672x941

## Merge (--no-ff เรียงตามใบงาน)
`toby/e12` · `14efada2` (z3 spirits) · `a0025f2b` (zone2 entry + lamp cut) · `56e3246d` (cave/harbor) · `e6cb4a52` (father designs docs) = 5 สาขา
**ไม่ merge** `63f5d248` (วิญญาณโซน 4) และ `c516269f` (ถ้ำบิดา B) — ยังอยู่ทั้ง local worktree + origin

## TX6a ผูกภาพตะเกียง (commit `64640868`)
- `src/z2-gate.js`: เพิ่ม `ART.lamp` = `img/z2-events/cut-yomathat-flame-lamp-asia.webp` และ `art:ART.lamp` ใน `GATE.flameNotice` (UI แสดง `n.art` เป็น `event-alert-foe` เหมือนหน้าต่างอื่น)
- importmap `z2-gate.js` -> `?v=20261126-fb3t7-t8-tx6a-lamp`
- เทสต์ใหม่ท้าย `tests/t5-gate.test.mjs`: flameNotice มี art ตรง path + ไฟล์มีอยู่จริง

## เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs`
- หลัง merge + TX6a: **tests 2714 / pass 2700 / fail 14**
- ฐาน main `6cdad053` (วัดเองใน worktree แยก): 2707 / 2693 / 14 · ชื่อข้อตก 14 ข้อ **เหมือนกันทุกข้อ** (diff ว่าง) -> ไม่มีข้อตกใหม่ (+7 เทสต์ = Toby 6 + TX6a 1)
- ข้อตกเดิม: B12 pause, B3 helper buttons, BALANCE-2 hashes, FB2-v2, J4 prison escort, L2 wording, MAP-Z4, T3/14, zone 1 captain terrace, hand-over 7 import-map, merchant/worker cook, registered owner floor, sim sanity 30 seeds, interrogation roar

## Deploy / ตรวจจริง
- Actions "Deploy Pages" run 46980989813 สำหรับ `64640868`: **completed success** (1m40s)
- `https://hellopae.github.io/AVEGEE/version.json` = `{"build":"64640868",...}` ตรง SHA
- `/img/z2-events/cut-yomathat-flame-lamp-asia.webp` = 200 · `/src/z2-gate.js` ที่ deploy มี `ART.lamp`
- ยังไม่ได้ดูหน้าต่างในเกมด้วยตา (QA: เล่นถึงฉากยมทัตออกจากทีมที่ประตูบูรพา -> หน้าต่าง "ยมทัตฝากไฟไว้ในตะเกียง" ควรมีรูปตะเกียง)

## ล้าง
worktree ลบ 5 (`.toby-worktrees/e12` + Codex 4 run) · branch local ลบ 5 · origin ลบ Codex 4 สาขา (`toby/e12` ไม่เคยอยู่บน origin) · ไม่แตะ clone ของ Codex app

## Rollback
`git revert -m 1` merge commits ตามลำดับ หรือ revert `64640868` อย่างเดียวเพื่อถอยแค่ภาพตะเกียง; ก่อนหน้านี้ main = `6cdad053`
