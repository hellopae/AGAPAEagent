# ใบงาน Dale: รีวิว + merge SL4 ตะรางรอวาระโซน 1 (พื้นที่เดิน + ชั้นหน้า + เสาโคม y-sort)

## บริบท
- repo ที่ใช้: `/Users/agapae/agapae-work/AVEGEE` (main `bec84ef1`) **ห้ามใช้หรือ push จาก `Documents/.../AVEGEE`**
- branch ที่จะ merge: `codex/20261212T042159Z-6a3c3b02` commit `932d7d72`
  - worktree อยู่ที่ `/Users/agapae/agapae-work/.codex-worktrees/20261212T042159Z-6a3c3b02`
- ใบงานต้นทาง: `Output/Claudy/briefs/2026-12-12-avegee-sl4-tarang-walk-codex.md`
- ภาพที่คุณเป้วาดทับไว้: `Output/Claudy/2026-12-12-tarang-walk/input/`
- หลักฐาน Codex (ไม่ commit) อยู่ใน `output/coordination/2026-12-12-sl4/` ของ worktree
- Claudy ดูแล้ว:
  - polygon ตรงกับภาพ walk
  - ยามาอยู่หลังเสาโคมแล้วถูกบัง อยู่หน้าเสาแล้วไม่ถูกบัง
  - ราวหน้าบังยามาถูกต้อง
  - ปุ่มใบวินิจฉัยกดได้
  - เทสต์ผ่าน 2950 ข้อ
- Codex TW1g กำลังรันอยู่ในอีก worktree **ห้ามแตะ**

## ขั้นตอน
1. รีวิว diff `bec84ef1..932d7d72`
   - แตะเฉพาะห้องตะรางโซน 1 (`room.js`, `room-art-assets.js`, `room-open-areas.js`, ภาพ `th-tarang-*`, เทสต์ และแท็ก `index.html`)
   - ไม่มี `output/` ติดเข้ามาใน commit
   - ตะรางโซน 2–4 ไม่เปลี่ยน
2. merge แบบ `--no-ff` เข้า main ชื่อ commit ขึ้นต้นด้วย `SL4:`
3. รันเทสต์เต็มบน main ต้อง 0 fail
4. ตรวจในเกมที่ `http://127.0.0.1:8942` (ห้าม kill เซิร์ฟเวอร์) เปิดตะรางรอวาระโซน 1 ตอนมีวิญญาณถูกขัง 1–3 ดวง แล้วตรวจ:
   - เดินชนเสาโคมกับขอบลานแล้วหยุด
   - หลังเสาถูกบัง หน้าเสาไม่ถูกบัง
   - หลังราวหน้าถูกบัง
   - คุยนิราได้ และปุ่มใบวินิจฉัยกดได้
   - ทางออกล่างใช้ได้
   - **คุมตัววิญญาณเข้าคุก** (ตัดสินขัง 1 ดวงแล้วดูคนงานพาเดินเข้า) ไม่ติดเสา
   - ไม่มี 404
   - เก็บภาพไว้ที่ `Output/Dale/evidence-sl4/`
5. ถ้าผ่าน ให้ push main แล้วดูว่า deploy ขึ้น Pages ผ่านไหม
6. ลบ worktree และ branch ของ run นี้ (ทั้ง local และ remote)
7. เขียน build note ไว้ที่ `Output/Dale/2026-12-12-avegee-merge-sl4.md`

## ข้อห้าม
- ห้ามแตะ worktree อื่น
  - TW1c `cae8dafe`, TW1d `9b57339e`, TW1e `6b533401`, TW1f `b494148e`, `037dee5b`
  - และ run TW1g ที่กำลังทำ
- ถ้าเจอปัญหาในเกม ห้าม push ให้ส่ง FIX LIST แทน

## เกณฑ์รับงาน
ตอบ **PASS** หรือ **FIX LIST** เรียงเลขตามขั้นตอน 1–7
