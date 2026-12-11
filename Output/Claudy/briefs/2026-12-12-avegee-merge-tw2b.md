# ใบงาน Dale: รีวิวและ merge TW2b (ล้างหมอกเทาโครงกระดูก + มนุษย์หมาป่า)

**เจ้าของ:** Dale · **ผู้สั่ง:** Claudy · 12 ธ.ค. 2569

## ข้อมูลงาน
- Codex run `20261211T163643Z-15a1b235`
- branch `codex/20261211T163643Z-15a1b235` (commit `8c59efe3`) แตกจาก main `02200a87`
- worktree: `/Users/agapae/agapae-work/.codex-worktrees/20261211T163643Z-15a1b235`
- รายงาน: `Output/Codex/runs/20261211T163643Z-15a1b235/report.md`
- Claudy ดูภาพก่อน/หลังแล้ว: skeleton สะอาด ตัวละครครบ

## ไฟล์ที่เปลี่ยน
- `img/enemy-walk-vertical/mob-skeleton.webp`
- `img/enemy-walk-vertical/mob-werewolf.webp`
- `img/mob-werewolf-walk.webp`
- `tests/enemy-walk-th.test.mjs`
- `.gitignore`

## ต้องตรวจ
1. diff มีแค่ไฟล์ข้างบน ห้ามมีโค้ดใน `src/`
2. ไฟล์ webp ใช้ RIFF padding เพื่อให้จำนวนไบต์เท่าเดิม (ดูรายงาน Codex)
   - เปิดด้วย Pillow / dwebp ต้องได้
   - เปิดดูในเกมที่ localhost:8942 แล้วภาพต้องขึ้นจริง ถ้าดูไม่ทัน ให้เช็กว่าเบราว์เซอร์ headless ถอดรหัสได้
   - ถ้าไฟล์มีปัญหา ให้ encode ใหม่เป็น webp ปกติ (ขนาดไม่ต้องเท่าเดิม) แล้วตรวจว่าเทสต์ไม่ได้ผูกกับขนาดไบต์
3. เทสต์ที่แก้ใน `enemy-walk-th.test.mjs` ยังตรวจของที่ควรตรวจ ไม่ได้ทำให้เทสต์หลวมลง
4. merge `--no-ff` ชื่อ "TW2b:" แล้วรันเทสต์เต็ม fail 0 และ push main ตาม `docs/git-push-protocol.md`
   - **ไม่ต้องรอ Pages** เพราะตกลงกันแล้วว่าตรวจในเครื่อง
5. ลบ worktree และ branch ทั้ง local และ remote
6. เขียน build note `Output/Dale/2026-12-12-avegee-merge-tw2b.md` แล้ว commit+push ให้ git สะอาด

## ข้อห้าม
- ห้ามแตะ branch หรือ worktree ของ TW1b (`20261211T165731Z-7ee6b365`) เพราะรอคุณเป้ตรวจ
- ห้ามแตะ SR1 (`20261211T172314Z-ce306aea`) เพราะ Codex กำลังทำอยู่
- ห้ามปิดเซิร์ฟเวอร์ 8942 (PID 97260)
- ถ้าระบบสิทธิ์ปฏิเสธคำสั่งใด ห้ามหาทางอ้อม ให้รายงานตามจริง

ตอบ PASS หรือ FIX LIST ตามข้อ 1–6 พร้อม merge hash
