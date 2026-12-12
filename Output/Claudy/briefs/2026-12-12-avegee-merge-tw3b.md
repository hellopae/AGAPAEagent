# ใบงาน Dale: รีวิวและ merge TW3 + TW3b (ท่าเดินมือเปล่าอสูรผู้ช่วย 4 โซน)

**เจ้าของ:** Dale · **ผู้สั่ง:** Claudy · 12 ธ.ค. 2569

## งานที่ส่งมา (2 run ต่อกัน — merge branch TW3b ซึ่งรวม TW3 แล้ว)
- TW3: run `20261211T193106Z-a8d1b3c0`, branch `codex/20261211T193106Z-a8d1b3c0` (commit `237945d4`, base `1e5c7a68`), worktree `/Users/agapae/agapae-work/.codex-worktrees/20261211T193106Z-a8d1b3c0`
- TW3b (แก้จังหวะขาเดินข้าง): run `20261212T012124Z-ad423eff`, branch `codex/20261212T012124Z-ad423eff` (commit `17f8cdea`, base `237945d4`), worktree `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261212T012124Z-ad423eff`
- รายงาน: `Output/Codex/runs/<run>/report.md` ทั้งสอง run

**คุณเป้ผ่านแล้ว (12 ธ.ค. "ทำเลยครับ")** — เดินหน้า/หลังผ่านตั้งแต่ TW3, เดินข้างรับตาม TW3b (มีรอยต่อเล็กที่ Cyberhell เฟรม 4 และ Asia เฟรม 7 ที่คุณเป้รับได้)

## สิ่งที่ต้องตรวจ
1. รีวิวโค้ด: พิกัดเฟรมใน `src/worker-*-assets.js` 3 ไฟล์, `workers.js`, `worker-meal-rig.js`, `room.js` (TW3b ใช้แถว 12 ของ sheet-v2 เก็บเฟรม 5–8), สคริปต์ส่งออกใน `scripts/art/`, cache tag ใน `index.html`
2. ไฟล์ที่ไม่ควรเข้า main: TW3b commit `output/coordination/2026-12-12-tw3b/metrics.md` (และอาจมีไฟล์อื่นใต้ `output/coordination/` ของ TW3/TW3b) — ถอดออกจาก tree ใน merge และเพิ่ม `.gitignore`
3. ไฟล์ carry (`worker-*-carry*`) ต้องไม่ถูกแก้ในงานนี้
4. merge `--no-ff` ชื่อ "TW3:" เข้า main ล่าสุด (`45b5b6b7` หรือใหม่กว่า) แก้ไฟล์ชนเอง (คาดว่า `index.html` cache tag)
5. เทสต์ชุดเต็ม fail 0 (ถ้าหมดเวลา รันซ้ำตอนเครื่องว่าง)
6. ตรวจในเกมที่ localhost:8942 (ห้ามปิดเซิร์ฟเวอร์เดิม) ด้วยเบราว์เซอร์ headless:
   - อสูรผู้ช่วยเดินบนแผนที่ 4 โซน ทั้งเดินซ้าย/ขวา และขึ้น/ลง ใช้ภาพใหม่ ไม่มีเฟรมว่าง/กระโดด/ไถล
   - ท่าทำงานอื่น (สร้าง ซ่อม ตัดหนาม เก็บเศษ ยกอาหาร) ยังขึ้นปกติ
   - จับภาพ 2–3 เฟรมเดินข้างต่อโซนไว้ใน `Output/Dale/evidence-tw3/`
7. push main ตาม `docs/git-push-protocol.md` (push main จะเรียก Pages deploy — ถ้าล้มเพราะขนาดเกิน guard ไม่ถือว่าตก งาน DR1 กำลังแก้)
8. ลบ worktree และ branch ของทั้ง 2 run ทั้ง local และ remote
9. build note `Output/Dale/2026-12-12-avegee-merge-tw3.md` แล้ว commit+push ให้ git สะอาด

## ข้อห้าม
- ห้ามแตะ worktree/branch ของ TW1c `cae8dafe`, TW1d `9b57339e`, `037dee5b` และ run Codex ที่กำลังทำอยู่ (TW1e / DR1b)
- ถ้าระบบสิทธิ์ปฏิเสธคำสั่งใด ห้ามหาทางอ้อม ให้รายงานตามจริง

ตอบ PASS หรือ FIX LIST ตามข้อ 1–9 พร้อม merge hash
