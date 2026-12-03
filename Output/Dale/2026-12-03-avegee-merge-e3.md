# Dale — AVEGEE merge E3/E1b (toby/e3) — 3 ธ.ค. 2569

**ผล: PASS (5/5)** · main = `4e34b9e3` · Pages version.json = `4e34b9e3` (Deploy Pages success) · repo `/Users/agapae/agapae-work/AVEGEE`

## ทำอะไร
- merge `--no-ff` `toby/e3` (5 commit) -> `5f1d2713`
- ข้อตัดสิน 1 -> commit แยก `4e34b9e3`: `floorClipZone(zone) = zone !== 'th'` ใน `src/town-shade.js`; ธง `floorClip` ตั้งเฉพาะเมื่อ `activeTownZone()` ไม่ใช่ `th` (โซน 1 = `th`; โซน 2-4 = asia/west/cyberhell ยังตัดเงา) · signature ของ shade มีโซนอยู่แล้ว + `onTownLayoutChange` รีเซ็ต -> สลับโซนแล้ว caster สร้างใหม่ ไม่ค้าง · cache id `town-shade.js` (2 ที่ใน index.html) เพิ่ม `-z1noclip` · เทสต์ใหม่ใน `tests/e3-shadow-clip.test.mjs` (th = 0 ต้นถูกตัด, asia/west = 70 ต้น, กลับ th = 0)

## เกณฑ์รับงาน
1. รีวิว PASS: diff แตะโค้ด/ข้อมูลเท่านั้น; `img/tree-clumps/*` เป็นไฟล์ใหม่ทั้งหมด (json + labels.webp, ไม่มี M/D ของภาพต้นไม้เดิม); ไม่แตะ walk mask/สะพาน/รั้ว/ตำแหน่งอาคาร; importmap ครบทุกโมดูลที่แก้ (route-geometry, town-scenery x3, art, town-shade x2, frontier-ambient, frontier-fx-mix, tree-sway, tree-wind, tree-shadow-clip); ไม่มี debugger/console.log (มี `console.warn` เดียวใน tree-sway เป็นตัวป้องกันภาพไม่ตรงข้อมูล ไม่ใช่ดีบัก); เทสต์ `fb3-t9-trees` ที่ลบ 2 ข้อ (swayBandOffset / drawSwayingTree แบบแถบเก่า) ถูกแทนด้วย `e3-tree-clumps.test.mjs` ข้อตรวจอื่นยังอยู่; `scripts/e3-*.py` ไม่ถูกเกมเรียก และ deploy allowlist คัดลอกเฉพาะ index.html/src/img/audio -> ไม่ขึ้นเว็บ
2. PASS: โซน 1 ไม่ตั้ง floorClip (ใช้เส้นทางวาดเงาเดิมก่อน E3b) · โซน 2/3/4 ตัดที่ขอบพื้น (เทสต์พฤติกรรมยืนยัน)
3. PASS: เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` = **2730 tests / 2716 pass / 14 fail / 0 cancelled** · รายชื่อ 14 ข้อที่ตก เท่ากับ `Output/Review/2026-12-03-e3/full-test-failures-14.txt` ทุกชื่อ ไม่มีข้อตกใหม่
4. PASS: Chromium headless (local + หน้า live) โซน 1 และโซน 2 โหลดได้ ไม่มี pageerror · console ไม่มี error ใหม่ (เหลือแค่ warning ของ Canvas2D/GL และ `requestfailed blob:` ของภาพ preload ซึ่งมีใน baseline `64640868` เหมือนกัน) · ต้นไม้ขยับ: บังคับลม 1.2 เทียบ 0 ที่เวลาเดียวกัน โซน 2 ต่างกัน ~47-60k px (baseline ไม่มี tree-wind = ~2k px noise)
5. PASS: push `64640868..4e34b9e3` (fetch แล้ว origin ไม่ขยับ, ไม่ force) · `https://hellopae.github.io/AVEGEE/version.json` = `{"build":"4e34b9e3"}` · ล้างแล้ว: worktree `.toby-worktrees/e3` ลบ, branch `toby/e3` local ลบ (origin ไม่เคยมี branch นี้ — Toby ไม่ได้ push)

## ย้อนกลับ
`git revert -m 1 5f1d2713 4e34b9e3` (หรือ revert เฉพาะ `4e34b9e3` เพื่อกลับไปตัดเงาโซน 1 ด้วย) แล้ว push ตามโปรโตคอล
## หมายเหตุ
- ไม่แตะ clone ของ Codex app · ต้นไม้ชายแดนยังไม่ไหว (รออาร์ตแยกชิ้น ตามคำตัดสินข้อ 2)
- โซน 4 (cyberhell) ยังตัดเงา ตามที่ใบงานไม่ได้ยกเว้น — ถ้าคุณเป้ต้องการให้โซน 4 เหมือนโซน 1 แก้ที่ `floorClipZone` บรรทัดเดียว
