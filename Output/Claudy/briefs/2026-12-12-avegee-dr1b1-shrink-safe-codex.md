# ใบงาน Codex DR1b-1: ลดขนาดเว็บ AVEGEE — แผนปลอดภัย (ตัดไฟล์ไม่ใช้ + บีบกลุ่มที่ไม่ล็อก)

**เจ้าของ:** Codex · **ผู้สั่ง:** Claudy · 12 ธ.ค. 2569 · คุณเป้อนุมัติ ("ทำเลยครับ" เป้าราว 780 MB)
**ต่อจากนี้:** DR1b-2 (บีบเฉพาะสีของกลุ่มที่ล็อก) ทำต่อจาก branch นี้ → Dale รีวิว ตรวจในเกม merge และดู deploy

## อ่านก่อน
- แผนของ Astra: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/runs/20261212T010143Z-e3384404/report.md` — ใช้เป็นสเปก (รายการ exclude, ไฟล์คุ้มครอง, ตาราง commit ข้อ 4, แผนย่อ sala-books)
- ฐาน `main` ตอนนั้นคือ `628cdb1b` ตอนนี้ main มี SR2 แล้ว (`45b5b6b7` หรือใหม่กว่า) ให้วัดขนาดใหม่จาก HEAD ของ worktree นี้

## ขอบเขต (commit แยกตามขั้น ให้ revert แยกได้ — ใช้ข้อความ commit ขึ้นต้น "DR1b-1/<n>:" แต่ห้ามรัน git commit เอง ให้เขียนรายการไฟล์ต่อขั้นใน `output/coordination/2026-12-12-dr1b1/steps.md` แทน เพราะ wrapper commit รวมให้ครั้งเดียว)
1. **Exclude:** สร้าง `scripts/deploy-exclude.txt` ตามบล็อกของ Astra (ตรวจซ้ำว่าแต่ละรายการยังไม่มีโค้ดอ้างบน HEAD ปัจจุบัน รวมหลัง SR1b/SR2) แล้วแก้ขั้น Stage ใน `.github/workflows/pages.yml` เป็น `rsync -a --exclude-from=scripts/deploy-exclude.txt index.html .nojekyll src img audio _site/` คง stamp และ guard เดิม
   - เพิ่มเทสต์กันตัดเกินตามข้อเสนอ Astra (ทุก path ที่ resolver/manifest/preload/import map/CSS/atlas อ้าง ต้องไม่ถูก exclude; มีกรณีทดสอบว่า exclude `v8/rest-pavilion.webp` หรือ `nira-th-hybrid.webp` ทำให้เทสต์ล้ม)
2. **บีบ** ตามตาราง Astra ข้อ 4 ขั้น 2–5: ดาบยามา (`img/yama-sword-weapons/*.webp`, `img/yama-sword-v[34]/hero-yama-*-sword.webp`), rig texture ยามา/ดาบ/นิรา hybrid, `img/yama-animation-v1/*/book-walk.webp` และ `*/sword-idle.webp`, ไอคอน UI/สกิลที่ไม่ล็อก
   - `cwebp -q 88 -m 5 -alpha_q 100 -exact` (เทียบ q90 เมื่อเส้นบาง/ขอบโปร่งแสง) คงมิติ และ **alpha ที่ถอดรหัสต้องตรงทุกพิกเซล** เก็บเฉพาะไฟล์ที่เล็กลง
3. **ย่อ** `img/minigames/sala-books-v2.webp` ตามแผน Astra ข้อ 5 พร้อมแก้ `sala.js` (สัดส่วน, `BOOK_X`, crop ใน `bookArt`, ขนาด `<image>`)
4. **cache:** ไฟล์ที่เขียนทับต้องเปลี่ยน cache version/tag ของจุดโหลดใน `index.html` หรือ manifest ใน commit เดียวกัน
5. **ห้ามแตะ:** ทุกไฟล์ในตาราง "ไฟล์คุ้มครอง" ของ Astra และ `img/workers/**` `img/worker-rig-v1/**` (TW1/TW3 ยังรอ merge)

## หลักฐาน
- `output/coordination/2026-12-12-dr1b1/` (เพิ่มใน `.gitignore`, ห้าม commit): `sizes.md` ขนาด Stage ก่อน/หลังแต่ละขั้น (จำลอง rsync ลงโฟลเดอร์ชั่วคราวใน worktree แล้ว `du -sb`), `steps.md`, ภาพเทียบก่อน–หลัง 2–3 ภาพต่อกลุ่ม (ครอปขยายขอบ/เส้นบาง)
- `node --test tests/*.test.mjs` fail 0

## เกณฑ์รับงาน
1. Stage หลังขั้นทั้งหมด ≈ 937 MB หรือต่ำกว่า (รายงานตัวเลขจริง)
2. ไฟล์ที่ exclude ไม่มีโค้ดอ้าง (เทสต์ใหม่ผ่าน)
3. มิติภาพเท่าเดิม alpha ตรงทุกพิกเซล (ยกเว้น sala-books ที่ย่อตามแผน)
4. ภาพเทียบไม่เห็นความต่างที่ขนาดแสดงจริง
5. เทสต์เต็ม fail 0
