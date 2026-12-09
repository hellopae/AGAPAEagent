# AVEGEE · merge FN1/GT1/GT2 + NM1 + T1 (3 branch Codex) -> main

ใบงาน: `Output/Claudy/briefs/2026-12-10-avegee-merge-fn1-nm1-t1.md` · Dale · 10 ธ.ค. 2569

## ผลลัพธ์
- main (hellopae/AVEGEE) `721c87c8` -> **`3f983a77`** (push แล้ว) · live `https://hellopae.github.io/AVEGEE/version.json` = `{"build":"3f983a77"}`
- เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs`: **tests 2898 · pass 2898 · fail 0 · cancelled 0 · skipped 0** (ก่อนหน้า main ตก 17)
- ไม่มี `npm run build` ในโปรเจกต์ (static site, ไม่มี package.json) · Pages deploy ผ่าน allowlist (`src img audio index.html`) -> ไฟล์ใหม่ `img/frontier-rails/*` และ `src/frontier-rail-art.js` ตอบ 200 บน live

## Commit (merge --no-ff ทีละอัน ตามลำดับ)
| ลำดับ | SHA | branch | ข้อความ |
|---|---|---|---|
| 1 | `d2f3c8be` | `codex/20261209T190532Z-55ad6632` (a79aeab8) | FN1/GT1/GT2: ... |
| 2 | `29e1e411` | `codex/20261209T201142Z-6e8ec3b9` (fa1b3857) | NM1: ... |
| 3 | `e2a4dce6` | `codex/20261209T203533Z-f551320b` (df38fed6) | T1: ... |
| 4 | `3f983a77` | (แก้เอง) | T1: เทสต์ `fn1-border` รับ tag `-t1-handbook` ท้าย ui.js |

## ที่แก้ตอน merge
- **ชน index.html (merge 1)** — import map ?v= : ใช้ค่าฝั่ง main (มี `-pf-border34-r2` ของ PF1/FX1/ZM1) แล้วต่อท้าย `-20261210-fn1` ของ Codex; เพิ่ม key `frontier-rail-art.js`; แท็ก `<script src="src/ui.js?v=…">` ตรง import map (เทสต์ FN1 ตรวจ)
- **ชน src/dungeon-view.js** — รวม import `drawRouteTerrain` (ZM1) + `compareSceneryDepth` (FN1) และคง `ctx.imageSmoothingQuality='high'` + sort แบบใหม่
- **ชน src/frontier.js** — คง `courtyardTerrain` (ZM1 tile cache) + foreground แบบ `stripPiece` (FN1); รวม import เป็นบรรทัดเดียว
- **ชน index.html (merge 3)** — ui.js ต่อท้าย `-t1-handbook`; เพิ่ม alias `scene.js?v=mapfx-m1-l1` ของ T1 โดยใช้ค่า scene ฝั่ง main (มี pf-border34-r2)
- เทสต์ `tests/fn1-border.test.mjs` ข้อ "cache keys" ตกหลังรวม T1 (regex `…fn1$`) -> ปรับเป็น `…fn1(?:-t1-handbook)?$` ไม่ลบ assert

## หลักฐานภาพ (ไม่เข้า main)
- ย้ายออกจาก `output/review/2026-12-10-fn1-border/` และ `output/review/2026-12-10-nm1-thanthabodi/` ใน repo -> `Output/Review/2026-12-10-fn1-border/` , `Output/Review/2026-12-10-nm1-thanthabodi/` (ใบงานระบุเฉพาะ FN1; NM1 มี PNG 2 ไฟล์ 1 MB ทำเหมือนกัน)
- ผลตรวจของ Dale บน build ที่ merge แล้ว: `Output/Review/2026-12-10-fn1-border/dale-verify/`

## ตรวจ FN1 ในเกมจริง (Chromium, 127.0.0.1:8942 รันจาก clone ของเรา · build ที่ merge)
วิธี: จำลองเซฟเก่าที่ยามายืนบนจุดต้องห้ามในรูป 1–2 ของคุณเป้ แล้วเปิดฉาก / ยืนที่พื้นชิดฐาน แล้วกดปุ่มดันเข้าราว 2.5 วิ · ใช้ `dungeonNavigation().walkable` / `frontierWalkable` ของเกมเอง ไม่มี pageerror ใน 8 รอบ
| ฉาก | จุดต้องห้าม (1672x941) | ผล |
|---|---|---|
| ทาง 1–2 | (504,583) | เซฟเก่าถูก snap เป็น (506.5,580.5) เดินได้ · ดันลงตามแนวสะพานไม่ทะลุราว |
| ทาง 2–3 | (993,751) | snap เป็น (992.5,745.5) · ดันลงหยุดที่ y 745.99 (เดินได้) |
| ทาง 3–4 รูป 1 สะพานบ้านพ่อค้า | (1272,385) | snap เป็น (1265.5,382.5) · ดันขวาไม่ขยับ |
| ทาง 3–4 รูป 2 ราวริมลาน | (652,436) | snap เป็น (645.5,431.5) · ดันลงไม่ขยับ · ภาพครอปราวบังยามาเมื่อยืนหลังราว |
| ลานโซน 1 | (229,485) | snap เป็น (232.5,499.5) · ดันซ้ายหยุดที่ x 243.7 |
| ลานโซน 2 | (28,508) | snap (27.5,503.5) · ดันซ้ายไม่ขยับ |
| ลานโซน 3 | (60,509) | snap (59.5,501.5) · ดันซ้ายไม่ขยับ (ต้นสนบังยามา ตามภาพ) |
| ลานโซน 4 | (460,690) | snap (459.5,687.5) · ดันลงไม่ขยับ |
ทุกกรณี forbiddenWalkable=false, ตำแหน่งหลัง snap/ดัน walkable=true
- **ทางลานประตูโซน 2/3 (ไป 1+3 / 2+4)**: ยืนยันด้วยชุดเทสต์ `fn1-border` (GT: ทางซ้าย/ล่างแต่ละลาน arm แยกกัน, ไม่ออกตอนสู้/ฟื้นตัว) + `t8c-return` ผ่านบน build ที่ merge · ภาพเดินข้ามจริง 4 ทางใช้ `travel.json` ของ Codex (บน branch ก่อน merge) — Dale **ไม่ได้** เดินข้ามประตูซ้ำใน browser บน build ที่ merge

## NM1
`git grep "บิดาทัณฑสูร|Tanthasura’s Father|Tanthasura's Father|Father of Tanthasura" -- src index.html` ว่าง · ชื่อใน `src/z1-yomathat.js`/`src/z4g-return.js` เป็น "ทัณฑบดี" / "Thanthabodi"

## T1
ตรวจ diff เทสต์ 14 ไฟล์: แต่ละไฟล์ assert ที่เพิ่ม >= ที่ลบ และตารางในรายงาน Codex ระบุ "บั๊กจริง" 4 ข้อ (C1, N1 release URLs, interrogation-picker, N4) แก้ที่ src/index.html/ui.js ไม่ใช่แก้เทสต์ · `src/ui.js` เพิ่ม `keeperCaseGuideHtml` + ตัวเลือกรูป profile ในคู่มือ

## Cleanup
ลบ worktree + branch local + remote ของ 3 run แล้ว (0 เหลือ) · ไม่แตะ branch/worktree อื่น · `.codex-worktrees/` ที่ untracked ใน clone เดิมไม่แตะ

## วิธีตรวจ (Chris/คุณเป้)
1. `https://hellopae.github.io/AVEGEE/` hard reload -> เข้าลานประตูโซน 2/3 ลองเดินชิดรั้ว/เสา ราวบังยามาเมื่อยืนหลัง
2. ทาง 3–4 สะพานบ้านพ่อค้า + ราวริมลาน ลองเดินชิดราว
3. ฉากถ้ำโซน 1 ที่ทัณฑบดีคุย ชื่อเป็น "ทัณฑบดี"

## Rollback
ที่ clone `/Users/agapae/agapae-work/AVEGEE` (ห้าม force push):
```
git revert --no-edit 3f983a77
git revert -m 1 --no-edit e2a4dce6 29e1e411 d2f3c8be
git push origin main
```
(กลับถึง `721c87c8` ในแง่เนื้อไฟล์ · ถ้าจะแค่ถอด FN1: `git revert -m 1 d2f3c8be` อาจชน index.html ?v= ต้องแก้ด้วยมือ)

## ข้อสังเกตให้ Claudy
- รอบที่ 2 ของ `.codex-worktrees/` ใน clone ยัง untracked เหมือนเดิม (ไม่ใช่ของงานนี้)
- ไม่มีของค้าง
