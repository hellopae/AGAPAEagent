# ใบงาน Toby FA2c — เก็บ 4 จุดที่ Dale เห็นในเกม (ท่าศัตรู) · 13 ธ.ค. 2569

Repo: `/Users/agapae/agapae-work/AVEGEE` main 5a75b55d · worktree ใหม่ `/Users/agapae/agapae-work/.toby-worktrees/fa2c` branch `toby/fa2c-foe-anim-polish` · ห้าม merge/push main · เซิร์ฟเวอร์ 8942 ห้ามปิด (ใช้พอร์ตอื่น) · kill เฉพาะ pid ที่ตัวเองเปิด ห้าม pkill แบบกว้าง

## ที่มา
โน้ต Dale: `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Dale/2026-12-13-fa-merge2.md` + ภาพ `Output/Dale/fa-merge2/`

## ขอบเขต
1. **ท่าล้มบอสโดนจอสรุปผลทับ** — ชนะ frontierBreach (ทัณฑสูร) แล้วจอผลขึ้นทันที เห็น KO ไม่ทัน → ให้จอสรุปผล/รางวัลรอจน KO ของศัตรูตัวสุดท้ายถึงเฟรมค้าง (~300 ms) + พักสั้น ๆ (~400 ms) ก่อนขึ้น · เฉพาะเมื่อมี KO atlas · ตรวจทุกชนิดศึกที่จบด้วยชนะ (mob, soul, boss, zoneEvent, frontierBreach) — วิญญาณขัดขืนต้องเห็นท่ายอมจำนนก่อนไปคำตัดสิน
2. **ขุนแผนตัวเล็กกว่าหนุมานมาก** — ตรวจ `src/battle-foe-size.js` / scale ของ `foe:boss-khunphaen-th` เทียบก่อน FA (main ed959bf0) · ถ้าขนาดเปลี่ยนเพราะ FA (bodyHeight 380 ใน record) แก้ให้ขนาดในสนามเท่าภาพยืนเดิม · ถ้าเล็กมาแต่เดิม จดไว้ ไม่แก้ (ถาม Claudy)
3. **ยมทัต heavy ค้างท่าหลังฟันราว 1.5 วินาที** ก่อนคืนยืน — หาว่าค้างเพราะอะไร (duration เฟรมท้าย / ตัวเล่นไม่กลับ idle / รอเทิร์น) · ถ้าเป็นตัวเล่นภาพ ให้กลับ idle หลังจบ mode ตามปกติ · ถ้าเป็น duration ใน record ห้ามแก้ภาพ แก้ได้แค่ durations ใน manifest พร้อมเหตุผล
4. **404 `img/crew-nira.webp`** ตอนเปิดศึกเควสต์ sqKan — หาที่เรียก แก้ให้ชี้ไฟล์ที่มีจริง (`crew-nira-profile` หรือ sprite ที่ถูกต้องตามบริบท)
5. เทสต์ครอบ 1–4 · ชุดเต็มผ่าน · หลักฐานในเกม 1440×900 ลง `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Toby/fa2c/` (เขียนให้เสร็จก่อนรายงาน)

## ข้อห้าม
ห้ามแก้ภาพ · ห้ามเปลี่ยนดาเมจ/สมดุล · ห้ามแตะฝ่ายเรา (ยกเว้นข้อ 4 ที่เป็น path ภาพ)

## เกณฑ์รับงาน (Dale รีวิว)
1. เห็นท่าล้ม/ยอมจำนนก่อนจอผลทุกชนิดศึก · 2. ขุนแผนขนาดถูก หรือมีคำอธิบาย · 3. ยมทัต heavy คืนท่าตามจังหวะ · 4. ไม่มี 404 · 5. เทสต์ผ่าน · รายงาน branch/commit/ไฟล์/ผลเทสต์/ภาพ
