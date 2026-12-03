# Dale — AVEGEE merge N1 + Codex C9/C10/C13/C15 (3 ธ.ค. 2569)

ฐาน main `3540c5f7` · สถานะ: กำลังทำ (ไฟล์นี้อัปเดตเป็นระยะ)

## ความคืบหน้า
- [x] 1 รีวิว diff N1 (ผ่าน — ดูด้านล่าง)
- [x] 2 รีวิวภาพ Codex (ผ่าน)
- [x] 3 merge ทีละ branch (local branch `dale/n1-merge`, ยังไม่ push)
- [x] 4 เทสต์เต็ม: tests 2775 · pass 2761 · fail 14 (ชุดเดียวกับฐาน ไม่มีข้อใหม่)
- [ ] 5 เล่นเกม headless
- [ ] 6 push + Pages
- [ ] 7-8 ล้าง branch

## รีวิว N1 (ข้อ 1)
- `walk.js`: footholds จำกัดรัศมี 180 หน่วยรอบสะพาน (th ใช้รางของ asia B–E ด้วย) ทุกเส้นยังตรวจ `clearLine` บนพื้นจริง ทะลุกำแพงไม่ได้ · wall-slide ใน `stepTo` เบี่ยงสูงสุด 75 องศาเฉพาะ `isNarrowSpot` ที่ลานกว้างหมุนได้แค่ 0.35 rad · import `town-bridge-rails.js` มีใน importmap
- `dungeon-navigation.js`: ไถขอบเฉพาะเมื่อสองแกนเดิมไม่ขยับ ไม่เปลี่ยนเส้นทางปกติ
- `town-shade.js` + `town-shadow-ground*.js`: `shadowFloorFor` ใช้มาสก์สีพื้น + พื้นเดิน เฉพาะโซน th · ไม่มีภาพถูกแก้
- `frontier-layout-*` 3 ไฟล์: เปลี่ยนเฉพาะบรรทัดมาสก์/corridor · `scripts/build-border-walkmask-n1.py --check` exit 0 (RLE ตรงกับ PNG ต้นทาง)
- cache id: ทุกโมดูลที่แก้ bump ครบ ทั้ง 2 ที่ใน importmap (`walk.js?v=k1d` ใช้ key เดียว, `town-shade` 2 key) · ไม่มี console.log/debugger ใน src
- deploy allowlist (`.github/workflows`): คัดลอกเฉพาะ index.html, src, img, audio → `scripts/`, `art-src/`, `docs/`, `tests/` ไม่ขึ้นเว็บ
- เทสต์เก่า 6 ไฟล์ที่ปรับ: ปรับเฉพาะพิกัด/ขนาดที่ตามพื้นใหม่ ไม่ลบ assertion ที่ยังใช้ได้; `b34` ข้อ baked trees ตัดเพราะพิกัดอ้างอิงเก่าไม่ตรงพื้นใหม่ (ตรงเหตุผลที่ Claudy รับ)
## รีวิวภาพ Codex (ข้อ 2)
ทุกไฟล์ใหม่เป็น VP8L lossless · ใหญ่สุด `nira-th.webp` 2.0 MB, `boss-tester-v2.webp` 1.6 MB (เดิม 1.5 MB) ไม่มีไฟล์ผิดปกติ · C15 ไม่แตะ `crew-nira-walk-v2.webp` และไม่แตะ `src/` (ไม่มี M ใน img ยกเว้น manifest ของ C9) · `docs/art-reviews/` ไม่ขึ้นเว็บ · ไฟล์ rig ใหม่ใน `img/nira-rig-v1/th/` ขึ้นเว็บแต่ยังไม่มีใครเรียก (~4.5 MB)
## C9 cache id
manifest fetch query `?v=night-v1-p9-ko-c-fb3t2` ใน `src/combat-sprites.js`, `src/ui.js`, `src/battle-fx.js` → `...-c9` · bump โมดูลทั้งสามใน importmap (ui.js มี script tag + importmap = 2 ที่, combat-sprites/battle-fx 2 key ละ) ด้วย `scripts/bump-cache-id.py c9` · commit `e041659e`

## ผลสุดท้าย: PASS

**main ใหม่ = `b7cafd5f`** (ฐานเดิม `3540c5f7`) · push แบบ fast-forward ไม่ force · Pages deploy สำเร็จ `https://hellopae.github.io/AVEGEE/version.json` = `{"build":"b7cafd5f"}`

ลำดับ merge (`--no-ff`): `toby/n1` (343ef8b2) → C9 (3af6d46f) + commit bump cache id (e041659e) → C10 (64d8d510) → C13 (e7dfe195) → C15 (b7cafd5f) · ไม่มีชนกัน

### เทสต์เต็ม (หลัง merge ครบ ก่อน push)
`node --test --test-concurrency=6 tests/*.test.mjs` → **tests 2775 · pass 2761 · fail 14** · ชื่อ 14 ข้อที่แดง = ชุดเดียวกับฐาน `full-test-failures-14-final.txt` ทุกข้อ (เทียบด้วย diff ไม่มีข้อใหม่ ไม่มีข้อหาย) · รายชื่อ: `Output/Review/2026-12-03-dale-merge-n1/full-test-failures-14.txt`

### เล่นเกมจริง (Chromium headless, เซิร์ฟเวอร์ local ของ main ที่ merge แล้ว)
- ชายแดน 1-2 / 2-3 / 3-4 ทางแคบ 5 จุด × 2 ทิศ: **เมาส์ถึงทั้ง 10 ทิศ** (ratio 0.91–1.06, กระตุก 0, หยุด 1 ครั้งที่ 3-4 ไป = pop-up เนื้อเรื่อง) · **คีย์ถึงทั้ง 10 ทิศ ติด 0** · errors [] ทั้ง 3 เส้น
- สะพานเมืองโซน 1 A–E × 2 ทิศ จอ 1440×900: เมาส์ถึงทั้ง 10 (ratio 0.90–1.01 · สะพาน B 1.00 ทั้งสองทิศ) · คีย์ถึงทั้ง 10 · รอบแรกมี `C fwd` ติด 28 sample ตอนเครื่องโหลดสูง (load ~19 จากเทสต์ร่วม) รันซ้ำตอนเครื่องว่าง ติด 0 ทุกสะพาน
- จอ 390×844: B–E เมาส์/คีย์ถึงทุกทิศ · A กลับถึง · A ไป เมาส์ไม่ได้ทดสอบ (สะพาน 311 หน่วยไม่พอดีจอ 390 บอทคลิกปลายไม่ถึง — ขอบเขตบอท เหมือนที่ Toby รายงาน) · errors []
- NPC โซน 1 เดิน 60 วินาที (taan, nira) เทียบ baseline `3540c5f7`: ไม่ไถติดรั้วผิดปกติ — "อยากเดินแต่นิ่ง" N1 10/7 sample จาก 120 vs baseline 7/3 · ระยะเดินรวมใกล้กัน (209/359 vs 173/365) · ข้อจำกัด: เซฟทดสอบเป็นเกมใหม่ ยังไม่มีคนงาน (workers) ให้ดูตรงๆ — คนงานใช้ `stepTo` เหมือนกัน มีเทสต์ `worker-*`/`t3-one-body` ผ่านครบ
- เงาต้นไม้โซน 1: ดูภาพ diff ของ Toby (`Output/Review/2026-12-03-n1/shadow/`) — ม่วง (เงาหายจากหน้าผา/ลาวา) ตรงขอบหน้าผา เงาบนลานคงเดิม · ผมเทียบ main เก่ากับใหม่ที่ตำแหน่งต้นไม้เดียวกัน ไม่เห็นเงาล้นหน้าผา
- **C9 บอสเทวดาโซน 2 (คุโรฮะ)**: เปิดศึกจริงด้วย `scripts/boss-skills-evidence.py asia-kuroha` ทั้ง 1792×958 และ 390×844 — ปีกครบ ไม่ล้นช่อง การ์ดท่าพิเศษเต็มจอ ปีกพัดไม่ถูกตัด · เบราว์เซอร์ดึง `boss-tester-v2.webp` + `manifest.json?v=night-v1-p9-ko-c-fb3t2-c9` ได้ 200 (ภาพ: `Output/Review/2026-12-03-dale-merge-n1/c9-kuroha-*.png`) · console error/404 ใหม่: ไม่มี

### Push + Pages
- `git push origin HEAD:main` (ไม่ force) · GitHub Actions "Deploy Pages" run 47132656237 สำเร็จ
- ไซต์จริงชายแดน 1-2 สะพานทางออก ทั้งสองทิศ: เมาส์ ratio 0.99/1.06 คีย์ถึง ติด 0 · errors []
- allowlist ถูกต้อง: `img/…/boss-tester-v2.webp`, manifest, `town-shadow-ground.js`, `item-magic-clock.webp` = 200 · `scripts/n1-walk-check.py`, `art-src/border-walkmask-n1/report.json` = 404 (ไม่ขึ้นเว็บ ตามที่ตั้งใจ)

### ล้างแล้ว
- worktree: `/Users/agapae/agapae-work/.toby-worktrees/n1-border` + `.codex-worktrees/` ของ 20261203T073956Z-3c34afa9, 073959Z-1705e2a5, 074542Z-c5513b21, 085007Z-cf3ec2ab, 090842Z-69135875, 123657Z-021a10b1 (ไม่แตะ `1d89a9c4` ของ C14, ไม่แตะ `toby/n1-harbour-krajok` และ worktree `.toby-worktrees/n1`)
- branch local + origin ลบแล้ว: `toby/n1`, `codex/20261203T073956Z-3c34afa9`, `codex/20261203T073959Z-1705e2a5`, `codex/20261203T074542Z-c5513b21`, `codex/20261203T085007Z-cf3ec2ab`, `codex/20261203T090842Z-69135875`, `codex/20261203T123657Z-021a10b1` (C11/C12 ไม่ได้เป็นบรรพบุรุษของ C15 ในเชิง git จึงลบด้วย `-D` — เทียบเนื้อไฟล์แล้ว C11 ไฟล์ rig เหมือน main ทุกไฟล์ และ C12 ถูก C15 เขียนต่อ (hybrid rig ใหม่กว่า) ตามที่ใบงานบอก)
- origin อย่างเดียว: ลบ `codex/worker-meal-poses` แล้ว · commit เดียวที่ไม่อยู่บน main ตาม `git log origin/main..origin/codex/worker-meal-poses` = `4b842cc8 WIP worker meal poses zones 2-4 ... unfinished` — **patch-id ตรงกับ `6cdad053` บน main ทุกไบต์** (`590c47f1…`) จึงเป็นสำเนา rebase ของงานที่อยู่บน main แล้ว ไม่มีอะไรหาย
- `codex-app/2026-10-04`: **ไม่มีบน origin** (ตรวจ `git ls-remote --heads origin 'codex-app*'` และ `gh api .../branches` ไม่พบ) จึงไม่มีอะไรให้ลบ · local ไม่แตะ

### หมายเหตุให้ Claudy
- ข้อความ merge commit ของ Codex 3 ก้อนเป็น `Codex <run_id>: merge (<run_id>)` ยังไม่ขึ้นต้นรหัสงานตาม protocol (C10/C13/C15) — commit แรกในประวัติของแต่ละ branch ยังบอกรหัสงานอยู่ ไม่กระทบเนื้อหา และ push แล้ว ไม่แก้ย้อนหลัง
- ไฟล์ rig นิรา (`img/nira-rig-v1/th/*`, ~4.5 MB) ขึ้นเว็บแล้วแต่ยังไม่มีโค้ดเรียก (ตามที่ใบงานบอก "ยังไม่เสียบ")
- ช่องว่างสะพานตะวันตก B โซน 3 (x 1028–1086) ยังไม่แก้ตามที่ตัดสิน
- สคริปต์ `n1-walk-check.py` boot ที่ 390 กว้างต้อง "แตะ" จอ title ก่อน START จึงโผล่ (ผมใช้ wrapper ใน scratchpad) — ไม่ได้แก้สคริปต์ใน repo

### Rollback
`git revert -m 1 b7cafd5f 3af6d46f 343ef8b2 ...` หรือง่ายสุด: `git revert` merge ทีละก้อนตามลำดับย้อน (C15 → C13 → C10 → C9+bump → N1) แล้ว push; ฐานก่อนงานนี้ = `3540c5f7` (กลับไปได้ด้วย revert ไม่ต้อง force)
