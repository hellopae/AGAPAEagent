# Dale — merge E4 + Codex C1b/C1c/C6b/C7b → main (3 ธ.ค. 2569)

**ผล: PASS** (เกณฑ์ 1–5 ครบ) · main ใหม่ = `2c7aa526` (เดิม `4e34b9e3`) · repo `/Users/agapae/agapae-work/AVEGEE`

## สิ่งที่ merge (`--no-ff` ตามลำดับ)
| ลำดับ | commit | งาน |
|---|---|---|
| 1 | `8844bdfb` | E4 เอฟเฟกต์ในอาคาร (toby/e4, 9 commit) |
| 2 | `7a97fa55` | C1b วิญญาณโซน 4 วาดเป็นตัวละคร |
| 3 | `7a207f26` | C1c แก้โปรไฟล์ aiscam — ชน 3 ไฟล์ (README, compare.jpg, soul-aiscam-cyber-profile.webp) เลือกฝั่ง C1c ทั้งหมด |
| 4 | `1a12939e` | C6b ถ้ำบิดาทัณฑสูร แบบ B |
| 5 | `2c7aa526` | C7b เสาระฆังท่าเรือ (img/boat/bell*, ยังไม่มีโค้ดใช้) |

## รีวิว
- **E4:** แตะเฉพาะ `index.html` (importmap), `src/{border-interior-fx,room-fx,room-lights,room-open-areas,ui}.js`, tests 2 ไฟล์, scripts หลักฐาน 3 ไฟล์ + `serve-nocache.py` · ไม่แตะ walk mask/สะพาน/ตำแหน่งอาคาร/ภาพศิลป์ · ไม่มี console.*/debugger ใหม่
  - cache id: ui.js ทั้ง importmap และ `<script src>` ลงท้าย `-e4` ตรงกัน · room-fx `…-e4-e4b` · room-open-areas `…-e4` · room-lights/border-interior-fx เป็นโมดูลใหม่มี importmap entry ครบ (test "hand-over 7" ตัวที่ไม่ตกใหม่ ผ่านเท่าฐาน)
  - `room-lights.js` ใช้ `LossMap`, `border-interior-fx.js` ใช้ `gpuLossEpoch` จาก gpu-budget (ผูก GPU-loss reset แล้ว)
  - `serve-nocache.py` เปลี่ยนเป็น ThreadingTCPServer ไม่กระทบ deploy · scripts/ ไม่อยู่ใน allowlist ขึ้นเว็บ
- **Codex 3 ชุด:** diff เทียบ merge-base (`6cdad053`) แตะเฉพาะ `img/` + `docs/art-reviews/` ไม่มี `src/` `tests/` · ภาพทุกไฟล์โหลดได้ในเบราว์เซอร์ (aiscam-profile 1254², father-return-th-v2 1672×941, bell-post-cyberhell 512×768) · ไม่มีไฟล์ใหญ่ผิดปกติ (ใหญ่สุด compare.jpg ~1.2 MB อยู่ใน docs ไม่ขึ้นเว็บ)
- C7 (`93b5a585`) ถูกแทนด้วย C7b: ไฟล์ bell-* ต่างกันเฉพาะ cyberhell (ไฟล์ม่วงใหม่) ที่เหลือ byte-เหมือนกัน

## เกณฑ์รับงาน
1. รีวิวข้อ 1–2 — ผ่าน
2. aiscam บน main = C1c — `git diff 2654264a HEAD -- img/z4-events/soul-aiscam-cyber-profile.webp` ว่าง · ไฟล์ขึ้น Pages ขนาด 138,636 B ตรงกับ C1c
3. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs`: **tests 2736 / pass 2722 / fail 14 / cancelled 0** · รายชื่อ 14 ข้อตรงกับ `Output/Review/2026-12-03-e4/full-test-failures-14-after.txt` ทุกบรรทัด (ไม่มีข้อตกใหม่)
4. เปิดเกมใน Chromium headless (localhost:8794 ด้วย serve-nocache): ห้องโซน 1 (krata, tea) + โซน 4 (krata, canteen) โหลดได้ · ศาลาชายแดน 1-2 และ 3-4 + ถ้ำ 3 (th, west) มี canvas เอฟเฟกต์ 2 ชั้นทุกที่ · `pageerror` = 0, console error = 0 ในฉากเหล่านี้
   - ข้อสังเกต (ไม่ใช่ของงานนี้): ระหว่างเดินแผนที่มี 404 `img/tree-clumps/town-landmark-west-v1.json` — มาจาก `src/tree-sway.js` ของ E3 ที่อยู่บน main อยู่แล้ว ไม่ได้ถูก merge นี้แตะ (โค้ด fallback ทำงานต่อได้) · แนะนำให้ Toby เช็คในงานถัดไป
   - ฉาก aiscam ในเกมจริงเข้าไม่ได้ในเทสต์ (ต้องเล่นถึงเคสที่ 4 โซน 4) — ตรวจแค่ภาพโหลดได้ + ขึ้นถูกไฟล์
5. push `main` ไม่ force (fetch แล้ว origin ยังเป็น `4e34b9e3`) · `https://hellopae.github.io/AVEGEE/version.json` = `{"build":"2c7aa526"}` · workflow Deploy Pages success · `src/room-lights.js`, `img/boat/bell-post-cyberhell.webp` ตอบ 200 บน Pages

## ล้าง
- ลบ worktree `.toby-worktrees/e4` + branch `toby/e4` (local+origin)
- ลบ codex local+origin พร้อม worktree: `63f5d248` (C1b), `95018d5a` (C1c), `c516269f` (C6b), `9088754d` (C7b), `33…c77414fb` (C7)
- **C8 `codex/20261203T020210Z-88e7879c` ยังอยู่** (local+origin, tip `93137cec`) ไม่ได้ merge

## ย้อนกลับ
`git revert -m 1 <merge commit>` ตามลำดับย้อน (2c7aa526 → 1a12939e → 7a207f26 → 7a97fa55 → 8844bdfb) แล้ว push · หรือแยกเฉพาะ E4: revert `8844bdfb`
