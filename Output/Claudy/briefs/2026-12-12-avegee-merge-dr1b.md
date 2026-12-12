# ใบงาน Dale: รีวิว + merge DR1b-1 + DR1b-2 (ลดขนาดเว็บ AVEGEE) แล้วเฝ้า Pages deploy

คุณเป้อนุมัติ DR1 แบบเต็ม (แผนปลอดภัย + บีบเฉพาะสีของกลุ่มที่ล็อก เป้าราว 780 MB) เมื่อ 12 ธ.ค. 2569
**ไม่มีงานวาดใหม่ในชุดนี้** จึงไม่ต้องรอคุณเป้ดูภาพก่อน merge

## บริบท
- repo ที่ใช้ทำงาน: `/Users/agapae/agapae-work/AVEGEE` (main) **ห้ามใช้หรือ push จาก `Documents/.../AVEGEE`**
- branch ที่จะ merge: `codex/20261212T023117Z-6f6b1133` commit `edb2dd38`
  - worktree อยู่ที่ `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261212T023117Z-6f6b1133`
  - parent ของมันคือ DR1b-1 `a600ef96` (branch `codex/20261212T015613Z-47541174` worktree `/Users/agapae/agapae-work/.codex-worktrees/20261212T015613Z-47541174`)
  - ฐานของ DR1b-1 คือ `cafabe3c` (merge TW3 ที่ Dale เพิ่งทำ) → merge ครั้งเดียวได้ทั้ง 2 ขั้น
- ผลที่ Codex วัดไว้: stage จาก 1,015.8 MB → 941.6 MB (DR1b-1) → **774.88 MB** (DR1b-2) · เพดาน workflow 1,000,000,000 ไบต์
- หลักฐาน Codex (ไม่ commit): `output/coordination/2026-12-12-dr1b1/` และ `2026-12-12-dr1b2/` ใน worktree ทั้งสอง — `sizes.md`, `alpha-check.json`, `comparisons/`, `test-changes.md`
- Codex เปิด browser ใน sandbox ไม่ได้ → **ยังไม่มีใครตรวจในเกมจริง** นี่คือหน้าที่หลักของ Dale

## ขั้นตอน
1. รีวิว diff `cafabe3c..edb2dd38`
   - `.github/workflows/pages.yml` เปลี่ยนเป็น `rsync -a --exclude-from=scripts/deploy-exclude.txt ...` — ตรวจว่า runner ubuntu มี rsync และ path ใน `scripts/deploy-exclude.txt` ไม่ตัดไฟล์ที่โค้ดยังโหลด (ดูเทสต์กันตัดเกินใน `tests/asset-paths-runtime.test.mjs`)
   - ไม่มีไฟล์ใน `img/workers/**`, `img/worker-rig-v1/**` ถูกแก้ · ไม่มีไฟล์ใน repo ถูกลบ (DR1 ตัดออกจาก stage เท่านั้น)
   - เทสต์ที่ถูกแก้: ไม่มีเทสต์ไหนถูกลบ ไม่มี assertion ถูกทำให้หลวมเกินเหตุ (อ่าน `test-changes.md` ของทั้งสองขั้นประกอบ)
   - ไม่มีไฟล์ `output/` หรือภาพหลักฐานติดเข้ามาใน commit
2. merge เข้า main แบบ `--no-ff` ชื่อ commit ขึ้นต้น `DR1:` (ไม่ rewrite history ไม่ force push)
3. รันเทสต์เต็มบน main (`node --test --test-concurrency=4 tests/*.test.mjs`) ต้อง 0 fail
4. สร้าง stage แบบเดียวกับ workflow แล้ววัดขนาด ต้อง < 1,000,000,000 ไบต์ (คาด ~775 MB) บันทึกตัวเลข
5. **ตรวจในเกมบนเครื่อง** ที่ `http://127.0.0.1:8942` (เซิร์ฟเวอร์เสิร์ฟ main จาก agapae-work — **ห้าม kill**) โดยเสิร์ฟ **stage ที่ตัดแล้ว** อีกพอร์ตหนึ่งด้วย (เช่น 8943 ชั่วคราว แล้วปิดเองหลังตรวจ) เพื่อจับไฟล์ที่ถูกตัดแต่ยังถูกเรียก
   - เปิดทั้ง 4 โซน: ตรวจ console/network ว่าไม่มี 404
   - สถานีบนแผนที่ (st-*) ภาพชัด ไม่มีขอบเพี้ยน
   - เข้าการต่อสู้ 1 ครั้ง (ภาพต่อสู้ + บอส/ลูกทีม)
   - เปิดหน้าสอบสวนวิญญาณ + การ์ดตกใจ 1 คดี
   - คัตซีน 1 อัน
   - ยามาฟันดาบ / ถือดาบ / ท่า rig ของยามาและนิรา
   - ไอคอนเมนู/สกิล
   - มินิเกมศาลาเอกสาร (ภาพหนังสือหลังย่อ ตำแหน่งตรงกับ SVG)
   - เก็บภาพหลักฐานไว้ที่ `Output/Dale/evidence-dr1/`
6. ถ้าผ่านทั้งหมด → push main แล้วเฝ้า GitHub Actions Pages workflow จนจบ (`gh run watch`) และเปิด URL Pages ดูว่าโหลดเกมได้
7. ลบ worktree + branch ของ DR1b-1 และ DR1b-2 (local + remote ถ้ามี)
8. เขียน build note `Output/Dale/2026-12-12-avegee-merge-dr1.md`: hash merge, ผลเทสต์, ขนาด stage, ผล deploy, ผลตรวจในเกมแต่ละข้อ

## ข้อห้าม
- ห้ามแตะ worktree/branch ของ TW1c `cae8dafe`, TW1d `9b57339e`, TW1e `6b533401`, `037dee5b`
- ห้ามบีบไฟล์เพิ่มเอง / ห้ามบีบ mp4/mp3
- ถ้าเจอปัญหาในเกม (404, ภาพเพี้ยนชัด) **ห้าม push** → รายงานเป็น FIX LIST เรียงเลขตามขั้นตอนข้างบน

## เกณฑ์รับงาน
1. diff สะอาดตามข้อ 1
2. merge `DR1:` บน main
3. เทสต์ 0 fail
4. stage < 1 GB พร้อมตัวเลข
5. ตรวจในเกมครบทุกรายการ ไม่มี 404 ภาพไม่เพี้ยน
6. Pages deploy ผ่าน (หรือรายงานสาเหตุตามจริงถ้าล้ม)
7. ลบ worktree/branch แล้ว
8. build note ครบ

ตอบคำเดียว: **PASS** หรือ **FIX LIST**
