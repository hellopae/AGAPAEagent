# AVEGEE · SL2 ศาลาน้ำชาโซน 1 รอบ 2 — merge แล้ว PASS

Live: https://hellopae.github.io/AVEGEE/ · main ใหม่ `972cc2cd` (จาก `d880fce5`) · Pages `version.json` = `972cc2cd` (Deploy Pages success)
repo: `/Users/agapae/agapae-work/AVEGEE` · branch Codex `20261210T052425Z-b8a8f69f` (`de5a9814`)

## ที่ทำ
- merge `--no-ff` "SL2:" · conflict เดียวคือแท็ก `?v` ของ ui.js ใน index.html (import map + script tag) เพราะ main ขยับด้วย PF3 r2 -> ใช้แท็ก main + `-sl2` (`...-b9-sl1-sl2-20261210-...-handbook-pf3-r2`) สองที่ตรงกัน
- เนื้อหา: mask อาคาร (`TH_TEA_CLOUD` วงนอก + วงในเป็นช่องมองระหว่างม่าน/โคม/กระถาง, even-odd) สำหรับเงาเมฆใน `room-fx.js`/`room-open-areas.js` · `drawShadow` ฉายเงาเดียวกันลงชั้นหน้า (ราว/เสา/โต๊ะ/ต้นไม้) · walk polygon รองรับ `holes` (`room.js`) + รูตามฐานโต๊ะ+เบาะ (`tea-recovery.js`) · `room-markup-extract.py --walk-holes` + README · เทสต์ใหม่ใน `fb3-t10-room-fx`, `sl1-tea-room`
- diff main = 10 ไฟล์โค้ด/เทสต์ ไม่มีหลักฐานภาพเข้า main · ลบ worktree + branch (local + remote) แล้ว

## ตรวจ
- เทสต์เต็มหลัง merge (รันเอง): `node --test --test-concurrency=6 tests/*.test.mjs` -> **2911 pass, fail 0, cancelled 0** (2904 + 7 ใหม่)
- ในเกมจริง (localhost จาก clone หลังรวม **และ** Pages จริง) สคริปต์ `Output/Review/2026-12-10-sl2/check-game.py` (live: `check-game-live.py`) ผ่านทั้งสองที่
  - เดินอ้อมไปหลังโต๊ะ (v .387) ได้ · ถูกบังบางส่วน (ดู `table-behind.webp`) · กดข้ามโต๊ะจากหลังไปหน้า = หยุดหลังโต๊ะ (ทะลุไม่ได้)
  - หน้าโต๊ะชิดสุด v .517 ไม่ถูกทับ (`table-front`, `table-blocked-front`) กดเดินชนซ้ำพิกัดเท่าเดิม · ชนจากซ้ายก็หยุด (`table-blocked-left`)
  - นั่งดื่มชา/ลุก ได้ (`sitting`) · SL1 ยังถูก: หยุดที่ฐานราวหน้า v .716, ขอบเตียง v .523 `nearBed`, นอน/ตื่น, ออกทางบันไดหน้า dialog ปิด · ไม่มี pageerror ไม่มี 4xx
- เงาเมฆ: วัดอัตราความสว่างเปิด/ปิดสภาพอากาศเฟรมเดียวกัน 3 จังหวะ (`cloud-ratio.py`, ภาพ `cloud-t0..2.webp`, แผนที่เงา `ratio-t*.webp`)
  - ฟ้า/ภูเขา (ซ้ายบน): **1.000 ทุกจังหวะ** (ไม่มีเงา) · main เดิมหลังคา/ราว/เตียง/ต้นไม้ = 1.000 (ไม่มีเงา) ตอนนี้ลงมาที่ 0.5-0.9 ตามเมฆที่ผ่าน · พื้นความเข้มเท่าเดิม (main 0.55-0.64, SL2 0.47-0.61 ต่างจังหวะเมฆ) · แผนที่เงาเป็นก้อนนุ่ม ไม่เห็นขอบเหลี่ยม · ซ้ำบน Pages จริง ผลเหมือนกัน
- FPS ห้อง (`fps.py` ความถี่ rAF 6 วินาที, สลับ main/SL2 2 รอบ, Chromium headed GPU จริง 1600x1000): **DPR 1 และ 2 ทั้งคู่ 60 FPS ทั้ง main และ SL2** (p90 17.4 ms)
  - หมายเหตุ: ใน headless + swiftshader (CPU) SL2 ช้ากว่า main ชัด (DPR1 30 vs 30-60, DPR2 10-12 vs 30) เพราะ `drawShadow` ของสไปรต์เคลื่อนไหว/ต้นไม้วาด canvas ซ้ำทุกเฟรม — ไม่ใช่เครื่องจริง แต่ถ้าเครื่องคุณเป้ไม่มี GPU/เปิดฮาร์ดแวร์เร่งปิด อาจรู้สึกหน่วงในห้องนี้ (ห้องอื่นที่มีเงาเมฆใช้ `cloud` เดิม ไม่เปลี่ยน)
- ไม่ได้ทดสอบมือถือ (canvas ห้อง ยึดจอคอมตามที่คุณเป้ว่า Steam ก่อน)

## วิธีทวนผล (QA/คุณเป้)
เปิด https://hellopae.github.io/AVEGEE/ (Cmd+Shift+R) -> โซน 1 เข้าศาลาน้ำชา -> (1) รอเมฆผ่าน: เงานุ่มต้องคลุมหลังคา ราว เตียง โต๊ะ ต้นไม้ด้านหน้า แต่ไม่คลุมฟ้า/ภูเขา (2) เดินชนโต๊ะจากหน้า/ซ้าย = หยุดที่ฐาน ไม่ซ้อน (3) เดินอ้อมขวาไปหลังโต๊ะ = ถูกบังบางส่วน (ช่องหลังโต๊ะแคบมาก) (4) กด "นั่งดื่มน้ำชา" ได้ (5) ราว/เตียง/ออกบันไดยังทำงาน
ภาพให้ดู: `Output/Review/2026-12-10-sl2/` (local) และ `.../live/` (Pages จริง)

## ย้อนกลับ
`cd /Users/agapae/agapae-work/AVEGEE && git revert -m 1 972cc2cd && git push origin main` · ถ้าต้องการ branch คืน: `git branch codex/20261210T052425Z-b8a8f69f de5a9814`
