# Build note: AVEGEE merge TW3c + TW3d + TW3e (ท่าเดินข้างมือเปล่าอสูรผู้ช่วย 4 โซน)

วันที่ 12 ธ.ค. 2569 · ใบงาน `Output/Claudy/briefs/2026-12-12-avegee-merge-tw3cde.md` · repo `/Users/agapae/agapae-work/AVEGEE`

## อะไรเปลี่ยน
| commit บน main | เนื้อหา |
|---|---|
| `92965baa` | `TW3cde:` merge --no-ff ของ `codex/20261212T093107Z-6a320ee9` (dbb055f3 ต่อสายจาก TW3c 7acc46bc + TW3d bc76ef8a) |
| `d10cfe1e` | `TW3e-fix:` ลบเศษหมึกกึ่งโปร่งใสข้างสะโพก th F2/F4 + west F3/F7 ครบทั้ง 3 ไฟล์ต่อโซน (atlas, sheet-v2, rig-v1) + bump `?v=tw3efix` |

### TW3e-fix รายละเอียด
- วิธี: Pillow ลบพิกเซลอัลฟา <=175 ที่หลุดนอกขอบตัวในหน้าต่างสะโพกเล็กๆ 5 หน้าต่าง (+ 3 px ปลายขีด th F4) ตั้งเป็นโปร่งใสเต็ม
- ผล: th 76 px ต่อไฟล์ (F2, F4) / west 170 px ต่อไฟล์ (F3, F7) — ตรวจแล้วทุกพิกเซลที่เปลี่ยนกลายเป็น alpha 0, เปลี่ยนเฉพาะเฟรม 2,4 (th) และ 3,7 (west), ไม่มีเฟรมอื่น/ตัวละครแตะ
- เข้ารหัส WebP lossless เหมือนเดิม (webpinfo: Lossless)
- แท็กรูป: `src/asset-preload.js` กฎ th/west เปลี่ยน `tw3e` -> `tw3efix`; import map ของ asset-preload.js ใน `index.html` ต่อท้าย `-tw3efix`; แก้ 3 เทสต์ที่อ้าง `?v=tw3e` (j4-rooms-colors, p5b-art-insert, worker-walk-a3)
- สคริปต์ที่ใช้อยู่ใน scratchpad (ไม่ commit); หลักฐานก่อน/หลังที่ `evidence-tw3cde/hips-before-2x.png`, `hips-after-2x.png`

## ทำไม
คุณเป้ผ่านท่าเดิน 4 โซนแล้ว (12 ธ.ค.) Claudy เห็นเศษหมึกที่ขยาย 2x จึงสั่งลบก่อนขึ้นเว็บ

## รีวิว diff (ขั้น 1)
- `ffae1b58..dbb055f3` 24 ไฟล์: ภาพ 12 ไฟล์ (3 ชุด x 4 โซน), `?v=` ใน index.html / asset-preload.js, `revisedImageUrl` ใน worker-meal-rig.js และ workers.js (เปลี่ยนแค่ `im.src`), เทสต์ 7 ไฟล์, .gitignore
- ไม่มี `output/` ติดมา, ไม่แตะโค้ดเลือกเฟรม/ไฟล์ carry
- เทียบพิกเซลกับ ffae1b58: ทุกพิกเซลที่เปลี่ยนอยู่ในสี่เหลี่ยมเฟรมเดินข้างของแต่ละไฟล์ (นอกสี่เหลี่ยม = 0 ทั้ง 12 ไฟล์) → carry/ขึ้นลง/ทำงานใน sheet-v2 และ rig-v1 ไม่เปลี่ยน

## เทสต์ (ขั้น 4)
`node --test --test-concurrency=6 tests/*.test.mjs` บน main (d10cfe1e): tests 2950, pass 2950, fail 0

## ตรวจในเกม (ขั้น 5) — `http://127.0.0.1:8942` (เซิร์ฟเวอร์เดิม cwd = /Users/agapae/agapae-work/AVEGEE ไม่ได้ kill)
- Playwright/Chromium สด: 4 โซน, อสูรผู้ช่วยเดินด้านข้างหันขวาและหันซ้าย 16 ก้าวต่อทิศ ผ่านทางวาดจริงของเกม (scene.js -> drawWorker)
- คำขอรูปในเกมได้ URL ใหม่จริง: `worker-th-side-walk-v3.webp?v=tw3efix`, `th-walk.webp?v=tw3efix`, `asia|cyberhell-walk-meal-v4.webp?v=tw3d`, rig `?v=tw3d` ทุกตัว 200, ไม่มี 404, ไม่มี pageerror
- ขาก้าวสลับ ไม่กระพริบ ไม่มีเฟรมว่าง ไม่เห็นเศษหมึก (ภาพใน `evidence-tw3cde/ingame-8942-*`)
- ท่าแบกของ/ขึ้นลง/ทำงาน: ยืนยันด้วยพิกเซลไฟล์ (ข้างบน) + เทสต์ tw1-worker-carry-4dir, worker-walk-a3 ผ่าน ไม่ได้ถ่ายในเกมแยก
- ไม่ได้ทดสอบความกว้างมือถือ (คุณเป้สั่ง Steam first พัก UI มือถือ) — งานนี้เปลี่ยนแค่ภาพ sprite ไม่เกี่ยวกับ layout
- หมายเหตุสำหรับ Chris/QA: ในโซน 3 (west) ช่วง event `westHypnotized` ยังไม่จบ เกมซ่อนอสูรผู้ช่วยทั้งหมด (พฤติกรรมเดิม) ตอนเทสต์ผมสลับสถานะ event เป็น cleared ในหน่วยความจำเท่านั้น

## Deploy (ขั้น 6)
- push `ffae1b58..d10cfe1e` main
- GitHub Actions Deploy Pages run id **48965090282** success
- https://hellopae.github.io/AVEGEE/version.json -> `{"build":"d10cfe1e","time":"2026-12-12T10:49:02.120Z"}`
- ไฟล์บนเว็บขนาดตรงกับในเครื่อง (th atlas 518812 B, west atlas 1307812 B, west rig 1951464 B, th sheet 4073650 B; แฮช atlas ตรงกัน)
- ตรวจซ้ำบนเว็บจริงด้วย Playwright: 4 โซน เดินซ้าย/ขวา ปกติ ไม่มี pageerror (ภาพ `evidence-tw3cde/live-pages-*`)

## ลบ worktree/branch (ขั้น 7)
ลบ TW3e (6a320ee9) -> TW3d (4a5ab00b) -> TW3c (d89cd53a) ทั้ง worktree, branch local และ remote; ก่อนลบเก็บสคริปต์/log (ไม่รวมภาพ) ไว้ที่ `evidence-tw3cde/codex-notes/tw3{c,d,e}/` (ภาพ 128 MB ในโฟลเดอร์ output/coordination ของ worktree หายไปพร้อม worktree ตามใบงาน)
ไม่แตะ worktree อื่น — หมายเหตุ: ยังมี worktree `20261212T063504Z-85e928d4` ที่ชี้ commit 7acc46bc (เท่ากับ TW3c) และ `20261212T050625Z-5604ca1f` เหลืออยู่ ไม่อยู่ในรายการให้ลบ ปล่อยไว้ให้ Claudy สั่งเก็บกวาด

## Rollback
- `cd /Users/agapae/agapae-work/AVEGEE && git revert d10cfe1e` แล้ว `git revert -m 1 92965baa` (หรือ revert ทั้งคู่ตามลำดับ) แล้ว build + push -> Pages deploy ใหม่
- เฉพาะเศษหมึก: revert d10cfe1e อย่างเดียว กลับเป็นภาพ TW3e เดิม
- โค้ดที่ลบไปกู้ได้ด้วย SHA เดิม: TW3e dbb055f3, TW3d bc76ef8a, TW3c 7acc46bc (`git branch <ชื่อ> <sha>`)

## ขั้นตอนตรวจให้ Chris
1. เปิด https://hellopae.github.io/AVEGEE/ (Cmd+Shift+R) แล้วเช็ก `version.json` = d10cfe1e
2. เล่นให้มีอสูรผู้ช่วยเดินมือเปล่าในโซน 1-4 ดูด้านข้างซ้าย/ขวา: ขาสลับ ไม่ไถล ไม่กระพริบ ไม่มีขีด/จุดดำข้างสะโพก
3. ท่าแบกของ ขึ้นลง และทำงาน ต้องเหมือนเดิม
