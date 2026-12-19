# ใบงาน Dale — รีวิว + merge TK2 (รูปตอนคุยทับ HUD) · 19 ธ.ค. 2569

- branch `toby/tk2-over-hud` (0a559140 → f5a7fc87) จาก main 87e56946 · worktree `/Users/agapae/agapae-work/AVEGEE-tk2`
- ใบงานเดิม `briefs/2026-12-19-avegee-tk2-talk-over-hud-toby.md` · หลักฐาน `Output/Review/talk-portrait/tk2/` (Claudy ดูแล้ว ผ่าน)
- สิ่งที่ทำ: ตอนเปิดกล่องคุย ใส่ `inert` + หรี่ (brightness .45 saturate .6) ให้ `#team-hud` `.hud-bottom-left` `.map-controls` `#town-action` `.fabs` · คืนค่าใน `destroy()` · bump `?v=` talk-box tk2 · เทสต์ใหม่ `tests/tk2-talk-over-hud.test.mjs`

## งาน
1. รีวิว: inert ถูกคืนทุกทางปิด (Esc / เดินห่าง / dialog เปิด / timeout 30 วิ / เปลี่ยนฉาก) — ห้ามมีทางที่ HUD ค้าง inert · element ที่ไม่มีในหน้า ต้องไม่ error · ไม่กระทบคีย์ E/Enter/Space ของกล่องคุย
2. merge main · `node --test tests/*.test.mjs` เขียว · push · ไม่ deploy · 8942 เสิร์ฟ main ล่าสุด
3. ลบ worktree `/Users/agapae/agapae-work/AVEGEE-tk2` หลัง merge ได้ (โค้ดล้วน ไม่มีภาพดิบ)

## เกณฑ์รับงาน
PASS/FIX LIST (ข้อเล็กแก้เองได้) · commit main · ผลเทสต์
