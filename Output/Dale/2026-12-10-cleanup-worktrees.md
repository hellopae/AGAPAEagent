# Dale · ตรวจ worktree AVEGEE ที่ยังไม่ merge · 10 ธ.ค. 2569

ใบงาน: `Output/Claudy/briefs/2026-12-10-cleanup-unmerged-worktrees.md`

## สถานะ: ตรวจเสร็จ · ลบ **ยังไม่ได้ทำ** (ระบบ auto-mode ปฏิเสธคำสั่ง `git worktree remove --force` + `git branch -D` แบบ loop 88 อัน)

- `df` ก่อน = หลัง (`/System/Volumes/Data` ว่าง 452 GiB) · worktree ยังครบ 111 (ไม่มีอะไรถูกลบ ไม่มีอะไรเสียหาย)
- ลบได้ 88 อัน · ขนาดปรากฏ **~94 GiB** (คืนจริงน้อยกว่า เพราะ APFS แชร์บล็อก — รอบก่อน 50.7 GB ปรากฏ ได้คืน 55 GiB จริงรวมทุกหมวด)
- ถามคุณเป้ 22 อัน ~21.7 GiB · PF2 `20261209T224551Z-dcdc585a` ไม่แตะ
- พร้อมรัน: `bash Output/Dale/2026-12-10-cleanup-worktrees-exec.sh` (อ่านรายชื่อจาก `2026-12-10-cleanup-worktrees-delete-list.tsv` ซึ่งมี tip commit ของทุก branch ไว้กู้: `git branch <ชื่อ> <tip>` ภายในช่วง reflog/gc)
  - ต้องมีคนยืนยันให้รันสคริปต์นี้ (คุณเป้อนุมัติในใบงานแล้ว แต่ตัว classifier ต้องการสิทธิ์ Bash ที่ระบุชัด)

## วิธีตัดสิน (ตามใบงาน)
1. `git status --porcelain -uall` + `merge-base --is-ancestor HEAD main` + `git cherry main HEAD`
2. commit ที่ไม่อยู่ใน main: ทุกไฟล์ที่ commit แปลงเป็น blob → เทียบกับ object ทั้งหมดใน history ของ main · ไม่ตรงแล้วดูว่า path ยังอยู่ใน main (ถูกแทนที่ภายหลัง) · ที่เหลือแยก "ไฟล์ใช้งาน" (`img/ src/ tests/ scripts/`) กับ "หลักฐาน" (`docs/ output/ art-src/ *.log`)
3. ไฟล์ข้อความ (`src tests scripts`) ใช้ `chk` ของ skill `codex-handoff-intake` ข้อ 3: บรรทัดที่เพิ่มต้องอยู่ในเวอร์ชันของ main (ตัด `?v=` TMPDEBUG `__`)
4. **ลบ** = ไม่มีไฟล์ใช้งานตกหล่น + ไม่มีไฟล์ค้างมีค่า · รันคู่ที่ run Codex มี `Output/Codex/runs/<id>/diff.patch` (มี GIT binary patch) สำรองครบ (ยกเว้น `2a1c6e60` E4b ที่ไฟล์ทั้ง 4 อยู่ใน main แล้ว)
5. **ถาม** = มีไฟล์ `??`/staged/แก้ค้างที่ไม่อยู่ใน main หรือมีงานไม่อยู่ใน main และไม่มีใครรับช่วง
6. ตัด PF2 ออก (pid 66012 · `status.json` = running)

## กลุ่ม "ถาม" (22 อัน ~21.7 GiB) — สรุปทีละอัน
- `20261111T172113Z-e8474841` (1.1 GiB) — ไฟล์ค้าง ?? 350 ไฟล์ docs/art-reviews/2026-11-10-worker-cook (หลักฐานวาดแม่ครัว ไม่อยู่ใน main · main มี 2026-11-12-cook-anim แล้ว)
- `20261005T002509Z-e0a65816` (0.34 GiB) — แก้ค้าง src/final-event.js · i18n.js · ui.js (5 ต.ค.) ~31 บรรทัดไม่อยู่ใน main
- `20261015T032124Z-3602578e` (0.59 GiB) — staged ภาพร่างแผนที่โซน 1 v2-draft (K1) 8 ไฟล์ ไม่อยู่ใน main
- `20261015T034633Z-8b1094e2` (0.57 GiB) — ?? img/map-zone1/v2/ (19 ไฟล์ crop แผนที่ v2) ไม่อยู่ใน main
- `20261015T035059Z-c07f7ea5` (0.57 GiB) — staged ภาพร่างแผนที่โซน 1 B2 (5 ไฟล์) ไม่อยู่ใน main
- `20261015T042108Z-75fde770` (0.56 GiB) — staged ภาพร่างแผนที่โซน 1 B3 (4 ไฟล์) ไม่อยู่ใน main
- `20261015T042538Z-ace5045d` (0.72 GiB) — staged 113 ไฟล์ แผนที่โซน 1 v2 (K1b) · 92 ไฟล์ไม่อยู่ใน main
- `20261016T070325Z-154c9763` (0.66 GiB) — staged fx-hypno-circle.webp + output/m3 (7 ไฟล์ไม่อยู่ใน main)
- `20261113T091934Z-4a3ceadc` (1.01 GiB) — staged 68 ไฟล์ docs/art-reviews/2026-11-10-z3-hd-full (หลักฐาน HD โซน 3 ไม่อยู่ใน main)
- `20261113T091954Z-91dcaf8c` (1.02 GiB) — staged 64 ไฟล์ z3-hd-full
- `20261113T114100Z-5e1986e5` (0.97 GiB) — staged 44 ไฟล์ z3-hd-full
- `20261113T114100Z-d66f7bbb` (0.97 GiB) — staged 37 ไฟล์ z3-hd-full
- `20261113T133901Z-11096281` (1.01 GiB) — staged 82 ไฟล์ z3-hd-full
- `20261113T133901Z-c3076e02` (1.02 GiB) — staged 79 ไฟล์ z3-hd-full
- `20261113T134934Z-e24ada5f` (1.01 GiB) — staged 83 ไฟล์ z3-hd-full
- `20261114T134250Z-cf57ad18` (0.99 GiB) — แก้ค้างภาพ img/z1-events/cut-sita-phantom-ledger-th.webp (main มีเวอร์ชัน 20 พ.ย. ต่างกัน)
- `20261114T151922Z-675203be` (1.12 GiB) — staged 98 ไฟล์ docs/art-reviews/2026-11-14-z23-ground-touchup ไม่อยู่ใน main
- `20261114T194019Z-c61833a9` (1.23 GiB) — แก้ค้าง 3 ไฟล์ z2-ground-sharpen v8 (+ commit 148 ไฟล์ docs/evidence)
- `20261209T173324Z-d2c6d254` (1.29 GiB) — FN1 รอบแรก (failed) ถูกแทนด้วย run 55ad6632 ที่ merge แล้ว แต่ 11 ไฟล์ (frontier-courtyards/route, fn1-browser-evidence.py) ไม่อยู่ใน main · เป็นของ 9-10 ธ.ค. จึงไม่เสี่ยงลบ
- `20261209T224551Z-dcdc585a` (1.3 GiB) — run PF2 กำลังรัน (pid 66012)
- `fb3` (1.05 GiB) — FB3-T10 โซน 3 WIP ของ Toby (หิมะในห้องโซน 3 tea-west) ไม่อยู่ใน main · 3 ไฟล์ ~22 บรรทัด
- `z1-fx` (1.32 GiB) — 14 commit โซน 1 v5/v6 FX + layout · ภาพ img/map-zone1 135 ไฟล์ + สคริปต์ไม่อยู่ใน main (ผังใหม่ v6 พักไว้ ตามคุณเป้ 5 พ.ย.)
- `z1-layout` (1.3 GiB) — 10 commit ผังโซน 1 v6 · ภาพ 115 ไฟล์ไม่อยู่ใน main (พักไว้)

## ตารางทุก worktree (111) — path · branch · ขนาด (GiB ปรากฏ) · ตัดสิน · เหตุผล

| path | branch | GiB | ตัดสิน | เหตุผล |
|---|---|---|---|---|
| `~aw/.codex-worktrees/.codex-worktrees/20261111T172113Z-e8474841` | `codex/20261111T172113Z-e8474841` | 1.1 | ถาม | ไฟล์ค้าง ?? 350 ไฟล์ docs/art-reviews/2026-11-10-worker-cook (หลักฐานวาดแม่ครัว ไม่อยู่ใน main · main มี 2026-11-12-cook-anim แล้ว) |
| `~aw/.codex-worktrees/20261005T002509Z-e0a65816` | `codex/20261005T002509Z-e0a65816` | 0.34 | ถาม | แก้ค้าง src/final-event.js · i18n.js · ui.js (5 ต.ค.) ~31 บรรทัดไม่อยู่ใน main |
| `~aw/.codex-worktrees/20261015T032124Z-3602578e` | `codex/20261015T032124Z-3602578e` | 0.59 | ถาม | staged ภาพร่างแผนที่โซน 1 v2-draft (K1) 8 ไฟล์ ไม่อยู่ใน main |
| `~aw/.codex-worktrees/20261015T034633Z-8b1094e2` | `codex/20261015T034633Z-8b1094e2` | 0.57 | ถาม | ?? img/map-zone1/v2/ (19 ไฟล์ crop แผนที่ v2) ไม่อยู่ใน main |
| `~aw/.codex-worktrees/20261015T035059Z-c07f7ea5` | `codex/20261015T035059Z-c07f7ea5` | 0.57 | ถาม | staged ภาพร่างแผนที่โซน 1 B2 (5 ไฟล์) ไม่อยู่ใน main |
| `~aw/.codex-worktrees/20261015T042108Z-75fde770` | `codex/20261015T042108Z-75fde770` | 0.56 | ถาม | staged ภาพร่างแผนที่โซน 1 B3 (4 ไฟล์) ไม่อยู่ใน main |
| `~aw/.codex-worktrees/20261015T042538Z-ace5045d` | `codex/20261015T042538Z-ace5045d` | 0.72 | ถาม | staged 113 ไฟล์ แผนที่โซน 1 v2 (K1b) · 92 ไฟล์ไม่อยู่ใน main |
| `~aw/.codex-worktrees/20261016T070325Z-154c9763` | `codex/20261016T070325Z-154c9763` | 0.66 | ถาม | staged fx-hypno-circle.webp + output/m3 (7 ไฟล์ไม่อยู่ใน main) |
| `~aw/.codex-worktrees/20261113T033543Z-0933a118` | `codex/20261113T033543Z-0933a118` | 0.91 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 26 · path เดิมถูกแทนที่ 0) ที่เหลือ 7 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T033603Z-c4feccdf` | `codex/20261113T033603Z-c4feccdf` | 0.9 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 12 · path เดิมถูกแทนที่ 0) ที่เหลือ 17 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T040600Z-4e901b34` | `codex/20261113T040600Z-4e901b34` | 0.94 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 34 · path เดิมถูกแทนที่ 0) ที่เหลือ 5 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T042257Z-ccec6e91` | `codex/20261113T042257Z-ccec6e91` | 0.92 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 1 · path เดิมถูกแทนที่ 0) ที่เหลือ 2 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T042711Z-bcb88ec6` | `codex/20261113T042711Z-bcb88ec6` | 0.92 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 17 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T042731Z-852dd473` | `codex/20261113T042731Z-852dd473` | 0.99 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 85 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T044051Z-18492653` | `codex/20261113T044051Z-18492653` | 0.99 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 91 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T044110Z-6767827c` | `codex/20261113T044110Z-6767827c` | 0.99 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 70 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T050903Z-19483646` | `codex/20261113T050903Z-19483646` | 0.93 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 27 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T050923Z-2099857a` | `codex/20261113T050923Z-2099857a` | 0.92 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 16 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T083606Z-6d680311` | `codex/20261113T083606Z-6d680311` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 89 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T083614Z-edf7e01a` | `codex/20261113T083614Z-edf7e01a` | 0.97 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 67 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T085021Z-39f7fa12` | `codex/20261113T085021Z-39f7fa12` | 1.19 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 2 · path เดิมถูกแทนที่ 0) ที่เหลือ 227 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T090258Z-860966a4` | `codex/20261113T090258Z-860966a4` | 0.94 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 7 · path เดิมถูกแทนที่ 0) ที่เหลือ 6 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T090318Z-28458981` | `codex/20261113T090318Z-28458981` | 0.94 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 8 · path เดิมถูกแทนที่ 0) ที่เหลือ 5 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T091934Z-4a3ceadc` | `codex/20261113T091934Z-4a3ceadc` | 1.01 | ถาม | staged 68 ไฟล์ docs/art-reviews/2026-11-10-z3-hd-full (หลักฐาน HD โซน 3 ไม่อยู่ใน main) |
| `~aw/.codex-worktrees/20261113T091954Z-91dcaf8c` | `codex/20261113T091954Z-91dcaf8c` | 1.02 | ถาม | staged 64 ไฟล์ z3-hd-full |
| `~aw/.codex-worktrees/20261113T114100Z-5e1986e5` | `codex/20261113T114100Z-5e1986e5` | 0.97 | ถาม | staged 44 ไฟล์ z3-hd-full |
| `~aw/.codex-worktrees/20261113T114100Z-d66f7bbb` | `codex/20261113T114100Z-d66f7bbb` | 0.97 | ถาม | staged 37 ไฟล์ z3-hd-full |
| `~aw/.codex-worktrees/20261113T133901Z-11096281` | `codex/20261113T133901Z-11096281` | 1.01 | ถาม | staged 82 ไฟล์ z3-hd-full |
| `~aw/.codex-worktrees/20261113T133901Z-c3076e02` | `codex/20261113T133901Z-c3076e02` | 1.02 | ถาม | staged 79 ไฟล์ z3-hd-full |
| `~aw/.codex-worktrees/20261113T133949Z-277abfe7` | `codex/20261113T133949Z-277abfe7` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 84 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T134009Z-6bb73ea0` | `codex/20261113T134009Z-6bb73ea0` | 1.02 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 80 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T134934Z-e24ada5f` | `codex/20261113T134934Z-e24ada5f` | 1.01 | ถาม | staged 83 ไฟล์ z3-hd-full |
| `~aw/.codex-worktrees/20261113T141012Z-41d14972` | `codex/20261113T141012Z-41d14972` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 87 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T141038Z-9feab6b8` | `codex/20261113T141038Z-9feab6b8` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 74 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T141746Z-b2dc2ebd` | `codex/20261113T141746Z-b2dc2ebd` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 80 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261113T141806Z-4c0979f5` | `codex/20261113T141806Z-4c0979f5` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 83 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T014100Z-71f476be` | `codex/20261114T014100Z-71f476be` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 82 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T034436Z-e914d4a6` | `codex/20261114T034436Z-e914d4a6` | 0.97 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 65 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T040600Z-9e8be8df` | `codex/20261114T040600Z-9e8be8df` | 1.2 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 2 · path เดิมถูกแทนที่ 0) ที่เหลือ 225 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T042638Z-7b9ca353` | `codex/20261114T042638Z-7b9ca353` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 66 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T042658Z-8bb1f62d` | `codex/20261114T042658Z-8bb1f62d` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 56 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T045654Z-4c7792e0` | `codex/20261114T045654Z-4c7792e0` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 67 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T045714Z-d333090d` | `codex/20261114T045714Z-d333090d` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 88 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T065936Z-8b73ee34` | `codex/20261114T065936Z-8b73ee34` | 1.01 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 67 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T070300Z-30291ec5` | `codex/20261114T070300Z-30291ec5` | 0.97 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 73 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T071713Z-9434a667` | `codex/20261114T071713Z-9434a667` | 1.2 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 2 · path เดิมถูกแทนที่ 0) ที่เหลือ 255 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T073543Z-73ddc388` | `codex/20261114T073543Z-73ddc388` | 0.94 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 8 · path เดิมถูกแทนที่ 0) ที่เหลือ 9 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T073603Z-6d13dc70` | `codex/20261114T073603Z-6d13dc70` | 0.94 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 2 · path เดิมถูกแทนที่ 0) ที่เหลือ 4 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T074445Z-333d3984` | `codex/20261114T074445Z-333d3984` | 0.96 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 24 · path เดิมถูกแทนที่ 0) ที่เหลือ 2 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T080932Z-99f18dda` | `codex/20261114T080932Z-99f18dda` | 0.95 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 5 · path เดิมถูกแทนที่ 0) ที่เหลือ 2 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T134250Z-cf57ad18` | `codex/20261114T134250Z-cf57ad18` | 0.99 | ถาม | แก้ค้างภาพ img/z1-events/cut-sita-phantom-ledger-th.webp (main มีเวอร์ชัน 20 พ.ย. ต่างกัน) |
| `~aw/.codex-worktrees/20261114T134310Z-754057e0` | `codex/20261114T134310Z-754057e0` | 1.0 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 8 · path เดิมถูกแทนที่ 0) ที่เหลือ 5 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T134635Z-65952d02` | `codex/20261114T134635Z-65952d02` | 1.0 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 11 · path เดิมถูกแทนที่ 0) ที่เหลือ 8 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T141327Z-cfbbde64` | `codex/20261114T141327Z-cfbbde64` | 1.0 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 13 · path เดิมถูกแทนที่ 0) ที่เหลือ 6 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T141951Z-375892e7` | `codex/20261114T141951Z-375892e7` | 1.0 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 3 · path เดิมถูกแทนที่ 0) ที่เหลือ 5 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T151922Z-675203be` | `codex/20261114T151922Z-675203be` | 1.12 | ถาม | staged 98 ไฟล์ docs/art-reviews/2026-11-14-z23-ground-touchup ไม่อยู่ใน main |
| `~aw/.codex-worktrees/20261114T174152Z-4dfd205d` | `codex/20261114T174152Z-4dfd205d` | 1.03 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 4 · path เดิมถูกแทนที่ 0) ที่เหลือ 3 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T185128Z-8309380d` | `codex/20261114T185128Z-8309380d` | 1.03 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 5 · path เดิมถูกแทนที่ 0) ที่เหลือ 18 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T190917Z-b4f2f6e6` | `codex/20261114T190917Z-b4f2f6e6` | 1.24 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 174 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T191206Z-d0bcc9fc` | `codex/20261114T191206Z-d0bcc9fc` | 1.03 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 8 · path เดิมถูกแทนที่ 0) ที่เหลือ 9 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T192743Z-876fcb8f` | `codex/20261114T192743Z-876fcb8f` | 1.04 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 12 · path เดิมถูกแทนที่ 0) ที่เหลือ 8 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T194019Z-c61833a9` | `codex/20261114T194019Z-c61833a9` | 1.23 | ถาม | แก้ค้าง 3 ไฟล์ z2-ground-sharpen v8 (+ commit 148 ไฟล์ docs/evidence) |
| `~aw/.codex-worktrees/20261114T194144Z-646f933b` | `codex/20261114T194144Z-646f933b` | 1.04 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 8 · path เดิมถูกแทนที่ 0) ที่เหลือ 16 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main · ไฟล์ที่ไม่มีใน main เป็นของชั่วคราว (tmp/imagegen · .fb3-C5b-work · cutscene 682B) |
| `~aw/.codex-worktrees/20261114T201100Z-05b583ad` | `codex/20261114T201100Z-05b583ad` | 1.39 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 2 · path เดิมถูกแทนที่ 0) ที่เหลือ 368 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261114T204214Z-1a2f60ed` | `codex/20261114T204214Z-1a2f60ed` | 1.48 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 76 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T035418Z-2bc4ca95` | `codex/20261120T035418Z-2bc4ca95` | 1.13 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 8 · path เดิมถูกแทนที่ 0) ที่เหลือ 2 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T035436Z-4edf606b` | `codex/20261120T035436Z-4edf606b` | 1.13 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 7 · path เดิมถูกแทนที่ 0) ที่เหลือ 4 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T040646Z-5c2f8dcd` | `codex/20261120T040646Z-5c2f8dcd` | 1.13 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 7 · path เดิมถูกแทนที่ 0) ที่เหลือ 3 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T040706Z-269f002c` | `codex/20261120T040706Z-269f002c` | 1.13 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 7 · path เดิมถูกแทนที่ 0) ที่เหลือ 4 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T041808Z-20aea07c` | `codex/20261120T041808Z-20aea07c` | 1.14 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 4 · path เดิมถูกแทนที่ 1) ที่เหลือ 0 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T041828Z-6e184911` | `codex/20261120T041828Z-6e184911` | 1.14 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 18 · path เดิมถูกแทนที่ 0) ที่เหลือ 4 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T043556Z-33d9342a` | `codex/20261120T043556Z-33d9342a` | 1.13 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 2 · path เดิมถูกแทนที่ 0) ที่เหลือ 4 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T053549Z-15ff6052` | `codex/20261120T053549Z-15ff6052` | 1.14 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 5 · path เดิมถูกแทนที่ 0) ที่เหลือ 2 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T054846Z-06d72bf1` | `codex/20261120T054846Z-06d72bf1` | 1.14 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 6 · path เดิมถูกแทนที่ 0) ที่เหลือ 4 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T054906Z-d1d494bf` | `codex/20261120T054906Z-d1d494bf` | 1.15 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 14 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T060218Z-518dcc05` | `codex/20261120T060218Z-518dcc05` | 1.15 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 7 · path เดิมถูกแทนที่ 7) ที่เหลือ 0 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main · ไฟล์ที่ไม่มีใน main เป็นของชั่วคราว (tmp/imagegen · .fb3-C5b-work · cutscene 682B) |
| `~aw/.codex-worktrees/20261120T060238Z-9b69f9ea` | `codex/20261120T060238Z-9b69f9ea` | 1.16 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 11 · path เดิมถูกแทนที่ 0) ที่เหลือ 3 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T085548Z-a3567db7` | `codex/20261120T085548Z-a3567db7` | 1.16 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 7 · path เดิมถูกแทนที่ 0) ที่เหลือ 3 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T085608Z-2a1c6e60` | `codex/20261120T085608Z-2a1c6e60` | 1.17 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 4 · path เดิมถูกแทนที่ 0) ที่เหลือ 0 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T091308Z-c9f1d20a` | `codex/20261120T091308Z-c9f1d20a` | 1.17 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 5 · path เดิมถูกแทนที่ 0) ที่เหลือ 10 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T091328Z-07e824b7` | `codex/20261120T091328Z-07e824b7` | 1.17 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 1 · path เดิมถูกแทนที่ 0) ที่เหลือ 46 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T093149Z-eb5487fd` | `codex/20261120T093149Z-eb5487fd` | 1.17 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 1 · path เดิมถูกแทนที่ 0) ที่เหลือ 48 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T093209Z-3529d2ea` | `codex/20261120T093209Z-3529d2ea` | 1.18 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 2 · path เดิมถูกแทนที่ 0) ที่เหลือ 58 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T094704Z-82f0d50c` | `codex/20261120T094704Z-82f0d50c` | 1.17 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 1 · path เดิมถูกแทนที่ 0) ที่เหลือ 8 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T100700Z-28577128` | `codex/20261120T100700Z-28577128` | 1.17 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 8 · path เดิมถูกแทนที่ 0) ที่เหลือ 7 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T100720Z-e4310a60` | `codex/20261120T100720Z-e4310a60` | 1.17 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 6 · path เดิมถูกแทนที่ 0) ที่เหลือ 9 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T102121Z-caf6c9b5` | `codex/20261120T102121Z-caf6c9b5` | 1.17 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 6 · path เดิมถูกแทนที่ 0) ที่เหลือ 5 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T102141Z-9b20d91b` | `codex/20261120T102141Z-9b20d91b` | 1.18 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 6 · path เดิมถูกแทนที่ 0) ที่เหลือ 26 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T104403Z-2a87f34d` | `codex/20261120T104403Z-2a87f34d` | 1.18 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 1 · path เดิมถูกแทนที่ 0) ที่เหลือ 28 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T104423Z-0963aeca` | `codex/20261120T104423Z-0963aeca` | 1.21 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 50 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T140955Z-05c6cb68` | `codex/20261120T140955Z-05c6cb68` | 1.17 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 3 · path เดิมถูกแทนที่ 0) ที่เหลือ 11 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T141431Z-b7605e05` | `codex/20261120T141431Z-b7605e05` | 1.2 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 3 · path เดิมถูกแทนที่ 0) ที่เหลือ 58 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261120T150348Z-a26aa035` | `codex/20261120T150348Z-a26aa035` | 1.18 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 10 · path เดิมถูกแทนที่ 0) ที่เหลือ 5 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261127T045223Z-f93a8f8a` | `codex/20261127T045223Z-f93a8f8a` | 1.06 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 4 · path เดิมถูกแทนที่ 1) ที่เหลือ 37 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.codex-worktrees/20261127T045243Z-ddd28550` | `codex/20261127T045243Z-ddd28550` | 1.06 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 16 · path เดิมถูกแทนที่ 0) ที่เหลือ 0 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main · ไฟล์ที่ไม่มีใน main เป็นของชั่วคราว (tmp/imagegen · .fb3-C5b-work · cutscene 682B) |
| `~aw/.codex-worktrees/20261209T170216Z-21c7aa01` | `codex/20261209T170216Z-21c7aa01` | 1.31 | ลบ | commit ทั้งหมดอยู่ใน main · สะอาด |
| `~aw/.codex-worktrees/20261209T170216Z-325df854` | `codex/20261209T170216Z-325df854` | 1.3 | ลบ | commit อยู่ใน main · แก้ค้างแค่ log เทสต์ output/review |
| `~aw/.codex-worktrees/20261209T173324Z-d2c6d254` | `codex/20261209T173324Z-d2c6d254` | 1.29 | ถาม | FN1 รอบแรก (failed) ถูกแทนด้วย run 55ad6632 ที่ merge แล้ว แต่ 11 ไฟล์ (frontier-courtyards/route, fn1-browser-evidence.py) ไม่อยู่ใน main · เป็นของ 9-10 ธ.ค. จึงไม่เสี่ยงลบ |
| `~aw/.codex-worktrees/20261209T224551Z-dcdc585a` | `codex/20261209T224551Z-dcdc585a` | 1.3 | ห้ามแตะ | run PF2 กำลังรัน (pid 66012) |
| `~aw/.toby-worktrees/.codex-worktrees/20261111T024557Z-ac27b779` | `codex/20261111T024557Z-ac27b779` | 1.13 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 50 · path เดิมถูกแทนที่ 0) ที่เหลือ 125 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.toby-worktrees/.codex-worktrees/20261111T074021Z-ce096628` | `codex/20261111T074021Z-ce096628` | 1.09 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 12 · path เดิมถูกแทนที่ 0) ที่เหลือ 18 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.toby-worktrees/.codex-worktrees/20261111T112241Z-92b49ab0` | `codex/20261111T112241Z-92b49ab0` | 1.1 | ลบ | commit เดียวไม่อยู่ใน main แต่ไฟล์ใช้งาน (img/src/tests/scripts) อยู่ใน main ครบ (blob ตรง 0 · path เดิมถูกแทนที่ 0) ที่เหลือ 179 ไฟล์เป็นหลักฐาน docs/output · โค้ดสำคัญอยู่ใน main |
| `~aw/.toby-worktrees/fb3` | `toby/fb3` | 1.05 | ถาม | FB3-T10 โซน 3 WIP ของ Toby (หิมะในห้องโซน 3 tea-west) ไม่อยู่ใน main · 3 ไฟล์ ~22 บรรทัด |
| `~aw/.toby-worktrees/n1` | `toby/n1-harbour-krajok` | 0.65 | ลบ | Toby WIP ถูก Claude takeover รวมเข้า main แล้ว (4a5fe7d1 / 2ffcbd1f) |
| `~aw/.toby-worktrees/n4` | `toby/n4-flow` | 0.65 | ลบ | Toby WIP ถูก Claude takeover รวมเข้า main แล้ว (4a5fe7d1 / 2ffcbd1f) |
| `~aw/.toby-worktrees/z1-fx` | `claude/2026-11-05-zone1-fx` | 1.32 | ถาม | 14 commit โซน 1 v5/v6 FX + layout · ภาพ img/map-zone1 135 ไฟล์ + สคริปต์ไม่อยู่ใน main (ผังใหม่ v6 พักไว้ ตามคุณเป้ 5 พ.ย.) |
| `~aw/.toby-worktrees/z1-layout` | `claude/2026-11-05-zone1-layout` | 1.3 | ถาม | 10 commit ผังโซน 1 v6 · ภาพ 115 ไฟล์ไม่อยู่ใน main (พักไว้) |
| `~aw/.toby-worktrees/z1-v5` | `claude/2026-11-05-zone1-v5-fx` | 1.16 | ลบ | commit อยู่ใน main · เหลือแค่ staged ลบ mp4 2 ไฟล์ (ไม่มีงาน) |
| `~aw/AVEGEE/.codex-worktrees/2026-11-01-art-w4` | `codex/2026-11-01-art-w4` | 1.02 | ลบ | commit อยู่ใน main · แก้ค้าง md handoff ทุกบรรทัดมีใน main แล้ว |
| `~aw/AVEGEE/.codex-worktrees/2026-11-01-cave12-audit` | `codex/2026-11-01-cave12-audit` | 1.02 | ลบ | commit อยู่ใน main · แก้ค้าง md handoff ทุกบรรทัดมีใน main แล้ว |
| `~aw/AVEGEE/.codex-worktrees/2026-11-02-onboard-preview` | `(detached)` | 1.04 | ลบ | detached ที่ ancestor ของ main · ONBOARD-FOOD ถูกเขียนใหม่รวมเข้า main (33d025e5 9373ac6c) · staged/conflict ที่เหลือเป็นร่างเก่า |

## ข้อสังเกต
- `AVEGEE/.codex-worktrees/*` (3 อัน) ทำให้ clone ของเรา `git status` ขึ้น `?? .codex-worktrees/` — หายเองหลังลบ 3 อันนี้
- `.toby-worktrees/.codex-worktrees/*` และ `.codex-worktrees/.codex-worktrees/*` เป็นซ้อนกัน (ชื่อ run ปนบนเส้นทาง) ลบด้วย `git worktree remove` ตาม path เต็มได้
- ไม่แตะ `/Users/agapae/Documents/Work PAE/Claude/AVEGEE` และ `~/.codex/worktrees/*` · `.dale-worktrees` `.dale-wt` `.preview` ไม่มี worktree
- ความเสี่ยงที่ยอมรับ: worktree `onboard-preview` (staged conflict ร่างเก่า 2 พ.ย.) และ `n1` `n4` (WIP ตอนชนลิมิต 17 ต.ค.) ตัดสินว่า "ถูกรับช่วงแบบเขียนใหม่" จากชื่อ merge ใน main — ถ้าคุณเป้อยากเก็บ ให้ถอดออกจากรายการ

## ผลลบจริง (Claudy รัน 10 ธ.ค. หลังคุณเป้ยืนยัน "ที่เหลือลบได้เลย")
- ลบ 88 อันตาม delete-list + 16 อันเพิ่ม (`2026-12-10-cleanup-worktrees-extra16.tsv`: ผังโซน 1 v6 z1-fx/z1-layout, ร่างโซน 1 v2 ×5, z3-hd-full ×7, worker-cook evidence, toby/fb3) = **104 อัน** ไม่มี FAIL
- เหลือ 6 อันรอคุณเป้: e0a65816 · 154c9763 · cf57ad18 · 675203be · c61833a9 · d2c6d254 (+ PF2 dcdc585a ที่ยังรอ merge)
- พื้นที่ว่าง /System/Volumes/Data: 452 → 561 GiB (คืน ~109 GiB) · กู้ branch ได้จาก tip ในไฟล์ tsv (`git branch <ชื่อ> <tip>`) จนกว่าจะ gc
