# ใบงาน Codex TV6-R: ถ่าย/ตัดต่อ Trailer V6 จากเกมที่แก้แล้ว

วันที่ 14 ธ.ค. 2569 · ผู้สั่ง คุณเป้ · ผู้วางแผน Claudy · ผู้ทำ Codex (`--model gpt-6.3-astra --effort high`) · ผู้ตรวจ Claudy → คุณเป้
ฐาน: worktree ของ TV6-W (มี TV6-P, P1b, V, W ครบ) — อ่าน `docs/handoffs/2026-12-14-tv6-w.md` ด้วย (ร่างอัญเชิญริวจิน ฯลฯ ขยับท่าโจมตีแล้ว)

## บริบท
- คุณเป้ตรวจ V5 แล้วสั่งแก้ในเกม: ต้นฉบับ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/2026-12-14-avegee-trailer-v6/owner-comments.md` (V6-1..6) · ภาพ `…/trailer-v6/input/` 
- อ่าน handoff ใน repo: `docs/handoffs/2026-12-14-tv6-p.md`, `…-tv6-p1b.md`, `…-tv6-v.md` (effect ท่าไม้ตายใหม่ทั้งเกม + วิธีเรียกท่าแต่ละท่า), `…-tv5-r3.md` (วิธีถ่าย V5)
- **ต้นแบบ V5 (ใช้โครงเดิมทั้งหมด):** ไฟล์งาน/สคริปต์อยู่ที่ `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/20261214T073753Z-21acb2b4/output/trailer-v5/` (paths.py shot.py filmSetup.js cases.py battles.py col.py sync.js lamp.py timeline.py film.py score.py notes.py mux.py comparisons.py verify.py cut-list.json cut-list-15s.json labels เพลง) · ผลงาน V5 + ตารางเวลาช็อต: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-14-avegee-trailer-v5/` (`CLAUDE-HANDOFF-TH.md`, `cut-list.json`, `AVEGEE-V5-TH-140s.mp4`)
- โฟลเดอร์ worktree V5 **อ่านอย่างเดียว** · คัดลอกสคริปต์มาไว้ `output/trailer-v6/` ใน worktree นี้แล้วแก้ path ให้ชี้เกมใน worktree นี้

## ขอบเขต — คงโครง เพลง ความยาว 140 วิ และลำดับช็อตของ V5 · ถ่ายใหม่จากเกมใน worktree นี้เฉพาะ:
1. **V6-1 กระทะทองแดง** 00:38.75–00:46.25 — V5 ใช้ภาพห้องเก่าของ V4 → ถ่ายใหม่จากเกมให้เห็นวิญญาณอยู่ในกระทะ (ขอบทองหน้ากระทะบังท่อนล่าง) เวลาเดิม 00:40 ต้องมีวิญญาณ 3 ตัวในกรอบเหมือนภาพ 0
2. **V6-2 นัวร์** 01:08.75–01:11.25 — ถ่ายใหม่ด้วย **การตั้งฉากเดียวกับ V5** (ทีม ศัตรู ตำแหน่งกล้อง) แล้วตรวจว่านัวร์หยุดซ้ายของเซเวอริน ไม่ไปโผล่ขวาเหมือนภาพ comment 3 (`/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/2026-12-14-avegee-trailer-v5/compare/` หรือรายงานเวลา 01:10) ถ้ายังเลยเป้า **หยุดและรายงาน** พร้อมภาพ ไม่ต้องแก้โค้ดเอง
3. **V6-3 กวนอู** ช็อต 01:17.50–01:30 — ตัวกวนอูยืนและพุ่งขนาดเท่ากัน
4. **V6-4 ม้าไม้ (โทรจัน-9 / แม่ทัพปีศาจ)** 01:11.25–01:13.75 — ม้าไม้ตัวใหญ่ขึ้น
5. **V6-5 ทุกช็อตที่มีท่าไม้ตาย/ท่าพิเศษ** 01:03.75–01:17.50, 01:32.50–02:15 (เพลิง โกคุ นัวร์ ไซเฟอร์ หอกวาลคีรี หนุมาน หงอคงร่างแยกส้ม มูซาชิ ประตูลูซิเฟอร์ มิโนทอร์ เมดูซา ลำแสงพิฆาต ซี-8 ธอร์ ลูซิเฟอร์ ประสานพิพากษา + คลื่นดาบยามา) — ถ่ายใหม่ให้เห็น effect ใหม่ · ถ้า V5 มีช็อตวีรชนที่ TV6-W ให้ขยับแล้ว ถ่ายใหม่ให้เห็นท่าโจมตี
6. ช็อตอื่นใช้ภาพจาก V5 ได้ (อินโทร AI, สอบสวน, เดินทาง, โลโก้)
7. ทั้ง **TH และ EN** ฉบับ 140 วิ + ฉบับสั้น 15 วิ แบบ V5 · 1920×1080 24fps H.264 + AAC · เสียงกระทบลงจังหวะท่าใหม่
8. ช็อตจบ: คลื่นดาบยามาต้องโดนอาร์คอน-ศูนย์ครบก่อนตัดไปโลโก้ (เหมือน V5)

## ข้อห้าม
- ไม่แก้โค้ดเกม ไม่แตะเซฟ · ไม่ใช้บริการภายนอก/ภาพ AI ใหม่
- mp4/เฟรมอยู่ใน `output/trailer-v6/` เท่านั้น **ห้าม `git add` วิดีโอ/เฟรม** (commit ได้เฉพาะ `docs/handoffs/2026-12-14-tv6-r.md`)

## เกณฑ์รับงาน
1. `output/trailer-v6/Trailer-V6/AVEGEE-V6-{TH,EN}-140s.mp4` และ `AVEGEE-V6-{TH,EN}-15s.mp4` ผ่าน verify (ffprobe + ถอดรหัสครบทุกเฟรม)
2. `output/trailer-v6/Trailer-V6/compare/` ภาพเทียบ **V5 | V6** ของภาพ comment คุณเป้ 0–19 (เวลาเดียวกัน) + `compare-sheet.jpg`
3. `cut-list.json` + `CLAUDE-HANDOFF-TH.md` ตารางเวลาช็อตแบบ V5 บอกว่าช็อตไหนถ่ายใหม่
4. รายงานข้อ V6-2 ชัดเจน: ภาพ 6 เฟรมนัวร์พุ่ง + ระยะห่างกับเซเวอริน
5. `docs/handoffs/2026-12-14-tv6-r.md`
