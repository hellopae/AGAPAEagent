# AVEGEE RR2: ต้นไม้ในเมือง + ลำแสงกระจก + หน้าต่างผ่านหอ (23 ธ.ค. 2569)

branch `claude/rr2-town-beam-window` ที่ `~/agapae-work/.toby-worktrees/rr2` · ยังไม่ merge ไม่ push
commit `4dac7464` (R1+R4) `00327464` (R10b) `47537d37` (R11) `b25817ca` (cache id)

## สิ่งที่ build
- R1: ต้นไม้ที่บังยามาจางเหลือ 0.45 ไม่วาดยามาทับต้นไม้แล้ว อาคารเหมือนเดิม
- R4: เอาต้นไม้แดง `red-tree-west-tree-03` ออกเฉพาะโครงใหม่ (`?blockout=0` ยังมี)
- R10b: ลำแสงหอส่องกรรมวาดบน canvas (แกนขาวอุ่น รัศมีทอง ไล่แสง ละอองทอง แฉกแสง แสงบนพื้น)
- R11: หน้าต่างกลางจอ "ฝึกที่หอนี้ผ่านไปแล้ว / Tower Cleared"

## ไฟล์ที่แตะ
`src/route-blockout/town-view.js` `src/scene.js` `src/town-scenery.js` `src/town-ground-sprites.js` `src/mirror-beam-fx.js` (ใหม่) `src/mirror-charge.js` `src/drill-gate.js` (ใหม่) `src/ui.js` `src/compact-ui.css` `index.html` `tests/rr2-town-beam-window.test.mjs` (ใหม่) `tests/mirror-charge-f3.test.mjs` (แก้ assert สีลำแสง)

## วิธีรัน/ทดสอบเอง
```
cd ~/agapae-work/.toby-worktrees/rr2
python3 scripts/serve-nocache.py 8871
```
เปิด http://127.0.0.1:8871/
1. เมืองโซน 1 เดินไปหลังต้นไทรสองต้นหน้าบันไดลานศาล ต้นไม้ต้องจางและเห็นยามา
2. ลานกระทะ มุมขวาล่าง ต้นไม้แดงบนหน้าผาต้องหายไป
3. หอส่องกรรม กด "วางของวิเศษ" แล้วหมุนกระจกให้โดน ดูลำแสง
4. หอที่ฝึกผ่านแล้ว กด "หมุนกระจก" ต้องขึ้นหน้าต่าง ปิดด้วยปุ่ม / Esc / คลิกนอกกรอบ

ภาพก่อน/หลังและคลิป: `~/agapae-work/.toby-worktrees/rr2/output/coordination/2026-12-23-rooms-round2/RR2/`

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่บังคับ ตราผ่านตอนนี้ใช้รูปตะเกียงเดิม + เครื่องหมายถูกวาดด้วยโค้ด ถ้าอยากได้ตราวาดมือ: `img/ui/seal-cleared-v1.webp` 256×256 พื้นโปร่ง มุมตรง 1 เฟรม

## สิ่งที่ยังไม่ทำ
- ยังไม่ได้รันเทสต์บนผลรวมกับ `claude/town-center` ล่าสุด `8d0b030a` (ลอง merge-tree แล้วไม่ชน)
- ยังไม่ได้ลองบนเบราว์เซอร์ Brave ของคุณเป้หรือมือถือจริง
