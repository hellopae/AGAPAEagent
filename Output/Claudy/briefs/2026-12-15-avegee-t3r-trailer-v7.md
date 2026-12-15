# ใบงาน Codex T3R: ตัด Trailer V7 ตาม comment Trailers3

วันที่ 15 ธ.ค. 2569 · ผู้สั่ง คุณเป้ · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy
ฐาน: worktree นี้ ต่อจาก SD7 → KO1 → F4A → F4B → F4C (มี T3G, PG-S1/S2, SD1–SD5, SD7 ภาพกุมารทอง แล้ว — อ่าน `docs/handoffs/2026-12-15-{t3g,pgs1,pgs2,sd5,sd5m}.md`)
ต้นฉบับ V6b (สคริปต์+ไฟล์งานทั้งหมด): `/Users/agapae/agapae-work/.codex-worktrees/20261214T153450Z-7addf0a0/output/trailer-v6/` — คัดลอกมาไว้ใน `output/trailer-v7/` ของ worktree นี้ แล้วทำต่อ ภาพคุณเป้ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-15-avegee-trailers3/input/` ตาราง `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-15-avegee-trailers3/input/../owner-comments.md`

## สิ่งที่ต้องทำ
1. **T3-1 เพลง (รูป 1):** ตอนนี้หน้าสอบสวนวิญญาณขึ้นไปสักพักแล้วเพลงต่อสู้เพิ่งเข้า → ให้เพลงต่อสู้เข้า **พร้อมเฟรมแรกที่หน้าสอบสวนขึ้น** (ตัดต่อ/ครอสเฟดสั้น ≤ 0.3 วิ ตรงจุดตัดภาพ) ทั้ง TH/EN 140s และฉบับ 15s ถ้ามีจุดเปลี่ยนเพลงแบบเดียวกัน
2. **T3-3..5 (รูป 4–6):** ตัดข้อความ "ชายแดน 1-2", "ชายแดน 2-3", "ชายแดน 3-4" (บรรทัดเล็กเหนือ "ร่วมผจญภัยไปกับ ยามา") ออก ทั้ง TH/EN (EN อาจเป็น "Frontier 1-2") — คงหัวข้อหลักไว้
3. **ถ่ายใหม่ทุกช็อตที่เกมเปลี่ยน:** ด่านกระทะทองแดง/โลกันตนรก (T3G-A) · ศึกสุดท้ายอาร์คอน-ศูนย์ ท่าประสานพิพากษา (T3G-B,C) · ศึกโคลอสเซียม (T3G-D) · ช็อตที่วีรชนตีธรรมดา/ท่าพิเศษที่ขนาดเปลี่ยน (PG-S1/S2) · **ทุกช็อตที่มี เหลียนกัง เอียร์ลิน ลูแปง/แพตช์ กุมารทอง (ร่าง SD ใหม่ — เช่นฉากบอสโซนบูรพา Astra SD plan ข้อ 9 `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-15-avegee-sd-plan.md`)** · **ช็อตที่ FB4 เปลี่ยน (เปรต/ทัณฑสูร/วิญญาณ/อรุณเดช ขนาดและท่า, บอสชายแดนถูกมัด, แท่นฝึกดาบ, ศึกหนุมาน — อ่าน `docs/handoffs/2026-12-15-{ko1,f4a,f4b,f4c}.md`)** · ช็อตอื่นใช้เฟรมเดิมของ V6b
4. ชื่อไฟล์ `AVEGEE-V7-{TH,EN}-{140s,15s}.mp4` ที่ `output/trailer-v7/Trailer-V7/` · verify (ffprobe + ถอดรหัสครบ + ความยาวเท่าเดิม) · ห้าม git add วิดีโอ/เฟรม

## เกณฑ์รับงาน
1. ตารางทุกข้อ T3-1..8: เวลาใน V6b → V7 + ภาพเทียบ V6b|V7 (T3-1 ให้กราฟคลื่นเสียง/เวลาเปลี่ยนเพลงเทียบเฟรมตัดภาพ ต่าง ≤ 1 เฟรม)
2. `compare-sheet.jpg` รวม + verify.log + `docs/handoffs/2026-12-15-t3r.md`
