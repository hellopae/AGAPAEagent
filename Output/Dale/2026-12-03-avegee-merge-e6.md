# Dale build note — merge E6 (ต้นไม้ชายแดน 1–2 / 2–3) — 3 ธ.ค. 2569

**ผล: PASS ทุกข้อเกณฑ์รับงาน** · repo `/Users/agapae/agapae-work/AVEGEE` · main `46e68561` → `3540c5f7`

## SHA
- merge `--no-ff` toby/e6: `18411048`
- ลบไฟล์ไม่ใช้: `3540c5f7` (ที่ push + live)
- Live: https://hellopae.github.io/AVEGEE/version.json = `{"build":"3540c5f7"}` · workflow Deploy Pages success

## 1 รีวิว (ผ่าน)
เลเยอร์ต้นไม้ชายแดน 1–2 (หน่วยโลก + `treeUnit:3`) และ 2–3 (หน่วยภาพ) · ข้อมูลก้อนใบ 29 ต้น + stems · ลมแบบไผ่ (`bamboo` kind, slow/jitter/res ใน poseOf/clumpOffset) · สวิตช์ `BORDER12_BAMBOO_SWAYS = true` ไม่แตะ · แก้เทสต์ e3/e5/c1 เป็นการ **ขยาย regex** ให้รับ suffix e6 / ชื่อ `-front` ไม่ลด assertion · ไม่แตะ walk mask/สะพาน/รั้ว/อาคาร · `-front` สร้างจากพิกเซลเดิม (terrain ใหม่ + alpha เดิมลบ silhouette ต้นไม้) ไม่วาดใหม่ · cache id e6 ครบทั้งสองที่ใน importmap (dungeon-view ทั้ง 2 entry + route-scenery, tree-sway, tree-wind, tree-clump-stems, 2 layout) · ไม่มี console.log/debugger ใน src · สคริปต์หลักฐานอยู่ `scripts/` `docs/` ไม่ขึ้นเว็บ (allowlist `index.html src img audio`)

## 2 ภาพจาก Codex
terrain `-notrees` 18 ไฟล์ = VP8 lossy ทั้งหมด สูงสุด 617 KB (≤ 700 KB) · สไปรต์ lossless · ใหญ่สุด tree-13 (bamboo) 1.04 MB — ไม่ผิดปกติ ไม่ต้องบีบเพิ่ม

## 3 ไฟล์ที่ลบ (44 ไฟล์ · 14.77 MB) — เกณฑ์: `git grep` ไม่พบพาธใน src/ tests/ scripts/ index.html
- img/frontier-route/zone1-2-v9/terrain-0-0.webp
- img/frontier-route/zone1-2-v9/terrain-0-1.webp
- img/frontier-route/zone1-2-v9/terrain-0-2.webp
- img/frontier-route/zone1-2-v9/terrain-1-0.webp
- img/frontier-route/zone1-2-v9/terrain-1-1.webp
- img/frontier-route/zone1-2-v9/terrain-1-2.webp
- img/frontier-route/zone1-2-v9/terrain-1-3.webp
- img/frontier-route/zone1-2-v9/terrain-2-0.webp
- img/frontier-route/zone1-2-v9/terrain-2-2.webp
- img/frontier-route/zone1-2-v9/terrain-2-3.webp
- img/frontier-route/zone2-3-v5/terrain-0-0.webp
- img/frontier-route/zone2-3-v5/terrain-0-1.webp
- img/frontier-route/zone2-3-v5/terrain-0-2.webp
- img/frontier-route/zone2-3-v5/terrain-1-1.webp
- img/frontier-route/zone2-3-v5/terrain-1-2.webp
- img/frontier-route/zone2-3-v5/terrain-2-1.webp
- img/frontier-route/zone2-3-v5/terrain-2-2.webp
- img/frontier-route/zone2-3-v5/terrain-2-3.webp
- img/frontier-route/zone3-4-v3/terrain-0-0.webp
- img/frontier-route/zone3-4-v3/terrain-0-1.webp
- img/frontier-route/zone3-4-v3/terrain-0-2.webp
- img/frontier-route/zone3-4-v3/terrain-1-0.webp
- img/frontier-route/zone3-4-v3/terrain-1-1.webp
- img/frontier-route/zone3-4-v3/terrain-1-2.webp
- img/frontier-route/zone1-2-v9/cave-lintel.webp
- img/frontier-route/zone1-2-v9/east-bridge-pier.webp
- img/frontier-route/zone1-2-v9/pool-pavilion.webp
- img/frontier-route/zone1-2-v9/pool-rail-west-span.webp
- img/frontier-route/zone1-2-v9/pool-road-rail.webp
- img/frontier-route/zone1-2-v9/th-road-near-rail.webp
- img/frontier-route/zone1-2-v9/west-stairs-newel.webp
- img/frontier-route/zone3-4-v3/tree-11.webp
- img/frontier-route/zone3-4-v3/tree-12.webp
- img/frontier-route/zone3-4-v3/tree-13.webp
- img/frontier-route/zone3-4-v3/tree-14.webp
- img/frontier-route/zone3-4-v3/tree-15.webp
- img/frontier-route/zone3-4-v3/tree-19.webp
- img/frontier-route/zone3-4-v3/tree-24.webp
- img/frontier-route/zone3-4-v3/tree-25.webp
- img/frontier-route/zone3-4-v3/tree-27.webp
- img/frontier-route/zone3-4-v3/tree-28.webp
- img/frontier-route/zone3-4-v3/tree-3.webp
- img/frontier-route/zone3-4-v3/tree-6.webp
- img/frontier-route/zone3-4-v3/tree-8.webp

(รวมของ E5 ชายแดน 3–4 ที่ค้าง: terrain 6 ชิ้น + tree-NN.webp 13 ชิ้นที่ถูกแทนด้วย `-front`)
เก็บไว้ (ยังถูกอ้าง): `zone1-2-v8/rest-pavilion.webp` (ใช้ใน layout คู่กับ `-front`)
ข้อควรรู้: `scripts/art/e5-border34-trees.py` / `e6-border-trees.py` อ่านไฟล์เก่าเหล่านี้ (ผ่านชื่อแบบ template) ถ้ารันซ้ำต้อง `git checkout 3540c5f7~1 -- <ไฟล์>` ดึงกลับจาก history ก่อน

## 4 เทสต์เต็ม (`node --test --test-concurrency=6 tests/*.test.mjs`)
tests 2750 · pass 2736 · **fail 14** · cancelled 0 · skipped 0 — ชื่อ 14 ข้อ **ตรงกับฐาน** `Output/Review/2026-12-03-e4/full-test-failures-14-after.txt` ทุกข้อ ไม่มีข้อตกใหม่

## 5 Headless Chromium (BASE ท้องถิ่น `serve-nocache.py` + เว็บจริง)
- `e6-evidence.py net` ชายแดน 1–2 และ 2–3 หลายจุด: err [] / bad(404+) []; `e5-evidence.py net` ชายแดน 3–4: err [] / bad []
- ภาพนิ่ง 1280×800 และ 390×844: 1–2 (บันได, ไผ่+ประตู, เมเปิล/มวลเมเปิล), 2–3 (สะพาน/ศาลา), 3–4 — ต้นไม้ครบ ไม่ซ้อน ไม่มีรูโหว่ ไม่มี error
- ขยับจริง (FORCE=1.2): ไผ่ต้น 13 เปลี่ยน 88,104 px / 2.5 วิ, มวลเมเปิล mass-02 84,626 px · reduced motion: mass-02 = 0 px, ไผ่ 2,851 px (น้ำ/ไฟในเฟรม ตรงกับรายงาน Toby)
- เว็บจริง `3540c5f7`: ชายแดน 1–2 จอคอม 1280×800 + 390×844 โหลดได้ err [] bad [] (โหลดครั้งแรกบนเน็ตจริงช้า — preloader ~1+ นาทีใน headless)

## 6–7 Push + ล้าง
push `46e68561..3540c5f7` ไม่ force · ลบ worktree + branch local+origin: `toby/e6`, `codex/20261203T054830Z-21d26b81`, `codex/20261203T052640Z-4abb74b6`, `codex/20261203T052637Z-73a406e5` (ครบ 4) · `git status` สะอาด (เหลือแค่ `?? .codex-worktrees/` เดิม)

## Rollback
`git revert -m 1 18411048` + revert `3540c5f7` แล้ว push (หรือ `git revert 3540c5f7 18411048`) · ไผ่หยุดไหวโดยไม่ revert: ตั้ง `BORDER12_BAMBOO_SWAYS=false` ใน `src/frontier-layout-th-asia.js` (+ bump cache id)
## QA/ดูด้วยตา
เปิดเกม → เดินชายแดน 1–2 (ไผ่ที่ x≈.78 y≈.8, มวลเมเปิลซ้ายบน/ซ้ายล่าง) และ 2–3 — ไผ่ยังเปิดไหวรอคุณเป้ดูคลิป
