# ใบงาน Dale: รีวิว + merge N1 ทางเดินชายแดน/สะพานเมือง (Toby) + งานวาด Codex C9 C10 C13 C15 → push

**ผู้ทำ:** Dale · **วันที่:** 3 ธ.ค. 2569 · repo: `/Users/agapae/agapae-work/AVEGEE` main = `3540c5f7`
ห้ามแตะ clone ของ Codex app (`/Users/agapae/Documents/Work PAE/Claude/AVEGEE`) และ `.codex-worktrees/` (อ่านได้)
**อย่าแตะ** `codex/20261203T123654Z-1d89a9c4` (C14) — Codex กำลังแก้ต่อใน C14b จะ merge รอบหน้า

## สิ่งที่ต้อง merge (ตามลำดับ)
1. `toby/n1` HEAD `97b0a709` (worktree `/Users/agapae/agapae-work/.toby-worktrees/n1-border`) · รายงาน `Output/Toby/2026-12-03-avegee-n1.md` · ใบงาน `Output/Claudy/briefs/2026-12-03-avegee-n1-border-walking.md` · หลักฐาน `Output/Review/2026-12-03-n1/`
2. `codex/20261203T073956Z-3c34afa9` (C9 ชีตบอสเทวดาโซน 2 `boss-tester-v2.webp` + manifest `boss:asia:boss-tester`) → **bump cache id ของ combat-sprites manifest** (และโมดูลที่โหลดมัน ทั้งสองที่ใน importmap) ไม่งั้นเบราว์เซอร์ใช้ manifest เก่า
3. `codex/20261203T073959Z-1705e2a5` (C10 ไอคอนนาฬิกาวิเศษ `img/item-magic-clock.webp` + `-spent.webp` · ภาพอย่างเดียว ยังไม่เสียบ — M1 จะเสียบ)
4. `codex/20261203T090842Z-69135875` (C13 เทสต์จังหวะ `tests/worker-meal-motion.test.mjs` + README)
5. `codex/20261203T123657Z-021a10b1` (C15 = C11+C12+C15 ริกนิราชุดสุวรรณภูมิ + ชีตเดิน 8 เฟรม `img/crew-nira-walk-v3.webp` · ภาพ/สคริปต์/docs อย่างเดียว ไม่แตะ src — ยังไม่เสียบ รอคุณเป้ดู)

## Claudy ตัดสินแล้ว (ข้อที่ Toby ถาม)
1. ทางออก 1–2 ขยับก่อนประตู ~50 หน่วย · ศาลาพัก 2–3/3–4 ขยับ 12–15 หน่วย · จุด 32 ขยับ ~2 หน่วย → **รับ** (ยึดมาสก์ของคุณเป้)
2. เทสต์เก่าที่ปรับตามพื้นใหม่ (`f12-mask` `f12-input` `m2-route-geometry` `b34-border34-owner-mask` `e3-shadow-clip` `z1-v5-fx2`) → รีวิวว่าปรับเท่าที่จำเป็น ไม่ลบ assertion ที่ยังใช้ได้ · `b34` ที่ตัดข้อ "baked trees on floor" รับได้ถ้าเหตุผลคือพิกัดอ้างอิงเก่าจริง
3. ช่องว่างสะพานตะวันตก B โซน 3 (x 1028–1086) → ไม่แก้รอบนี้ (มีมาตั้งแต่ baseline) Claudy จะถามคุณเป้

## ขั้นตอน
1. รีวิว diff N1: `src/walk.js` (footholds เฉพาะรัศมี 180 รอบสะพาน + wall-slide ใน `stepTo`) · `dungeon-navigation.js` · `town-shadow-ground*.js` · `town-shade.js` · `frontier-layout-*` 3 ไฟล์ · มาสก์ RLE ตรงกับ PNG ต้นทาง · `stepTo` ใช้ร่วมกับ NPC/คนงาน — ตรวจว่า NPC ไม่ไถลติดรั้วผิดปกติ (เปิดเมืองโซน 1 ดู NPC เดิน 60 วินาที) · cache id ครบทั้งสองที่ใน importmap · ไม่มีโค้ดดีบัก · `scripts/n1-walk-check.py` และ `art-src/` ไม่ขึ้นเว็บ (deploy allowlist)
2. ภาพ Codex: สไปรต์ lossless ไม่มีไฟล์ใหญ่ผิดปกติ · C15 ไม่แก้ `img/crew-nira-walk-v2.webp`
3. merge `--no-ff` ทีละ branch ตามลำดับ · ขัดกันที่ cache id → ตั้งใหม่ไม่ซ้ำ
4. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs > "$TMPDIR/t.log" 2>&1` · ฐาน 14 ข้อ (`Output/Review/2026-12-03-n1/full-test-failures-14-final.txt`) · เกณฑ์: ไม่มีข้อตกใหม่
5. เปิดเกม Chromium headless: ชายแดน 1–2 / 2–3 / 3–4 เดินผ่านทางแคบด้วยเมาส์อย่างน้อยจุดละ 1 ครั้ง · สะพานเมืองโซน 1 คลิกข้ามสะพาน B · เงาต้นไม้โซน 1 ไม่ตกเลยหน้าผา · ศึกบอสเทวดาโซน 2 (C9) ปีกครบไม่ล้นช่อง · console ไม่มี error/404 ใหม่ · จอคอมและ 390×844
6. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่ แล้วเปิดเว็บจริงชายแดน 1–2 หนึ่งรอบ
7. ล้าง: worktree + `toby/n1` local+origin · branch codex local+origin ที่ merge แล้ว: `codex/20261203T073956Z-3c34afa9`, `codex/20261203T073959Z-1705e2a5`, `codex/20261203T074542Z-c5513b21` (C11 อยู่ใน C15 แล้ว), `codex/20261203T085007Z-cf3ec2ab` (C12 อยู่ใน C15 แล้ว), `codex/20261203T090842Z-69135875`, `codex/20261203T123657Z-021a10b1` — ลบ worktree ของ run เหล่านี้ใน `.codex-worktrees/` ด้วย `git worktree remove` ได้
8. ลบ **เฉพาะบน GitHub (origin)**: `codex-app/2026-10-04` (คุณเป้อนุญาต 3 ธ.ค. · local ห้ามแตะ เพราะ clone ของ Codex app checkout อยู่) และ `codex/worker-meal-poses` (ของเก่าซ้ำกับ main `6cdad053`) · ก่อนลบ `git log origin/main..origin/<branch> --oneline` แล้วบันทึกรายการ commit ที่ไม่อยู่บน main ลงรายงาน

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน (ระบุสิ่งที่ตรวจ)
2. เทสต์เต็มไม่มีข้อตกใหม่ (tests/pass/fail จริง) · เกมโหลดได้ ไม่มี error ใหม่ · ทางแคบ/สะพาน/บอส C9 ตรวจในเกมแล้ว
3. push + Pages ตรง SHA
4. ล้าง branch ครบตามข้อ 7–8 (รายชื่อ)
บันทึกผล `Output/Dale/2026-12-03-avegee-merge-n1.md`
