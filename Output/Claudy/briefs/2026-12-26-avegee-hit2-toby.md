# HIT2 — ต่อ effect หมัดและกรงเล็บชุดใหม่เข้าเกม (Toby)
คำสั่งคุณเป้ 26 ธ.ค.: "Effect หมัดและกรงเล็บ ดูเป็น graphic ง่ายๆไปครับ ช่วยแก้ให้ดูสวยกว่านี้ครับ"

ฐาน: `claude/mus1` หลัง Claudy ตรวจผ่าน · worktree ใหม่ `~/agapae-work/.toby-worktrees/hit2` branch `claude/hit2` · ห้ามแตะ main, 8942
ภาพจาก Codex (Claudy ตรวจผ่าน): commit `2c00fd55` → `git checkout 2c00fd55 -- img/fx/fx-punch-impact.webp img/fx/fx-punch-shock.webp img/fx/fx-punch-streaks.webp img/fx/fx-claw-rake.webp img/fx/fx-claw-rake-jade.webp`
แบบที่ต้องได้: `/Users/agapae/agapae-work/.codex-worktrees/20261226T094558Z-a3c4552e/output/coordination/2026-12-26-hit2/` (mock-punch.jpg, mock-claw.jpg, NOTES.md)

## งาน
1. ลงทะเบียน 5 ภาพใน `TEX` (blend `lighter` พื้นดำ) แผ่น 4 เฟรมเล่นเรียง F1→F4 ครั้งเดียว ไม่สุ่มเฟรม · เฟรมต่อเฟรมครอสเฟดสั้น ๆ ได้ถ้าดูกระตุก
2. `R.punch`: shock + streaks อยู่หลัง impact ขนาดรวม 1.0–1.25 เท่าของความสูงศัตรู **ห้ามเด่นกว่าฟันดาบของยามา** · F2 ตรงจังหวะโดน (HIT_AT เดิม) · สะเก็ดและฝุ่นเท้าใช้ของเดิม
3. `R.claw`: ริวจินใช้ `fx-claw-rake-jade` ยอร์มุงกานด์ใช้ `fx-claw-rake` · F3 สั้นพอไม่บังหน้าศัตรูนาน
4. `R.pierce` และ `R.bash_multi`: เลิกใช้ `fx-hit-wave`/`fx-hit-star` เปลี่ยนเป็น `fx-punch-shock` และ `fx-club-impact` หรือภาพเดิมใน `img/fx/` ที่เข้ากัน
5. ลบ `fx-hit-star` `fx-hit-lines` `fx-hit-wave` `fx-hit-claw` ออกจากโค้ดและเทสต์ให้หมด · ศัตรูฝั่งตรงข้าม (โจมตีจากขวาไปซ้าย) ต้องกลับด้านถูก
6. จังหวะโดน ตัวเลข ความเสียหาย กล้อง เสียง ห้ามเปลี่ยน · ห้ามแตะฟันดาบยามา ทุบหนัก คริติคอล ท่าไม้ตาย

## เกณฑ์รับงาน
- เทียบภาพในเกมจริงกับ mock แล้วได้คุณภาพเท่ากันบนฉากสว่าง (โซน 2) และมืด (โซน 1, 4) · ภาพโหลดก่อนศึกเริ่ม ไม่ขึ้นช้าในหมัดแรก
- เวลา JS ต่อเฟรมไม่แย่กว่า HIT1 อย่างมีนัย · เทสต์ทั้งชุดผ่าน (3 ส่วนขนาน)
- คลิป `Output/Review/2026-12-26-hit-fx/แบบใหม่-HIT2/`: `punch.mp4` `claw.mp4` `pierce.mp4` `combo.mp4` ซ้าย HIT1 ขวาใหม่ ความเร็วจริงแล้วตามด้วย 0.35 เท่า **ให้จังหวะโดนอยู่ในคลิปทั้งสองช่วง** + ภาพนิ่งรวม · รายงาน `Output/Toby/2026-12-26-avegee-hit2.md`

## งานพ่วงจาก MUS1 (แยก commit)
- หน้าศาลตัดสินบอสชายแดน/บอสสุดท้าย (จุดที่ MUS1 รายงานว่าเป็น `ui.js:9730`): เปลี่ยนเป็น `bgm-trial` (Claudy ตัดสิน: เป็นฉากพิพากษา ใบงาน MUS1 เขียนผิดว่าเป็นในอาคาร)
- เพลงโซนต้องเล่นต่อจากจุดเดิมแม้เซิร์ฟเวอร์ไม่รองรับ Range (8942 เป็นแบบนั้น): โหลดเพลงโซนปัจจุบันทั้งไฟล์เป็น blob เบื้องหลังด้วย `preloadBgm` ก่อนใช้ แล้วยืนยันในเบราว์เซอร์กับ `python3 -m http.server`
- `output/frontier/test-ui.js` และ `output/zone-update/test-ui.js` import `src/zone-map.js` ที่ลบไปแล้ว: แก้ให้ตรงของปัจจุบัน หรือลบเฉพาะส่วนที่ทดสอบแผนที่
- `AUDIO.md`: แก้เพดานขนาดเพลงเดิม 6 MB ให้ตรงจริง (11 เพลง 20.4 MB)
