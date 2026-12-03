# ใบงาน Dale: รีวิว + merge E7 (Toby) + งานวาด Codex C14b C16b → push

**ผู้ทำ:** Dale · **วันที่:** 4 ธ.ค. 2569 · repo: `/Users/agapae/agapae-work/AVEGEE` main = `b7cafd5f`
ห้ามแตะ clone ของ Codex app (`/Users/agapae/Documents/Work PAE/Claude/AVEGEE`) และ `.codex-worktrees/` (อ่านได้)

## สิ่งที่ต้อง merge (ตามลำดับ)
1. `toby/e7` HEAD `c0661b17` (worktree `/Users/agapae/agapae-work/.toby-worktrees/e7`) · รายงาน `Output/Toby/2026-12-03-avegee-e7.md` · ใบงาน `Output/Claudy/briefs/2026-12-03-avegee-e7-owner-followups.md` · หลักฐาน `Output/Review/2026-12-03-e7/`
2. `codex/20261203T140741Z-054b8841` (C14b = C13+C14+C14b อสูรผู้ช่วยกินข้าวปั้นโซน 2–4 · `worker-{asia,cyberhell}-meal-v6.webp` + `worker-west-meal-v7.webp` · แก้ `src/worker-region-rig-assets.js`, `index.html` cache id, `scripts/art/rig-worker-regions.py`, `tests/worker-meal-motion.test.mjs`) — ฐานเก่ากว่า N1 → ขัดที่ cache id ให้ตั้งใหม่ไม่ซ้ำ · ไฟล์ `*-meal-v5.webp` ถูกลบใน C14 ตรวจว่าไม่มีโค้ดอื่นอ้าง
3. `codex/20261203T162935Z-e42ae358` (C16b = C16+C16b ชีตเดินนิรา 8 เฟรม + ริก hybrid asia/west/cyberhell · ภาพ/สคริปต์/docs อย่างเดียว ยังไม่เสียบ)

## Claudy ตัดสินแล้ว
1. เทสต์ `construction-workers` "two simultaneous builds preserve their owners on reload…" ที่ตกที่ HEAD E7 ตอนรันขนาน (Toby: รันเดี่ยวผ่าน 3/3) → Dale รันเต็มหลัง merge ครบ **2 รอบ** + รันเดี่ยว 3 รอบ · ถ้าตกรันเต็มทั้งสองรอบ = ข้อตกใหม่ → FIX LIST (อย่า merge) · ถ้าตกรอบเดียว = ไวต่อจังหวะ บันทึกไว้ ไม่ขวาง
2. ลูแปงที่ Toby สร้างกลไก "ยึดขณะเคส 10 ยัง pending/active คืนเมื่อหุ่นล้ม" → รับ (ตรงคำคุณเป้ "หลังชนะ Boss AI Robot แล้วกลับมาอัญเชิญได้") · Claudy จะแจ้งคุณเป้
3. WATSON-03 สไปรต์ชั่วคราวในห้องสอบสวน → รับไว้ก่อน Claudy ถามคุณเป้เรื่องตำแหน่ง
4. แก้ regex cache id ในเทสต์ e5/e6/scene-fx → ตรวจว่ายังจับรูปแบบ cache id ได้จริง ไม่หลวมจนผ่านทุกค่า

## ขั้นตอน
1. รีวิว diff E7 ทุกข้อ (ไผ่ · หมอกโซน 3 ภาพอบครั้งเดียว ทุก 140 ms · หิมะ/ฝนชั้นบน 4 จุด + canvas ชั้นบนใหม่ในห้อง · WATSON scan DOM · ลูแปง + เทสต์เซฟเก่า · คลื่นเรือภาพอบ 3 ใบ · นิรา hybrid th + `nira-rig-walk.js`/`nira-rig-assets.js` · walk mask สะพาน B โซน 3 เซลล์ `(128,80)`) · cache id ครบทั้งสองที่ใน importmap + `<script src>` · ไม่มีโค้ดดีบัก
2. merge `--no-ff` ทีละ branch ตามลำดับ
3. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` ตามข้อตัดสิน 1 · ฐาน 14 ข้อ `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt`
4. เปิดเกม Chromium headless: ชายแดน 1–2 ไผ่นิ่งไม่มีรู · ห้องโซน 3 หมอก + หิมะเหนือตัวละคร · เรือลุงในเมืองโซน 1 คลื่นนุ่ม · นิราเดินโซน 1 (ชุดสุวรรณภูมิ 8 เฟรม) · คนงานโซน 2–4 กินข้าวปั้น (โหลดภาพ v6/v7 ได้ 200) · สะพาน B โซน 3 คลิกข้าม · console ไม่มี error/404 ใหม่ · จอคอม + 390×844
5. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่
6. ล้าง: worktree + `toby/e7` local+origin · `codex/20261203T123654Z-1d89a9c4` (C14), `codex/20261203T140741Z-054b8841`, `codex/20261203T141947Z-dfce8149` (C16), `codex/20261203T162935Z-e42ae358` local+origin + worktree ใน `.codex-worktrees/` ด้วย `git worktree remove`

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน · 2. เทสต์ไม่มีข้อตกใหม่ (tests/pass/fail จริงทั้งสองรอบ) · ตรวจในเกมครบข้อ 4 · 3. push + Pages ตรง SHA · 4. ล้าง branch ครบ
บันทึกผล `Output/Dale/2026-12-04-avegee-merge-e7.md`
