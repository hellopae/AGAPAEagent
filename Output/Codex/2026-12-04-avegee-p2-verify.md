# AVEGEE · ตรวจ P2 หลัง merge · 4 ธ.ค. 2569

**ผลตรวจใช้งานผ่าน พบจุดแก้เพิ่มในทางสำรองของ GPU worker**  
ตรวจ merge `d196fa1f` เทียบฐาน `0b20bb5b` และรันชุดเต็มจาก main `d30a28cb` ซึ่งต่างจาก Pages `f2d49ad3` เฉพาะโน้ตในใบส่งงาน รอบตรวจนี้ข้ามการ merge และ push P2 ตามที่สั่ง

## รีวิว diff

- URL `src/gpu-hold-worker.js?v=p2b` ตอบ **200** ด้วย `application/javascript; charset=utf-8` บน Pages ไฟล์ตรงกับ Git และ Chromium ขอ URL นี้ระหว่างเล่นจริง มีภาพสำรองแบบ blob หลังพื้นวาดแล้ว
- ถ้าเบราว์เซอร์ขาด Worker, OffscreenCanvas หรือ createImageBitmap มีทางสำรองวาดบน main thread พบกรณีที่ worker ส่ง error ตอน encode แล้ว P2 ยังไม่มี snapshot สำรอง ทดสอบจำลองซ้ำแล้วได้ `0` snapshot บน build เดิม แพตช์ `a13ee1b3` ให้ใช้ทางสำรองทันที ผ่านเทสต์ P2 และเทสต์กู้ภาพ 26/26 บน branch รีวิว
- โหลด chunk ใช้เพดาน 60 วินาที จากนั้น decode และ bake ใช้ 120 วินาที เมื่อหมดเวลา loader คืนช่องโหลดและลองใหม่พร้อม backoff เทสต์ยืนยันว่าผล decode เก่าเขียนทับ chunk รุ่นใหม่ไม่ได้ ระหว่างกู้ GPU ยังเก็บภาพพื้น preview
- ตรวจแผนที่ import ทั้งสองชื่อที่มี alias และ URL ของ entry module โดยตรงแล้ว ค่าเวอร์ชันสอดคล้องกัน ไม่มี `console.log` ทดลองเพิ่ม มี `console.warn` ของการกู้ GPU ตามใบงาน `high.mapDprCap` อยู่ที่ 2

## ผลเทสต์

`node --test --test-concurrency=6 tests/*.test.mjs` ได้ **2848 เทสต์ ผ่าน 2834 ตก 14** ตรงกับชื่อ 14 ข้อเดิม รวมกรณีชื่อ sim sanity ที่ไฟล์ฐานตัดท้าย `G6 zones 2-4` ผ่าน รอบเทสต์ P2, GPU hold, cache audit และ terrain recovery ที่รันแยกผ่าน **25/25**  
[สรุปผลพร้อมชื่อที่ตก](../Review/2026-12-04-p2/codex-verification/test-results.txt) · [ฐาน 14 ข้อ](../Review/2026-12-03-n1/full-test-failures-14-final.txt)

## เปิดเกมบนเครื่องและเว็บจริง

ทดสอบ Chromium 153 โปรไฟล์ว่าง viewport 1600×900 device DPR 2 ทั้งสองรอบ เริ่มเซฟใหม่และเปิดบทนำทั้ง 5 หน้า วิดีโอเปิดเรื่องเริ่มเล่นได้ด้วย `preload="none"` แล้วเข้าเมืองสุวรรณภูมิ ได้พื้นโหมด detail และภาพพื้นต่อเนื่องในหน้าที่ตรวจ

| รายการ | GitHub Pages | Localhost |
| --- | --- | --- |
| เมืองโซน 1 | [ภาพ](../Review/2026-12-04-p2/codex-verification/pages-final.jpg) | [ภาพ](../Review/2026-12-04-p2/codex-verification/local-verified.jpg) |
| ศาลา | [ภาพ](../Review/2026-12-04-p2/codex-verification/pages-final-sala.jpg) | [ภาพ](../Review/2026-12-04-p2/codex-verification/local-verified-sala.jpg) |
| สวรรค์ | [ภาพ](../Review/2026-12-04-p2/codex-verification/pages-final-sawan.jpg) | [ภาพ](../Review/2026-12-04-p2/codex-verification/local-verified-sawan.jpg) |
| หอกระจก | [ภาพ](../Review/2026-12-04-p2/codex-verification/pages-final-krajok.jpg) | [ภาพ](../Review/2026-12-04-p2/codex-verification/local-verified-krajok.jpg) |
| ฉากต่อสู้และเพลง | [ภาพ](../Review/2026-12-04-p2/codex-verification/pages-final-battle.jpg) | [ภาพ](../Review/2026-12-04-p2/codex-verification/local-verified-battle.jpg) |

ย้ายยามาไปจุดสถานีในหน่วยความจำเพื่อให้ตรวจได้ครบ ใช้ศาลาที่มีอยู่แล้วและสร้างสวรรค์กับหอกระจกใน fixture ของเซฟทดสอบ เรียกศัตรูเร่ร่อนจากระบบเกมแล้วเริ่มศึกผ่านปุ่มโจมตี ยืนยันว่าไฟล์ `bgm-battle.mp3` เล่นต่อเนื่อง มีระดับเสียง 0.22 ทั้งสองฝั่ง ฝั่ง localhost เทียบ SHA-256 ของเสียงที่เล่นกับไฟล์เกมแล้วตรงกัน

จับ HTTP 4xx/5xx, page error และ console error ได้ **0** ทั้งสองรอบ มีคำเตือนประสิทธิภาพ Canvas2D/WebGL และข้อความการกู้ GPU ที่จงใจจำลอง บน localhost ส่งเหตุการณ์ `contextlost` และ `contextrestored` ให้ canvas ภาพสำรองปรากฏและหายเมื่อพื้นคมกลับมา การจำลองนี้ใช้เหตุการณ์ของเบราว์เซอร์ในชุดทดสอบ  
[ภาพขณะกู้ GPU](../Review/2026-12-04-p2/codex-verification/local-verified-recovery.jpg) · [ผลดิบ Pages](../Review/2026-12-04-p2/codex-verification/pages-final.json) · [ผลดิบ localhost](../Review/2026-12-04-p2/codex-verification/local-verified.json)

## ล้างงานเก่าและเทียบ DPR

พอร์ต 8941 และ 8942 ไม่มี process ฟังอยู่ ตรวจแล้วว่า worktree `p2-load` และ `p2-base` สะอาด และปลาย branch `toby/p2-load` อยู่ในประวัติ main หลังคุณเป้ยืนยัน ลบ worktree ทั้งสองและ branch `toby/p2-load` ทั้ง local และ GitHub แล้ว ตรวจยืนยันว่า worktree `p2` และ `p3` ยังอยู่

ภาพเทียบและตาราง FPS อยู่ใน [โฟลเดอร์ dpr-compare](../Review/2026-12-04-p2/dpr-compare/) ผลรอบนี้ใช้ URL query โดยคงค่าเกมเดิม
