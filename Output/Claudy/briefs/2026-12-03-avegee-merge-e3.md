# ใบงาน Dale: รีวิว + merge E3/E1b (Toby) → push

**ผู้ทำ:** Dale · **วันที่:** 3 ธ.ค. 2569 · repo: `/Users/agapae/agapae-work/AVEGEE` (clone ของ Claude) main = `64640868`
ห้ามแตะ `/Users/agapae/Documents/Work PAE/Claude/AVEGEE` (clone ของ Codex app)

## สิ่งที่ต้อง merge
สาขา `toby/e3` (worktree `/Users/agapae/agapae-work/.toby-worktrees/e3`) 5 commit: `8e54a1f5` E3a ต้นไม้ไหว · `b376a9b9` + `d632e24d` E3b เงาตัดขอบพื้น · `50cf8670` E1b คบเพลิง/หน้าต่างชายแดน 3–4 · `04cddca7` สคริปต์หลักฐาน
รายงาน: `Output/Toby/2026-12-03-avegee-e3.md` · ใบงาน: `Output/Claudy/briefs/2026-12-03-avegee-e3-trees-e1b.md` · หลักฐาน: `Output/Review/2026-12-03-e3/`

## Claudy ตัดสินแล้ว (ทำในรอบ merge นี้)
1. **เงาต้นไม้โซน 1 (ผลข้างเคียง E3b):** walk mask โซน 1 เป็นแค่เส้นทาง ไม่ใช่พื้นทั้งหมด → เงาบนลานหินที่เดินไม่ได้หายไปด้วย (`e3b-zone-th-removed-shadow-magenta.png` แถบม่วงล่างขวา) → **ปิดการตัดเงาเฉพาะเมืองโซน 1** ให้เหมือนเดิมก่อน E3b (เงื่อนไข `c.floorClip` ใน `src/town-shade.js` ต้องไม่ตั้งเมื่อเมืองที่ใช้งานคือโซน 1 — หา id ของโซนจาก `activeTownZone()` / `zone-skin.js`) · ตรวจว่าตอนสลับโซนแล้ว caster ถูกสร้างใหม่ (ไม่ค้างค่าโซนก่อน) · โซน 2 และ 3 คงการตัดไว้ · เพิ่มเทสต์สั้น ๆ · bump cache id · commit แยก
2. **ต้นไม้ชายแดนยังไม่ไหว:** รับตามรายงาน (ต้องรออาร์ตแยกชิ้น) ไม่ต้องทำอะไรในรอบนี้

## ขั้นตอน
1. รีวิว diff: แตะเฉพาะโค้ด/ข้อมูล (label map webp ของต้นไม้เป็นข้อมูลที่สคริปต์สร้าง ไม่ใช่ภาพศิลป์ — ตรวจว่าไม่ได้เขียนทับภาพต้นไม้เดิม) · ไม่แตะ walk mask/สะพาน/รั้ว/ตำแหน่งอาคาร · cache id ใน importmap ครบทุกโมดูลที่แก้ · ไม่มีโค้ดดีบัก · เทสต์ `fb3-t9-trees` ที่ Toby ลบ 2 ข้อ ลบเพราะระบบเฉือนแถบเก่าถูกแทนจริง ไม่ได้ลดการตรวจอื่น · สคริปต์หลักฐาน (`04cddca7`) ไม่ถูกเรียกจากเกมและไม่ขึ้นเว็บ (ตาม deploy allowlist)
2. merge `--no-ff` เข้า main แล้วทำข้อตัดสิน 1
3. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs > "$TMPDIR/t.log" 2>&1` · ฐาน 14 ข้อตกเดิม (รายชื่อ `Output/Review/2026-12-03-e3/full-test-failures-14.txt`) · เกณฑ์: **ไม่มีข้อตกใหม่**
4. เปิดเกมใน Chromium headless ดูเมืองโซน 1 และโซน 2 ว่าโหลดได้ ไม่มี error ใน console · ต้นไม้ขยับ
5. push main ตาม `docs/git-push-protocol.md` (fetch → rebase ถ้าขยับ → push ไม่ force) · ยืนยัน `https://hellopae.github.io/AVEGEE/version.json` = SHA ใหม่
6. ล้าง: `git worktree remove` ของ Toby e3 · ลบ branch `toby/e3` local + origin

## เกณฑ์รับงาน (PASS หรือ FIX LIST)
1. รีวิวข้อ 1 ผ่าน
2. เมืองโซน 1 เงาต้นไม้เหมือนก่อน E3b · โซน 2/3 ยังตัดเงาที่ขอบ
3. เทสต์เต็มไม่มีข้อตกใหม่ (ระบุ tests/pass/fail จริง)
4. เกมโหลดได้ ไม่มี error ใหม่ใน console
5. push + Pages ตรง SHA · ล้างสาขาแล้ว
บันทึกผลที่ `Output/Dale/2026-12-03-avegee-merge-e3.md`
