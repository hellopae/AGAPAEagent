# PLAN — AVEGEE Trailer V6 (comment คุณเป้ต่อ V5, 14 ธ.ค. 2569 ~18:30)

ต้นฉบับ: `owner-comments.md` · ภาพ `/Users/agapae/Desktop/Trailers2/0–19.png` · โหมด `both`
ฐาน: AVEGEE main `017fe307` (TV5 รวมแล้ว)

| ลำดับ | ผู้ทำ | ใบงาน | รหัส | สถานะ |
|---|---|---|---|---|
| P | Codex (astra/high) | `briefs/2026-12-14-avegee-tv6-p-positions.md` | V6-1..4 | ✅ merge main `4b40caa3` (Claudy ตรวจภาพ+diff, เทสต์ 3131/0) |
| V | Toby (Claude รุ่นปกติ — Fable ต้องใช้เครดิตเพิ่ม จึงเปลี่ยน) — คุณเป้ขอให้ Claude ทำ effect | `briefs/2026-12-14-avegee-tv6-v-ult-vfx.md` | V6-5 | fix1 (ยามาคลื่นดาบ/หงอคงส้ม/ริวจิน×2) เสร็จ 47ad7199 เทสต์ 3209/0 · รอคุณเป้ดู `Output/Review/2026-12-14-avegee-tv6-vfx/fix1/` ก่อน merge · branch `toby/tv6-vfx` dd28a127 · เวลาเฟรมยังวัดไม่ได้ (เครื่องไม่มี GPU) · ยังไม่รันเทสต์เต็มชุดหลังแก้ t1c |
| P1b | Codex | `briefs/2026-12-14-avegee-tv6-p1b-pot-rim.md` (คุณเป้: วิญญาณยังทับขอบหน้ากระทะ) | V6-1 | ✅ merge main `b9cea7eb` |
| ตรวจ | Claudy ดูหลักฐานทุกแผ่น → Dale รีวิว+merge P และ V เข้า main | — | — | รอ |
| R | Codex ถ่าย/ตัดต่อ trailer V6 ใช้สคริปต์ V5 (`…/.codex-worktrees/…/20261214T073753Z-21acb2b4/output/trailer-v5/`) ถ่ายใหม่: ช็อตกระทะ 00:38–00:46, นัวร์, กวนอู, ม้าไม้ และทุกช็อตท่าไม้ตาย | เขียนใบงานหลัง merge | V6-6 | รอ |

P กับ V ทำคู่ขนาน (Claude 1 + Codex 1) แยกไฟล์กันชัดในใบงาน

## อัปเดต 14 ธ.ค. ~21:30
- TV6-V merge main `55b19b9f` (คุณเป้ผ่าน + fix1 ยามา/หงอคง/ริวจิน + fix2 ลำแสงน้ำริวจิน) · เทสต์เต็มชุด 3214/0 · push แล้ว
- คุณเป้: ริวจินยืนนิ่ง → ใช้ชุดท่าโจมตีบอสที่มีอยู่ → คิว Codex `Output/Codex/runs/queue-1214-tv6.sh` (log `queue-1214-tv6.log`): **W** `briefs/2026-12-14-avegee-tv6-w-summon-anim.md` → **R** ถ่าย Trailer V6 (ต่อบน worktree W)
- งานถัดไป (หลัง V6): วาดท่าโจมตี/บาดเจ็บ/ล้ม ให้ตัวที่ยังไม่มี — memory `avegee-next-missing-poses`
- 21:27 W เสร็จ (ริวจิน/จอร์มุนกันด์/ลูแปง/ธอร์/ลูซิเฟอร์ ขยับท่าโจมตี, Claudy ตรวจภาพผ่าน) · R หยุดที่ V6-2: นัวร์ยืนขวาของเซเวอรินหลังการ์ด (จุด walkToCentre) → คิวต่อ **P2** `briefs/2026-12-14-avegee-tv6-p2-centre-spot.md` → **R2** `briefs/2026-12-14-avegee-tv6-r2-trailer.md`
- 22:04 P2 (จุดเดินมากลางอยู่ซ้ายศัตรู, ระยะต่ำสุดนัวร์ +9 px ทุกเฟรม, เทสต์ 3226/0) + R2 Trailer V6 เสร็จ · merge main `50467820` push แล้ว · ส่ง `Output/Review/2026-12-14-avegee-trailer-v6/` ให้คุณเป้ตรวจ
- 22:47 คุณเป้: หงอคงใน trailer ไม่ตรง wukong.mp4 → R3 (ร่างแยกถูกตัดเพราะ scratch canvas ไม่ขยายความสูง + แผ่นท่าไม่ถูกรอก่อนท่าแรก) แก้ในเกม + ตัดใหม่เป็น **V6b** · merge main `f53aad88` · ส่ง `Output/Review/2026-12-14-avegee-trailer-v6/V6b/`
