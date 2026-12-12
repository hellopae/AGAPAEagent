# ใบงาน Dale: รีวิวและ merge SR1b (วิญญาณหน้าซ้ำ 15 ตัว + คัตซีนปัจฉิม 2 ฉาก)

**เจ้าของ:** Dale · **ผู้สั่ง:** Claudy · 12 ธ.ค. 2569

## งานที่ส่งมา
- Codex run `20261211T195536Z-2dfe9213`
- branch `codex/20261211T195536Z-2dfe9213` (commit `eb29b7f9`, base `1e5c7a68`)
- worktree: `/Users/agapae/agapae-work/.codex-worktrees/20261211T195536Z-2dfe9213`
- อ่านประกอบ: `Output/Codex/runs/20261211T195536Z-2dfe9213/report.md` และ `docs/art-reviews/2026-12-12-sr1b.md` ใน branch

**คุณเป้ผ่านภาพแล้ว (12 ธ.ค. "SR1b: ดูโอเคแล้ว")**

## สิ่งที่ต้องตรวจ
1. รีวิวโค้ด: alias ใน `regional-spirits.js` ชี้ `-v3` ถูกตัว, manifest/preload/import map ครบ, ทิศหันสไปรต์, การอ้างภาพคัตซีนเข้าเมืองปัจฉิมและฉากลานน้ำแข็ง, เซฟเก่าโหลดได้
2. ไฟล์ภาพ v2 เดิมยังอยู่ครบ ไม่ถูกลบ
3. merge `--no-ff` ชื่อ "SR1b:" เข้า main ล่าสุด แก้ไฟล์ที่ชนเอง
4. เทสต์ชุดเต็ม fail 0 (ถ้าหมดเวลา ให้รันซ้ำตอนเครื่องว่างก่อนสรุป)
5. ตรวจในเกมที่ localhost:8942 (ห้ามปิดเซิร์ฟเวอร์เดิม) ด้วยเบราว์เซอร์ headless
   - คัตซีนเข้าเมืองปัจฉิม: วิญญาณ 3 ตัวหน้าไม่ซ้ำกัน และตรงกับตัวบนแผนที่ (`rescue:spirit:1–3`)
   - หน้าสอบสวนโซน West อย่างน้อย 1 คดีที่ใช้ worker/officer/cleric/clerk ขึ้นภาพ `-v3`
6. push main ตาม `docs/git-push-protocol.md` ไม่ต้องรอ Pages
7. ลบ worktree และ branch ของ run นี้ทั้ง local และ remote
8. เขียน build note `Output/Dale/2026-12-12-avegee-merge-sr1b.md` แล้ว commit+push ให้ git สะอาด

## ข้อห้าม
- ห้ามแตะ worktree/branch ของ run อื่น (TW1c `cae8dafe`, TW3 `a8d1b3c0`, SR2 `46f1cbe9` ยังรอแก้ และอาจมี Codex กำลังรันต่อจากพวกนี้)
- SR2 แก้ไฟล์ชุดเดียวกัน (regional-spirits.js, manifest, preload, index.html) — งานนี้ merge เฉพาะ SR1b
- ถ้าระบบสิทธิ์ปฏิเสธคำสั่งใด ห้ามหาทางอ้อม ให้รายงานตามจริง

ตอบ PASS หรือ FIX LIST ตามข้อ 1–8 พร้อม merge hash
