# ใบงาน Codex TV5-R3 — ถ่าย/ตัดต่อ Trailer V5 จากเกมที่แก้แล้ว

วันที่ 14 ธ.ค. 2569 · ผู้สั่ง คุณเป้ · ผู้วางแผน Claudy · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy → คุณเป้
ชุดงาน TV5 (R1a → R2 → R1b → **R3**) · ใบนี้เริ่มจาก branch ของ R1b (เกมในโฟลเดอร์นี้มีงานแก้ครบแล้ว)

## บริบท
- **อ่านก่อน:** `docs/handoffs/2026-12-14-tv5-r1a.md`, `…-tv5-r2.md`, `…-tv5-r1b.md` (ใน repo นี้ — r1b บอกวิธีเรียกแต่ละท่าเพื่อถ่าย)
- ต้นฉบับ comment + รหัส: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-14-avegee-trailer-v5/owner-comments.md`
- ภาพ comment: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-14-avegee-trailer-v5/input/<เลข>.png` + `i20.png`
- **trailer V4 ต้นแบบ** (ทำโดย Codex 14 ธ.ค.): สรุป `/Users/agapae/Documents/Work PAE/Claude/AVEGEE/output/trailer-v4/Trailer-V4/CLAUDE-HANDOFF-TH.md` · สคริปต์/ป้าย/เพลง `/Users/agapae/Documents/Work PAE/Claude/AVEGEE/output/trailer-v4/` (`timeline.py` `cut-list.json` `film.py` `score.py` `verify.py` `labels/` `score.wav`) · ตัวอักษรเดิม `/Users/agapae/Documents/Work PAE/Claude/AVEGEE/output/trailer-v3/edit/` · คลิป AI อินโทร `/Users/agapae/Documents/Work PAE/Claude/AVEGEE-trailers/Video AI/AI-*.mp4` · ไฟล์ V4 `/Users/agapae/Documents/Work PAE/Claude/AVEGEE-trailers/Trailer-V4/` หรือ `…/AVEGEE/output/trailer-v4/Trailer-V4/AVEGEE-V4-TH-140s.mp4`
- โฟลเดอร์ `/Users/agapae/Documents/Work PAE/Claude/AVEGEE` เป็น checkout เก่า: **อ่านอย่างเดียว** · คัดลอกสคริปต์ที่ต้องใช้มาไว้ที่ `output/trailer-v5/` ใน worktree นี้ แล้วแก้ path ให้ชี้ของจริงแบบ absolute
- **คุณเป้: "video ใน Trailers คือภาพจากในเกม"** → ทุกช็อตศึก/สอบสวนต้องถ่ายใหม่จากเกมใน worktree นี้ (ไม่ใช้ `output/trailer-v4/game` เก่า)

## ขอบเขต — คงโครง/เพลง/ความยาว ~140 วิ ของ V4 แก้เฉพาะช็อตต่อไปนี้ (เลข = ภาพ comment, เวลา = ใน V4)
1. **TR1** ช็อตสอบสวน 0:19–0:34 (ภาพ 1 2 3): ถ่ายใหม่ให้วิญญาณใช้ท่าร้องไห้/ตกใจจริง ไม่มีน้ำตาลอยทับ
2. **TR2** ~1:04–1:06 (ภาพ 4 5): เพลิงเดินมากลาง → คัตซีนเพลิง → ลูกไฟพุ่งใส่ศัตรู
3. **TR3** ~1:06–1:08 (ภาพ 6 7 8): ตัดคัตซีนทัณฑ์ออก → โกคุเดินมากลาง → คัตซีนโกคุ → โกคุพุ่งโจมตีท่าไม้ตาย · ยามาไม่ค้างท่า ภาพไม่ขาด
4. **TR5** ~1:08–1:10 (ภาพ 9 10): ตัดคัตซีนดำออก → นัวร์เดินมากลาง → คัตซีนนัวร์ → นัวร์พุ่งโจมตี · เซเวอรินหันซ้าย
5. **TR7** ~1:11–1:13 (ภาพ 11 12): ตัดคัตซีนกานต์ออก → ไซเฟอร์เดินมากลาง → คัตซีนไซเฟอร์ → ไซเฟอร์ใช้ท่าไม้ตาย
6. ช็อตศึกอื่นที่ comment ติ (ภาพ 13 14 18 20 22 23 24 26 27 30 32 33 34 35): ถ่ายใหม่จากเกมที่แก้แล้ว — ภาพไม่ขาด ยามา/นิราคม ไม่มีป้าย "ตาของท่าน"/"เขาสวนกลับ"/"ลงมือได้อีก" ท่าไม้ตายใหม่ครบ (หนุมาน/หงอคงหมู่, มูซาชิ 2 ดาบ, มิโนทอร์ชาร์จ, ลำแสงพิฆาต, ยักษ์เหล็กต่อย, ธอร์สายฟ้า, ลูซิเฟอร์)
7. คัตซีนโคลอสเซียม (ภาพ 25 28 29 31): ใช้ภาพที่พลิกหันซ้ายแล้วจากเกม · ชื่อ "ลำแสงพิฆาต"
8. **TR10** ช็อตภาพ 15 (~1:30 ตะเกียงวิเศษ·หงอคง) → **แทนด้วยช็อตจาก i20** = trailer V2 ที่ ~0:56–1:00 (`/Users/agapae/Documents/Work PAE/Claude/AVEGEE-trailers/Trailer-V2/AVEGEE-V2-TH-90s.mp4`, ฉบับ EN ใช้ `…-V2-EN-90s.mp4` ช่วงเดียวกัน) ยามาสวมมงกุฎถือตะเกียง ตัวหนังสือ "อัญเชิญวีรชน" — หาเฟรมที่ตรงกับ `i20.png` แล้วตัดช่วงให้ยาวเท่าช็อตเดิม
9. **TR11** ตัดช็อตภาพ 16 (~1:32 ศึกบูรพาก่อนหงอคง) ออก
10. **TR12** คัตซีนอัญเชิญ (ภาพ 17 19 21 และช็อตคล้ายกันทั้งหมด): ตัดแถบบทพูดสีดำด้านบนออก
11. **TR28** ช็อตจบ (ภาพ 35 ~2:14): รอให้ยามาฟันคลื่นดาบโดนอาร์คอน-ศูนย์ครบก่อนตัดไปโลโก้
12. ทำทั้ง **TH และ EN** แบบ V4 (EN เปลี่ยนเฉพาะข้อความโปรโมต) + คลิปสั้น 15 วิ · 1920×1080 24fps H.264 + AAC · เพลงตัดให้ลงจังหวะช็อตใหม่ ไม่ขาดกลางท่อน

## ข้อห้าม
- ไม่แก้โค้ดเกม (ถ้าเจอบั๊กที่ทำให้ถ่ายไม่ได้ ให้ตั้งสถานะสำหรับถ่ายเหมือน V4 และจดในรายงาน) · ไม่แตะเซฟ
- ไม่ใช้เครดิต Higgsfield/บริการภายนอก · ไม่ใช้ภาพ AI ใหม่นอกจากที่อยู่ในเกม
- ไฟล์ mp4/ภาพถ่ายอยู่ใน `output/trailer-v5/` เท่านั้น **ห้าม `git add` วิดีโอ/เฟรม** (เพิ่มเฉพาะ `docs/handoffs/2026-12-14-tv5-r3.md` ได้)

## เกณฑ์รับงาน
1. ไฟล์ `output/trailer-v5/Trailer-V5/AVEGEE-V5-TH-<วิ>s.mp4`, `AVEGEE-V5-EN-<วิ>s.mp4`, `AVEGEE-V5-TH-15s.mp4`, `AVEGEE-V5-EN-15s.mp4` ผ่าน ffprobe + ถอดรหัสครบทุกเฟรม (verify.py)
2. ทุกข้อ 1–11 ตรวจได้: ทำ `output/trailer-v5/Trailer-V5/compare/` ภาพเทียบ V4|V5 ของทุกภาพ comment 1–35 (ช็อตที่ตัดออกใส่ป้าย "ตัดออก") + แผ่นรวม `compare-sheet.jpg`
3. `cut-list.json` ใหม่ + `CLAUDE-HANDOFF-TH.md` (ตารางเวลาช็อตแบบ V4 + บอกว่าข้อไหนทำอย่างไร)
4. `docs/handoffs/2026-12-14-tv5-r3.md` สั้น ๆ ชี้ไปที่โฟลเดอร์ผลงาน
