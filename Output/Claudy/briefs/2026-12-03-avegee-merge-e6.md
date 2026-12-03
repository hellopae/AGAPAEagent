# ใบงาน Dale: รีวิว + merge E6 ต้นไม้ชายแดน 1–2 และ 2–3 (Toby) → push

**ผู้ทำ:** Dale · **วันที่:** 3 ธ.ค. 2569 · repo: `/Users/agapae/agapae-work/AVEGEE` main = `46e68561`
ห้ามแตะ clone ของ Codex app (`/Users/agapae/Documents/Work PAE/Claude/AVEGEE`) และ `.codex-worktrees/` (อ่านได้)

## สิ่งที่ต้อง merge
`toby/e6` (worktree `/Users/agapae/agapae-work/.toby-worktrees/e6`) HEAD `59a03fd9` — 7 commit เหนือ `46e68561` (รวม merge งานวาด Codex `21d26b81` = C8b-12+C8c และ `4abb74b6` = C8b-23)
รายงาน `Output/Toby/2026-12-03-avegee-e6.md` · ใบงาน `Output/Claudy/briefs/2026-12-03-avegee-e6-border-trees-12-23.md` · หลักฐาน `Output/Review/2026-12-03-e6/`

## Claudy ตัดสินแล้ว
1. **ไฟล์ที่ไม่ถูกเรียกแล้ว** (terrain เดิมของช่องที่มี `-notrees` แทน + 7 ชิ้น occluder ชายแดน 1–2 ที่ถูกแทนด้วย `-front`): ลบออกจาก repo ใน commit แยก **เฉพาะไฟล์ที่ `git grep` ไม่เจอชื่อใน `src/` `tests/` `scripts/` `index.html` เลย** · ตรวจก่อนว่ามีของ E5 (ชายแดน 3–4) แบบเดียวกันค้างไหม ถ้ามี ลบด้วยเกณฑ์เดียวกัน · ไฟล์ที่ยังถูกอ้าง เก็บไว้แล้วรายงาน
2. ไผ่ยังเปิดไหว (`BORDER12_BAMBOO_SWAYS = true`) — รอคุณเป้ดูคลิปก่อน อย่าแก้

## ขั้นตอน
1. รีวิว diff E6: เลเยอร์ต้นไม้ชายแดน 1–2/2–3 · ข้อมูลก้อนใบ · ลมแบบไผ่ · สวิตช์ไผ่ · เทสต์ (การแก้ pin cache id ใน e3/e5 และตัวค้นหาใน c1 ต้องไม่ลด assertion) · ไม่แตะ walk mask/สะพาน/รั้ว/อาคาร · ชิ้น `-front` สร้างจากพิกเซลเดิมด้วย mask ไม่วาดใหม่ · cache id ครบทั้งสองที่ใน importmap · ไม่มีโค้ดดีบัก · สคริปต์หลักฐานไม่ขึ้นเว็บ (deploy allowlist)
2. ภาพจาก Codex: terrain `-notrees` เป็น lossy (≤ ~700 KB/ช่อง) · สไปรต์ lossless · ไม่มีไฟล์ใหญ่ผิดปกติ (ถ้า terrain ช่องไหนเป็น lossless ให้บีบ `cwebp -q 90 -m 6` แบบ E5)
3. merge `--no-ff` เข้า main แล้วทำข้อตัดสิน 1
4. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs > "$TMPDIR/t.log" 2>&1` · ฐาน 14 ข้อ (`Output/Review/2026-12-03-e4/full-test-failures-14-after.txt`) · เกณฑ์: ไม่มีข้อตกใหม่
5. เปิดเกม Chromium headless: ชายแดน 1–2 (ต้นไม้+ไผ่+มวลเมเปิลขยับ ไม่ซ้อน ไม่มีรูโหว่ตรงที่ลบไฟล์) · ชายแดน 2–3 · ชายแดน 3–4 (ไม่พังจากการลบไฟล์) · console ไม่มี error/404 ใหม่ · ทั้งจอคอมและ 390×844
6. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่ แล้วเปิดเว็บจริงชายแดน 1–2 หนึ่งรอบ
7. ล้าง worktree + branch `toby/e6` local+origin · ลบ branch codex local+origin: `codex/20261203T054830Z-21d26b81`, `codex/20261203T052640Z-4abb74b6`, `codex/20261203T052637Z-73a406e5` (ถูกแทนด้วย 21d26b81 ไม่ merge)

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน
2. ไฟล์ไม่ใช้แล้วลบตามเกณฑ์ (ระบุรายชื่อ + MB ที่ลดได้) · ไม่มีภาพหายในเกม
3. เทสต์เต็มไม่มีข้อตกใหม่ (tests/pass/fail จริง) · เกมโหลดได้ ไม่มี error ใหม่
4. push + Pages ตรง SHA · ล้างสาขาครบ 4 branch
บันทึกผล `Output/Dale/2026-12-03-avegee-merge-e6.md`
