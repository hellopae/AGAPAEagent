# ใบงาน Dale: รีวิว + push ท่าเสิร์ฟ/กินอสูรผู้ช่วยโซน 2–4

**ผู้ทำ:** Dale · **วันที่:** 3 ธ.ค. 2569 · คุณเป้อนุมัติให้ push ("น่าจะโอเคแล้ว push ขึ้นได้เลย")

## บริบท
- Codex app แก้ตามใบงาน `Output/Claudy/briefs/2026-12-03-avegee-worker-meal-z234-fix.md` เสร็จแล้ว (ผลตรวจ `Output/Review/2026-12-03-worker-meal-z234/codex-verification.txt` ข้อ 1–8 PASS)
- งานยัง **ไม่ commit** อยู่ใน worktree ของ Codex: `/Users/agapae/Documents/Work PAE/Claude/AVEGEE/output/coordination/2026-12-02-team-ui` (branch `codex/worker-meal-poses`, ฐาน `3c8a5e6` = origin/main)
- ห้าม commit/แก้ใน worktree ของ Codex — ให้ **ยกงานมาที่ clone ของ Claude** `/Users/agapae/agapae-work/AVEGEE` (main ที่ `3c8a5e65` สะอาดแล้ว, มีแค่ `.codex-worktrees/` untracked)
- ท่ายามา (1df263c9, d2116feb, b5041371) อยู่บน main และขึ้นเว็บแล้ว ไม่ต้องทำอะไร

## ขั้นตอน
1. ยกงานมา clone ของเรา: `git -C <worktree> diff --binary` (ไฟล์ M) + คัดลอกไฟล์ `??` ทั้ง 15 รายการ (ดู `git -C <worktree> status --porcelain`) ไปยัง path เดียวกัน → ตรวจว่า `git status` ใน clone ของเราตรงกับ worktree ครบ 25 รายการ
2. รีวิว diff: ไม่มี `map_coordinates`/`fit_meal_pose`/`keep_standing_parts` ใน `scripts/art/rig-worker-regions.py` · ไม่แตะ asset โซน 1 (`worker-th-meal-rig-v3.webp`) · import map ใน `index.html` bump cache id ของโมดูลที่เปลี่ยน · ไม่มีโค้ดดีบัก
3. รันวัด: `python3 "/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-03-worker-meal-z234/measure-poses.py" /Users/agapae/agapae-work/AVEGEE <scratch>` — ทุกท่า bottom=319, H ต่างกันในโซน ≤2px, legs ต่างกัน ≤6%
4. เทสต์เต็ม: `node --test --test-concurrency=6 tests/*.test.mjs > "$TMPDIR/t.log" 2>&1; grep -E 'ℹ (tests|pass|fail|cancelled)' "$TMPDIR/t.log"` — Codex รายงาน main เดิมตก 36 ข้อ (2665/2701) ทั้งก่อนและหลังงานนี้ · เกณฑ์: **ไม่มีข้อตกใหม่** เทียบกับ main `3c8a5e65` (รันบน main ก่อนวางงานถ้าต้องเทียบชื่อข้อ) — ไม่ต้องแก้ 36 ข้อเดิมในงานนี้ แต่ให้แนบรายชื่อ
5. commit บน main ของ clone เรา ข้อความ: `Register zone 2–4 worker serve and eat poses like zone 1` (ลงท้าย `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`)
6. push ตาม `docs/git-push-protocol.md`: fetch → ถ้า origin/main ขยับให้ rebase → push ไม่ force
7. ยืนยัน Pages: `https://hellopae.github.io/AVEGEE/version.json` build = SHA ใหม่ (deploy ล้ม → `gh run rerun <id> --failed` ครั้งเดียว)

## ข้อห้าม
- ห้ามแตะ/commit/reset ใน `/Users/agapae/Documents/Work PAE/Claude/AVEGEE` และ worktree ของ Codex
- ห้าม force push · ห้ามแก้ไฟล์นอกชุด 25 รายการ

## เกณฑ์รับงาน (ตอบ PASS หรือ FIX LIST)
1. clone เรามีงานครบ 25 รายการตรง worktree
2. รีวิวข้อ 2 ผ่าน
3. วัดข้อ 3 ผ่านทุกโซน
4. เทสต์เต็มไม่มีข้อตกใหม่ (ระบุจำนวน pass/fail จริง)
5. push main สำเร็จ + Pages build ตรง SHA
บันทึกผลที่ `Output/Dale/2026-12-03-avegee-worker-meal-z234-push.md`
