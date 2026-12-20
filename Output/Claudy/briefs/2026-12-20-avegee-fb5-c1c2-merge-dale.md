# ใบงาน Dale: รีวิว + merge FB5 C1+C2 เข้า AVEGEE main

## บริบท
- Codex ทำต่อกันเป็นสาย (chain) — C2 ต่อจาก C1 · **merge commit `9f1a751bf750d1d018d584e5b546362cc92252c2`** (มี C1 `45c51897` อยู่ข้างใต้) เข้า main
  - worktree C2: `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/20261220T113540Z-98d7279a` (branch `codex/20261220T113540Z-98d7279a`)
  - worktree C1: `/Users/agapae/agapae-work/.codex-worktrees/20261220T110747Z-3bbab74b`
- **ห้ามลบ/แก้ worktree ทั้งสอง** — Codex กำลังทำ C3 ต่อบน worktree ซ้อนข้างใน (สายยังวิ่ง) · ห้าม rebase/แก้ประวัติ branch codex/*
- ใบงานต้นทาง: `Output/Claudy/briefs/2026-12-20-avegee-fb5-c1-story-text-talk-codex.md`, `...-c2-town-ui-build-codex.md` · กติกากลาง `...-fb5-common.md`
- หลักฐาน Codex: C1 `<wt C1>/output/Toby/2026-12-20-fb5/FB5-C1/NOTES.md` · C2 `<wt C2>/output/coordination/2026-12-20-fb5/FB5-C2/NOTES.md`
- Claudy ดูภาพแล้ว: ข้อความ C1 ตรงต้นฉบับ · กล่องคุยฉากกานต์ใช้ได้ · กรอบวางอาคารเล็กลงเหลือฐาน · ชายแดนไม่มีป้ายระลอก

## งาน
1. รีวิว diff `1e36862b..9f1a751b` (ความถูกต้อง, ไม่มีของนอกขอบเขต, cache id/IMAGE_REVISIONS ถูก, ไม่มี output/ หลุดเข้า git)
2. **ตรวจในเบราว์เซอร์จริง** (Codex เปิดเบราว์เซอร์ใน sandbox ไม่ได้ — หน้าโปรไฟล์มีแค่ HTML) บน branch นั้น: เปิดเกมด้วย server ชั่วคราวพอร์ตอื่น (ไม่ใช่ 8942) ถ่ายภาพ:
   - หน้าโปรไฟล์ยามา แท็บ "พลัง" ไทย + อังกฤษ: ยามาเต็มกรอบ · ไอคอนกระจกใหม่ + ลูกไฟใหม่ · บรรทัดบน = ชื่อพลัง · ไม่มีปุ่ม "จัดของและอุปกรณ์"
   - ชายแดนโซน 1 พร้อม HUD: ไม่มีปุ่ม + มุมขวาล่าง ไม่มี "ระลอก…" · ในเมืองมินิแมปและปุ่มยังอยู่
   - ฉาก `z1-kan-lamp` ในกล่องคุย 1 ภาพ
   - วางอาคาร 1 ภาพ (กรอบเหลืองขนาดฐาน)
   ถ้าพบปัญหาเล็ก (CSS/ข้อความ) แก้เองบน branch merge ของคุณ commit แยก · ปัญหาใหญ่ → FIX LIST ให้ Claudy ไม่ต้อง merge
3. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` บนผล merge fail 0 (ถ้าเครื่องหนักเพราะ Codex รันอยู่ ใช้ full.log ของ Codex บน commit เดียวกัน + เทสต์ fb5-c1/fb5-c2/เทสต์ที่แก้ แทน แล้วบอกในรายงาน)
4. merge เข้า main (merge commit) → push origin → ให้ 8942 เสิร์ฟ main ใหม่ (skill `avegee-preview`)
5. ภาพตรวจใส่ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/fb5/c1c2/` · รายงาน `Output/Dale/2026-12-20-fb5-c1c2-merge.md`

## เกณฑ์รับงาน
PASS = merge+push แล้ว เทสต์ fail 0 ภาพครบ 4 ข้อ · หรือ FIX LIST เรียงเลข
