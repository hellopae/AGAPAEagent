# ส่งต่อ Codex: คิว FB4 (ถ้า Claude ชน weekly limit)

เขียน 15 ธ.ค. 2569 ~23:10 · Claude weekly เหลือ ~9% (reset 16 ธ.ค. 23:00) · คุณเป้สั่ง "ถ้า limited จะเต็มก่อน สรุปงานให้ codex"

## สถานะ
- repo `/Users/agapae/agapae-work/AVEGEE` · `main` = `3a7149e3` (KO1 + SD7 + F4A) push แล้ว · Claudy ตรวจภาพผ่านทั้ง 3 งาน
- คิวอัตโนมัติกำลังรัน (ไม่ต้องสั่งใหม่): `Output/Codex/runs/queue-1215-fb4.sh` → F4B (กำลังทำ) → F4C → T3R แล้ว `wait-fb4-then-pf4.sh` รัน PF4 ต่อ · log `Output/Codex/runs/queue-1215-fb4.log` · เครื่องกัน sleep ด้วย caffeinate จนคิวจบ
- แผน/รหัสคอมเมนต์: `Output/Claudy/2026-12-15-avegee-fb4/PLAN.md` · ข้อความคุณเป้ `owner-comments.md` · ใบงาน `Output/Claudy/briefs/2026-12-15-avegee-{f4b-battle-size-anim,f4c-art,t3r-trailer-v7,f4pf-perf-fix}.md`

## สิ่งที่ Codex (app) ต้องทำแทน Claudy เมื่อแต่ละ run จบ (`ready_for_review` ใน log)
ทำทีละ run ตามลำดับ F4B → F4C → T3R → PF4 (commit ต่อกันเป็นเส้นเดียว):
1. อ่าน `Output/Codex/runs/<run_id>/report.md` + `docs/handoffs/2026-12-15-<f4b|f4c|t3r|pf4>.md` ใน worktree ของ run
2. ตรวจ **ภาพหลักฐาน** ใน `output/coordination/2026-12-15-<...>/` ด้วยตาเทียบเกณฑ์รับงานในใบงาน — ไม่เชื่อแค่รายงาน:
   - F4B: เปรตมีท่าขยับจริง (ไม่ยืนค้าง) และตัวใหญ่ขึ้น ≈ เส้นแดงรูป 7 · ทัณฑสูร/วิญญาณใหญ่ขึ้น ไม่ทับ UI · ปีกอรุณเดชไม่ขาดทุกท่า
   - F4C: แท่นฝึกดาบตรงที่ดำเคยยืน · ดาบปักแท่นทัณฑ์เพิ่ม ไม่บังทางเดิน · บอสชายแดนถูกมัดครบ 3 ที่ (แผนที่/สอบสวน/cutscene) · ภาพก่อนหนุมานมา (นิราพลิกแฟ้ม แสงทองแหวกเมฆ) ตัวละคร SD
   - T3R: ตารางเวลา V6b→V7 ครบ T3-1..8 · เพลงเข้าพร้อมหน้าสอบสวน (≤1 เฟรม) · verify.log ผ่าน
   - PF4: ตาราง p95/long tasks ก่อน|หลัง ผ่านเกณฑ์ข้อ 8 รายงาน Astra · ภาพคุณภาพไม่แย่ลง
3. ผ่าน → `cd /Users/agapae/agapae-work/AVEGEE && git merge --ff-only <commit ใน log> && node --test <เทสต์ของงานนั้น> && git push origin main` · เทสต์เต็มชุด (~20 นาที) ใช้ `final.log` ของ run ได้ (รันซ้ำพร้อม run อื่นแล้ว `balance28b` ค้าง)
4. ไม่ผ่าน → แก้ 1 รอบบน worktree เดิม (ห้ามวนเกิน 1 รอบ) แล้วจดใน PLAN.md ให้คุณเป้ตัดสิน
5. ถ้า chain STOP (`rate_limited`) → ดูเวลาใน `Output/Codex/runs/<run_id>/stderr.log` แล้วรันต่อ: `START=<worktree run ก่อนหน้า> STEPS="<ขั้นที่เหลือ>" nohup Output/Codex/runs/queue-1215-fb4.sh & disown`
6. ห้าม git add ภาพ/วิดีโอหลักฐาน · ห้ามลบ worktree Codex จนคุณเป้ตรวจ · trailer V7 ส่งให้คุณเป้ดูที่ `Output/Review/2026-12-15-avegee-trailer-v7/`
7. จบแต่ละงาน: อัปเดตคอลัมน์สถานะใน `PLAN.md` แล้ว commit+push repo `AGAPAE Agent`

## ข้อที่รอคุณเป้ดูในเกม
- "เขาสวนกลับ" (รูป 23) Codex ว่าตัดไปแล้วตั้งแต่ TV5 — ถ้าคุณเป้ยังเห็นให้หาใหม่
- ไอคอนแม่กุญแจบนแผนที่ (UI2) เล็กมาก — ถ้าคุณเป้ว่าไม่ชัดให้ขยาย
