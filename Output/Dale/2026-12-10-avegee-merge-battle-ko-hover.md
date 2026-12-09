# AVEGEE · merge BT1/BT2/BT3/UI1 (Codex run 20261209T180513Z-7376e925)

**ผล: PASS** · push main `e27cd778` (merge `--no-ff` "BT1-3/UI1: ...") · Pages `version.json` = `e27cd778` ยืนยันแล้ว (Actions Deploy Pages success)
Live: https://hellopae.github.io/AVEGEE/

## รีวิว (4 เรื่อง)
- **BT1** หนุมานฝ่ายเรา: เพิ่ม `battle-hanuman` ใน `TEAM_DRAWN_FACING_RIGHT` (ไม่พลิก) · บอส `boss-hanuman-th` ยังพลิกเหมือนเดิม (เทสต์ใหม่ยืนยันทั้งสองฝั่ง) · ในเกมโซน 3 หนุมานหันขวา
- **BT2** KO ทีม 6 ท่า (th/west yama, west boon, west guard, west nira, cyberhell guard) ปรับ `bodyHeight` รายท่า · แวน เฮลซิง (west guard) 1.20 -> 0.95 · ภาพ Codex แสดงแวน เฮลซิงล้มขนาดพอดีข้างเกรซ/ซิบิล
- **BT3** เปิดภาพ webp ดูแล้ว: **17 จาก 17 แบบเป็นท่านอนที่วาดใหม่จริง** (ImageGen, ข้อต่อพับ/ทับซ้อน ไม่ใช่ภาพยืนเอียง) ดูแผ่นเทียบ `Output/Review/2026-12-10-battle-ko-hover/3-foe-ko-17-sprites.webp`
  - มีท่านอน: เปรต เปรต2 สุนัขนรก กระหัง ปอบ ตานี (th) · กากิ คาชะ นุเคะคุบิ ดวงไฟวิญญาณ (asia) · โครงกระดูก (west) · บอต บั๊ก หนอน โล่ม่วง หอกม่วง ค้อนม่วง (cyberhell)
  - ยัง fallback (จาง + เลื่อนลง 8px): บอส/บอสชายแดน/ศึกอีเวนต์/วิญญาณ/mob-q-*/หุ่นซ้อม — รายการเต็มใน `codex-report.md` (ในโฟลเดอร์ Review)
- **UI1** hover/focus ปุ่มไอคอน: พื้นโปร่ง กรอบ/เงาถูกล้าง `drop-shadow` ทองที่ภาพ · ตรวจ computed style ในเบราว์เซอร์: bg rgba(0,0,0,0), box-shadow none, filter drop-shadow เหลืองทอง (ลูกทีม/หนังสือ/กระเป๋า)
- cache-bust: แท็ก `<script src=ui.js?v=...>` ตรง import map (script ตรวจโดย regex หลัง resolve conflict) · `?v=` ของ battle-ko/fx/facing/scale/combat-sprites/menu-ui.css/battle-turns.css ใหม่ครบ
- ไม่มีโค้ดดีบักใน diff · `tests-*.log` ไม่ได้อยู่ใน branch (มีแค่ `tests-summary.md` สั้น ๆ + `measure.py`) จึงไม่ต้องตัดอะไร

## Merge
- branch ฐาน = `bec6d625` (ก่อน OPS1) -> ชนที่แท็ก `ui.js` ใน index.html เท่านั้น · แก้โดยใช้ suffix ของ branch (`...menus-dec10-ko-hover-v2`) ทั้งแท็กและ import map (ทั้งสองตรงกัน) · branch ตัด `-mg1209` ออกจาก ui.js entry แต่ `?v` ใหม่เป็น suffix ใหม่อยู่แล้ว ไม่กระทบ cache
- ภาพหลักฐานย้ายไป `AGAPAE Agent/Output/Review/2026-12-10-battle-ko-hover/` · ลบ worktree + branch `codex/20261209T180513Z-7376e925` (local + remote) หลัง merge

## เทสต์ (`node --test --test-concurrency=6 tests/*.test.mjs`, 21 นาที)
**tests 2872 · pass 2855 · fail 17**
- 17 ข้อที่ตก = ชุดเดียวกับที่ตกบน `b4db1413` ทุกชื่อ (รันไฟล์เดียวกันบน worktree ของ b4db1413 แล้ว diff ชื่อ = เหมือนกัน) -> **ไม่มีข้อตกใหม่**
- ในลิสต์ 13 ข้อของใบงาน T1: ข้อ 1 (P7 krata-qte Thai literals) และข้อ 3 (hand-over 7 import map) **ผ่านแล้วในรอบนี้** · ที่เหลือตกเหมือนเดิม + อีก 7 ข้อที่ตกบน b4db1413 ด้วยแต่ไม่อยู่ในลิสต์ 13 (C1 imported release aliases, FB2-10/15 keeper cards, interrogation-picker handbook, N4 scene.js flow, prison-break "three foes", Q2 guide HTML, theme-v4 simple sentence) -> ส่งต่อให้ใบงาน T1 รวมเป็น 17 ข้อ

## ตรวจในเกม (Chromium 1600x900, http://127.0.0.1:8942/ เสิร์ฟจาก clone main)
ภาพ: `Output/Review/2026-12-10-battle-ko-hover/`
- `1-west-hanuman-right-taan-ko.png` โซน 3: หนุมานหันขวา, ทัณฑ์ล้มท่านอน, โครงกระดูก 3 ตัว
- `2-west-skeletons-lying.png` โครงกระดูก 2 ตัวล้มท่านอนจริง ตัวที่ 3 ยืน
- `4-west-vanhelsing-ko-codex.webp` แวน เฮลซิง/เกรซ/ซิบิลล้ม ขนาดพอดี (ภาพจาก Codex ชุด ศึกชายแดนระลอก 4 — แวน เฮลซิงไม่เข้าศึกเดินสุ่มในเกม จึงใช้ภาพศึกชายแดนของ Codex)
- `ui1-hover-team/book/bag.png` hover ในเมือง
- console: ไม่มี error/404 ใหม่ (มีแค่ `requestfailed intro-opening-v3.mp4` จาก python http.server ไม่รองรับ range — ไม่เกี่ยว ไฟล์มีอยู่)
- live: `img/ko-pose-v1/foes/mob-skeleton-west.webp` และ manifest `?v=...-dec10-ko` ตอบ 200 บน Pages

## ย้อนกลับ
`git revert -m 1 e27cd778` บน AVEGEE main แล้ว push (ไม่ force)
