# ใบงาน Dale: รีวิว + merge E4 (Toby) + งานวาด Codex 3 ชุด → push

**ผู้ทำ:** Dale · **วันที่:** 3 ธ.ค. 2569 · repo: `/Users/agapae/agapae-work/AVEGEE` (clone ของ Claude) main = `4e34b9e3`
ห้ามแตะ `/Users/agapae/Documents/Work PAE/Claude/AVEGEE` (clone ของ Codex app) และโฟลเดอร์ `.codex-worktrees/` (นอกจากอ่าน)

## สิ่งที่ต้อง merge (ตามลำดับ)
1. **E4 เอฟเฟกต์ในอาคาร** — `toby/e4` (worktree `/Users/agapae/agapae-work/.toby-worktrees/e4`) 9 commit เหนือ `4e34b9e3`
   รายงาน `Output/Toby/2026-12-03-avegee-e4.md` · ใบงาน `Output/Claudy/briefs/2026-12-03-avegee-e4-indoor-fx.md` · หลักฐาน `Output/Review/2026-12-03-e4/`
2. **วิญญาณโซน 4 (C1b + C1c)** — `codex/20261202T190811Z-63f5d248` (`5e1429ba`) แล้ว `codex/20261203T020207Z-95018d5a` (`2654264a` แก้โปรไฟล์ aiscam ต่อจาก C1b)
   ทั้งสองแตกจาก main คนละครั้ง → ไฟล์ที่ซ้ำกันต้องได้เวอร์ชัน **C1c** (โดยเฉพาะ `img/z4-events/soul-aiscam-cyber-profile.webp`) · คุณเป้ OK แล้ว
3. **ถ้ำบิดาทัณฑสูรแบบ B (C6b)** — `codex/20261202T190811Z-c516269f` (`f56b3e36`) · คุณเป้ OK แล้ว
4. **เสาระฆังท่าเรือ (C7b)** — `codex/20261203T034642Z-9088754d` (`017c1226` — รวม C7 แล้ว ห้าม merge branch C7 `c77414fb` แยก) · เป็นไฟล์ภาพใหม่ใน `img/boat/bell*` ยังไม่มีโค้ดใช้ (จะเสียบในงาน F1)

**ห้าม merge** C8 `codex/20261203T020210Z-88e7879c` (ต้นไม้ชายแดนแยกชิ้น) — มีพื้นที่ลบต้นไม้ออก ถ้า merge ก่อนเสียบสไปรต์ ต้นไม้จะหายจากแผนที่ · Toby จะเสียบในงานถัดไป

## ขั้นตอน
1. รีวิว E4: แตะเฉพาะโค้ด/ข้อมูลเอฟเฟกต์ห้อง+ศาลาชายแดน+ถ้ำบอส · ไม่แตะ walk mask/สะพาน/ตำแหน่งอาคาร/ภาพศิลป์ · cache id ใน importmap ครบทุกโมดูลที่แก้ (Toby bump ในอีกด้าน importmap เพิ่ม — ตรวจว่าทั้งสองที่ตรงกัน) · ไม่มีโค้ดดีบัก · halo canvas ผูก GPU-loss reset แล้ว (`f3152cf2`) · `scripts/serve-nocache.py` เปลี่ยนเป็น threaded ไม่กระทบ deploy · สคริปต์หลักฐานไม่ถูกเรียกจากเกมและไม่ขึ้นเว็บ (deploy allowlist)
2. รีวิว Codex 3 ชุด: แตะเฉพาะ `img/` + `docs/art-reviews/` (ไม่มี `src/` `tests/`) · ไฟล์ภาพเปิดได้ ขนาดตาม README · ไม่มีไฟล์ใหญ่ผิดปกติ
3. merge `--no-ff` เข้า main ตามลำดับข้างบน
4. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs > "$TMPDIR/t.log" 2>&1` · ฐาน 14 ข้อตกเดิม (รายชื่อ `Output/Review/2026-12-03-e4/full-test-failures-14-after.txt` — รวม `tests/map-z4-terrain.test.mjs:115` ที่แดงอยู่แล้วบน main) · เกณฑ์: **ไม่มีข้อตกใหม่**
5. เปิดเกมใน Chromium headless: เข้าห้องโซน 1 และโซน 4 + ศาลาชายแดน 1 แห่ง โหลดได้ ไม่มี error ใน console · ฉากวิญญาณโซน 4 (aiscam) ถ้าเข้าได้
6. push main ตาม `docs/git-push-protocol.md` (fetch → rebase ถ้าขยับ → push ไม่ force) · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่
7. ล้าง: `git worktree remove` ของ Toby e4 · ลบ branch `toby/e4` local+origin · ลบ branch codex ที่ merge แล้ว (C1b, C1c, C6b, C7b) และ C7 `c77414fb` (ถูกแทนด้วย C7b) local+origin · **ไม่ลบ C8**

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวข้อ 1–2 ผ่าน
2. โปรไฟล์ aiscam บน main เป็นเวอร์ชัน C1c
3. เทสต์เต็มไม่มีข้อตกใหม่ (ระบุ tests/pass/fail จริง)
4. เกมโหลดได้ ไม่มี error ใหม่ใน console
5. push + Pages ตรง SHA · ล้างสาขาแล้ว · C8 ยังอยู่
บันทึกผลที่ `Output/Dale/2026-12-03-avegee-merge-e4-art.md`
