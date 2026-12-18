# ใบงาน CB1: bump cache id รวบยอดให้ main พร้อม deploy (Dale)

## บริบท
- ตั้งแต่ T1–T4 มีงานหลายชุดที่ merge เข้า main โดยตั้งใจไม่ bump cache id เพราะเทสต์ล็อก id ไว้ และ Pages deploy ยังพักอยู่ (เว็บเกิน 1 GB) ชุดที่เกี่ยวข้อง:
  - T1–T4, T3 `222dd843`
  - FX1 `60b77808`, FX2a `0746421b`, FX2b `163b2d9f`
  - T2b `366ba6bd`, FXO1+PT1 `a0457ba8`, LT1+RM1 `c7c567fe`, FL1 `da7a7298`
- ถ้าวันหนึ่งเปิด deploy โดยไม่ bump ผู้เล่นที่มี cache เก่าจะได้ JS/CSS เก่าปนกับใหม่
- โน้ตเดิมใน PLAN: bump cache id ของ `battle-fx.js` / `battle-fx-map.js` / `battle-fx-tex.js` / `ui.js` (รวมไฟล์ของ T1/T4) แล้วผ่อน regex `$` ในเทสต์ tv5-r1c, tv6-p, tv6-v, tv6-w, fn1-border, tw2 ทำครั้งเดียวรวมทั้งหมด
- main ปัจจุบันคือ `da7a7298`

## ขั้นตอน
1. สร้าง worktree ใหม่ `/Users/agapae/agapae-work/.dale-worktrees/cb1-cache` บน branch `dale/cb1-cache` จาก origin/main ใน repo `/Users/agapae/agapae-work/AVEGEE`
2. หา commit ล่าสุดที่ deploy ขึ้น Pages สำเร็จ ดูได้จาก `gh run list` ของ workflow pages หรือ tag/บันทึก deploy จากนั้นทำรายการไฟล์ JS/CSS/JSON ที่ถูกโหลดผ่าน import-map หรือ `?v=` และเปลี่ยนตั้งแต่ commit นั้น
3. bump cache id ของไฟล์ในรายการทั้งหมดตามรูปแบบที่ repo ใช้อยู่ ทั้ง import-map ใน `index.html` และ `?v=` ใน CSS/HTML/โค้ดที่โหลดภาพ/JSON ใหม่ ภาพใหม่ที่ชื่อไม่ซ้ำของเดิมไม่ต้อง bump
4. ปรับเทสต์ที่ล็อก id เดิม ให้ตรวจว่า id ใหม่ถูกต้องและสอดคล้องกัน ห้ามลบการตรวจทิ้ง ถ้าผ่อน regex ต้องยังจับกรณีลืม bump ได้
5. รันเทสต์เต็ม `node --test tests/*.test.mjs` ให้ผ่าน
6. เปิดเกมบนเซิร์ฟเวอร์ทดสอบ (พอร์ตอื่นที่ไม่ใช่ 8942) แล้วเข้าฉากต่อสู้ 1 ครั้ง console ต้องไม่มี 404 และไม่มี error import
7. ผ่านแล้ว merge แบบ fast-forward เข้า main, push origin main แล้วย้าย preview 8942 ไปที่ commit ใหม่

## ข้อห้าม
- ห้ามเปิด Pages deploy หรือ trigger workflow deploy เพราะยังพักอยู่ตามที่คุณเป้สั่ง
- ห้ามแตะโค้ดเกม/ภาพนอกจาก id
- ห้ามลบ Codex worktree
- ปิดเซิร์ฟเวอร์ทดสอบที่ตัวเองเปิด

## เกณฑ์รับงาน
1. มีรายการไฟล์ที่ bump พร้อมเหตุผล อ้างอิง commit deploy ล่าสุด
2. เทสต์เต็มผ่าน และเทสต์ยังจับกรณีลืม bump ได้ ให้ลองถอย id ไฟล์หนึ่งแล้วเทสต์ต้องตก
3. เกมโหลดได้ ไม่มี 404 และไม่มี error import
4. รายงานที่ `Output/Dale/2026-12-18-cb1-cache-bump.md`
