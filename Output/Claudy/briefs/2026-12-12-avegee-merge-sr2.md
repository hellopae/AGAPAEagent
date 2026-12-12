# ใบงาน Dale: รีวิวและ merge SR2 + SR2b (วิญญาณมีชื่อ 7 คดี ภาพเฉพาะตัว)

**เจ้าของ:** Dale · **ผู้สั่ง:** Claudy · 12 ธ.ค. 2569

## งานที่ส่งมา (2 run ต่อกัน — merge branch SR2b ซึ่งรวม SR2 แล้ว)
- SR2: run `20261211T201829Z-46f1cbe9`, branch `codex/20261211T201829Z-46f1cbe9` (commit `db103a3f`, base `1e5c7a68`), worktree `/Users/agapae/agapae-work/.codex-worktrees/20261211T201829Z-46f1cbe9`
- SR2b (แก้มือหลวงพ่อท่าตกใจ ต่อจาก SR2): run `20261212T003801Z-34ba5ac0`, branch `codex/20261212T003801Z-34ba5ac0` (commit `feea3f20`, base `db103a3f`), worktree `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261212T003801Z-34ba5ac0` (ซ้อนในโฟลเดอร์ `.codex-worktrees/.codex-worktrees/`)
- รายงาน: `Output/Codex/runs/<run>/report.md` ทั้งสอง run และ `docs/art-reviews/2026-12-12-sr2.md` ใน branch

**คุณเป้ผ่านภาพแล้ว (12 ธ.ค.)** รวมภาพมือหลวงพ่อที่แก้ใน SR2b และสั่ง "Dale merge SR2 ได้เลยครับ"

## สิ่งที่ต้องตรวจ
1. รีวิวโค้ด: `art.js`, `regional-spirits.js`, `soul-portraits.js`, `soul-poses.js`, `soul-pose-manifest.js`, manifest/preload/index.html — คีย์ pol, gen, star, lord, monk, nun ใช้ `img/souls-named/` และท่าตกใจเฉพาะตัว, recruit ใช้ v3 เดิม, ทำงานทั้งก่อนและหลัง manifest โหลด, เซฟเก่าโหลดได้
2. **SR2b commit ไฟล์หลักฐาน `output/coordination/2026-12-12-sr2b/monk-before-after.png` เข้า branch มาด้วย** — ห้ามให้ไฟล์นี้เข้า main (ลบใน merge commit หรือ commit แยกก่อน merge และเพิ่ม path ใน `.gitignore` ถ้ายังไม่มี)
3. merge `--no-ff` ชื่อ "SR2:" เข้า main ล่าสุด (มี SR1b `628cdb1b` แล้ว) — **คาดว่าชนกับ SR1b** ที่ `regional-spirits.js`, manifest, preload, `index.html` และเทสต์ ให้แก้โดยเก็บของทั้งสองงาน (alias `-v3` ของ SR1b + ภาพเฉพาะตัวของ SR2)
4. ไฟล์ภาพเดิมไม่ถูกลบ
5. เทสต์ชุดเต็ม fail 0 และ `node scripts/soul-pose-manifest.mjs --check` ผ่าน (ถ้าหมดเวลา ให้รันซ้ำตอนเครื่องว่าง)
6. ตรวจในเกมที่ localhost:8942 (ห้ามปิดเซิร์ฟเวอร์เดิม) ด้วยเบราว์เซอร์ headless — Codex เปิดเบราว์เซอร์ไม่ได้ จึงยังไม่มีใครเห็นหน้าจริง:
   - หน้าสอบสวนคดีที่ใช้ pol, gen, lord, star, monk, nun, recruit อย่างน้อยคดีละ 1 โซน ขึ้นภาพเฉพาะตัว และตอนกดซัก/จับโกหกขึ้นท่าตกใจเฉพาะตัว (monk ต้องเป็นภาพมือแก้แล้ว)
   - ภาพวิญญาณ West ของ SR1b ยังขึ้น `-v3` ถูกตัวหลังแก้ไฟล์ชน
7. push main ตาม `docs/git-push-protocol.md` ไม่ต้องรอ Pages
8. ลบ worktree และ branch ของทั้ง 2 run ทั้ง local และ remote (`git worktree prune` ถ้าจำเป็น)
9. build note `Output/Dale/2026-12-12-avegee-merge-sr2.md` แล้ว commit+push ให้ git สะอาด

## ข้อห้าม
- ห้ามแตะ worktree/branch ของ TW1c `cae8dafe`, TW3 `a8d1b3c0` และ run ที่ Codex กำลังทำต่อจากสองอันนี้ (TW1d/TW3b อยู่ใน `.codex-worktrees/.codex-worktrees/`)
- ถ้าระบบสิทธิ์ปฏิเสธคำสั่งใด ห้ามหาทางอ้อม ให้รายงานตามจริง

ตอบ PASS หรือ FIX LIST ตามข้อ 1–9 พร้อม merge hash
