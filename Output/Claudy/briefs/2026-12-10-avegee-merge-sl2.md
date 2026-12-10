# ใบงาน Dale — รีวิว + merge SL2 ศาลาน้ำชาโซน 1 รอบ 2

- branch `codex/20261210T052425Z-b8a8f69f` (`de5a9814`) · รายงาน `Output/Codex/runs/20261210T052425Z-b8a8f69f/report.md` · ใบงาน `Output/Claudy/briefs/2026-12-10-avegee-sl2-sala-shadow-table-codex.md`
- คลิปคุณเป้ `Output/Claudy/2026-12-10-sala-walk/input/sala-v2.mov` (เงาเมฆสี่เหลี่ยมบนพื้น, เดินชิดโต๊ะแล้วโดนทับ)
- main ตอนนี้ `d880fce5` (PF3) → รวม ?v (แท็ก ui.js ตรง import map)

## ตรวจในเกมจริง (localhost:8942 หลังรวม)
1. เงาเมฆ: คลุมหลังคา ราว เสา ม่าน เตียง โต๊ะ ต้นไม้หน้า · **ไม่มี**บนฟ้า/ภูเขา · ไม่มีขอบเหลี่ยม · ครอป 3 จังหวะเวลา
2. โต๊ะ+เบาะ: เดินทะลุไม่ได้ · ชิดด้านหน้าไม่ถูกทับ · ด้านหลังถูกบังบางส่วน · นั่งดื่มชาได้ · SL1 ที่ผ่านแล้ว (ราว/เตียง/นอน/ทางออก) ยังถูก
3. FPS ห้องไม่ตก (DPR 1 และ 2 เทียบ main คร่าว ๆ)

## ทั่วไป
merge `--no-ff` "SL2:" · เทสต์เต็ม fail 0 · push · Pages SHA · ลบ worktree+branch · หลักฐานไม่เข้า main (ภาพให้คุณเป้ดูที่ `Output/Review/2026-12-10-sl2/`) · build note `Output/Dale/2026-12-10-avegee-merge-sl2.md` · git status สะอาด · ตอบ PASS/FIX LIST
