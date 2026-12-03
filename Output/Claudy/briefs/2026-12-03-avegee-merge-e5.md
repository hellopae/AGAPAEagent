# ใบงาน Dale: รีวิว + merge E5 ต้นไม้ชายแดน 3–4 (Toby) → push

**ผู้ทำ:** Dale · **วันที่:** 3 ธ.ค. 2569 · repo: `/Users/agapae/agapae-work/AVEGEE` main = `2c7aa526`
ห้ามแตะ clone ของ Codex app (`/Users/agapae/Documents/Work PAE/Claude/AVEGEE`) และ `.codex-worktrees/` (อ่านได้)

## สิ่งที่ต้อง merge
`toby/e5` (worktree `/Users/agapae/agapae-work/.toby-worktrees/e5`) 5 commit `2c7aa526..981cf6b2` (รวม merge งานวาด C8 `88e7879c`)
รายงาน `Output/Toby/2026-12-03-avegee-e5.md` · ใบงาน `Output/Claudy/briefs/2026-12-03-avegee-e5-border-trees.md` · หลักฐาน `Output/Review/2026-12-03-e5/`

## Claudy ตัดสินแล้ว (ทำในรอบนี้ commit แยกแต่ละข้อ)
1. **ขนาดไฟล์:** `img/frontier-route/zone3-4-v3/terrain-*-notrees.webp` 6 ช่องเป็น lossless (~11 MB รวม) ทั้งที่ช่องเดิมเป็น lossy → **เข้ารหัสใหม่เป็น WebP lossy** ให้ขนาดใกล้ช่องเดิม (0.44–0.60 MB) — ดูค่า quality ของช่องเดิมก่อน ถ้าไม่รู้ใช้ q90 · ไม่ resize ไม่ปรับสี · ตรวจด้วยตาว่าไม่มีรอยบีบเห็นได้ตรงต้นไม้ที่ลบ (ภาพซูม 2 จุด) · สไปรต์ต้นไม้ `-only` คง lossless (เล็กอยู่แล้ว) · เทสต์ B34 อ่านได้ทั้ง lossy/lossless อยู่แล้ว
2. **ต้นไม้เมืองโซน 1 นิ่ง:** ภาพ `town-tree-th-v1.webp` ถูกวาดใหม่หลัง E3 ข้อมูลก้อนใบไม่ตรง → รัน `scripts/art/split-tree-clumps.py town-tree-th-v1` ใหม่ ตรวจว่า console ไม่เตือนแล้วและต้นไหว
3. **404 `img/intro-zone2.webp` / `img/intro-zone3.webp`:** หาว่าใครเรียก · ถ้าเป็นโค้ดที่ขอไฟล์ที่ไม่เคยมี (มีไฟล์ทดแทนอยู่แล้ว เช่นชื่ออื่น) แก้ให้ชี้ถูกหรือไม่ขอ · ถ้าต้องวาดภาพใหม่ ไม่ต้องทำ แค่รายงาน

## ขั้นตอน
1. รีวิว diff E5: โค้ดเลเยอร์ต้นไม้ชายแดน/ข้อมูลก้อนใบ/เทสต์ · ไม่แตะ walk mask/สะพาน/รั้ว/อาคาร · ชิ้น `-front` สร้างจากชิ้นเดิมด้วย mask ไม่ได้วาดใหม่ · cache id ครบทั้งสองที่ใน importmap · ไม่มีโค้ดดีบัก · สคริปต์หลักฐานไม่ขึ้นเว็บ
2. merge `--no-ff` เข้า main แล้วทำข้อตัดสิน 1–3
3. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs > "$TMPDIR/t.log" 2>&1` · ฐาน 14 ข้อ (`Output/Review/2026-12-03-e4/full-test-failures-14-after.txt`) · เกณฑ์: ไม่มีข้อตกใหม่ (Toby ยังไม่ได้รันเต็มหลังแก้เทสต์ B34)
4. เปิดเกม Chromium headless: ชายแดน 3–4 (ต้นไม้ขยับ ไม่ซ้อน) · เมืองโซน 1 · console ไม่มี error/404 ใหม่
5. push main ตาม `docs/git-push-protocol.md` · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่
6. ล้าง worktree + branch `toby/e5` · ลบ branch codex C8 `codex/20261203T020210Z-88e7879c` local+origin (merge แล้วผ่าน E5)

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวผ่าน
2. terrain notrees 6 ช่องเป็น lossy ขนาดรวมใกล้เดิม (ระบุ MB ก่อน/หลัง) ไม่มีรอยเห็นได้
3. ต้นไม้เมืองโซน 1 ไหว ไม่มีคำเตือน · intro-zone 404 แก้หรือรายงานสาเหตุ
4. เทสต์เต็มไม่มีข้อตกใหม่ (tests/pass/fail จริง) · เกมโหลดได้ ไม่มี error ใหม่
5. push + Pages ตรง SHA · ล้างสาขาแล้ว
บันทึกผล `Output/Dale/2026-12-03-avegee-merge-e5.md`
