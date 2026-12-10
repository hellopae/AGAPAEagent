# AVEGEE · SL1 ศาลาน้ำชาโซน 1 — merge แล้ว PASS

Live: https://hellopae.github.io/AVEGEE/ · main ใหม่ `b607b78e` (จาก `efa0a51b`) · Pages `version.json` = `b607b78e` (Deploy Pages success)
repo: `/Users/agapae/agapae-work/AVEGEE` · branch Codex `20261210T033700Z-38e97080` (`895aee9a`)

## ที่ทำ
- merge `--no-ff` "SL1:" · conflict เดียวคือแท็ก `?v` ของ ui.js ใน index.html (B9 กับ SL1 ต่อท้ายคนละคำ) -> รวมเป็น `...-r2-b9-sl1-20261210-fn1-t1-handbook` (import map กับแท็ก script ตรงกัน)
- เนื้อหา: walk polygon ใหม่ 38 จุด (`src/tea-recovery.js`), ชั้นหน้า `th-tea-front-v2.webp` (ราว เสา กระถาง) + `th-tea-table-v2.webp` (โต๊ะ+เบาะ เรียงตามเท้า y=.512), `room.js` (FRONT_CACHE, y-sort โต๊ะ, ตอนนั่งเบาะวาดทับโต๊ะ, ต้นไม้ไม่จางเมื่อยามาซ้อนในห้องนี้), สคริปต์ `scripts/room-markup-extract.py` + README, เทสต์ใหม่ `sl1-tea-room.test.mjs` และแก้ 2 เทสต์เดิมให้รับ cache key ใหม่
- หลักฐานภาพไม่เข้า main (diff main มีแต่ไฟล์โค้ด/ภาพเกม/เทสต์) · ลบ worktree + branch (local + remote) แล้ว

## ตรวจ
- เทสต์เต็มหลัง merge (รันเอง): **2904 pass, fail 0** (2901 เดิม + 3 SL1)
- ในเกมจริง (localhost:8942 จาก clone หลังรวม **และ** Pages จริง): สคริปต์ `Output/Review/2026-12-10-sl1/check-game.py` ผ่านทั้งสองที่
  - หลังโต๊ะ (v .49) ถูกบังมิด · หน้าโต๊ะ (v .557) ไม่ถูกบัง
  - เดินลงราวหน้า หยุดที่ฐานราว (v ~.717) กดซ้ำไม่ทะลุ · เดินขึ้นเตียง หยุดที่ขอบเตียง (v ~.523) `nearBed` จริง
  - นั่งดื่มชา/ลุก, นอนพัก/ตื่น, ออกทางบันไดหน้า (dialog ปิด) ได้
  - คลิก 6 จุดนอกพื้นที่ (ซ้ายนอก ขวานอก หลังราวหลัง ฯลฯ) ตัวละครไปจบในพื้นที่เดินเสมอ (point-in-polygon)
  - ไม่มี pageerror, ไฟล์ front/table v2 โหลด 200
- overlay เทียบภาพคุณเป้ 2 ใบ (ของ Codex ที่ตรวจตาแล้ว): ขอบเดินตรงส่วนสว่าง, ชั้นหน้าตรงส่วนแดง (ราวซ้าย/ขวา เสา กระถาง โต๊ะ) ต้นไม้ซ้ายล่างยังใช้สไปรต์เกม
- เทสต์ซ้ำสคริปต์: `room-markup-extract.py ... --reference <ภาพเกมก่อนทาสี>` ให้ front/table webp ตรงไบต์กับที่ commit (ไม่ใส่ --reference จะได้ผลต่าง) · `walk.json` ที่สคริปต์พ่นเป็นร่างหยาบ (ลำดับจุดไม่เรียบ) ต้องปรับมือก่อนใส่ `room.walk` ตามที่ README บอก — ใช้ซ้ำกับอาคารอื่นได้แต่ต้องมีขั้นปรับ polygon

## ข้อสังเกต
- ตอนยามายืนหลังโต๊ะ ถูกบังมิดทั้งตัว (โต๊ะสูงพอ) — ตรงกับเจตนา
- ปุ่มไม่ได้ทดสอบมือถือ (งานนี้เป็น canvas ห้อง ยึดจอคอมตามที่คุณเป้ว่า Steam ก่อน)

## วิธีทวนผล (QA/คุณเป้)
เปิด https://hellopae.github.io/AVEGEE/ (กด Ctrl/Cmd+Shift+R เพื่อล้าง cache) -> โซน 1 เข้าศาลาน้ำชา -> เดินชนราวหน้า/เตียง ต้องหยุดที่ฐาน · ยืนหลังโต๊ะต้องถูกบัง หน้าโต๊ะไม่ถูกบัง · นั่ง/นอน/ออกบันได
ภาพให้ดู: `Output/Review/2026-12-10-sl1/` (game-table-behind/front, rail-stop, bed-stop, sitting, sleeping, stair-arrow, overlay-walk/front-vs-owner)

## ย้อนกลับ
`cd /Users/agapae/agapae-work/AVEGEE && git revert -m 1 b607b78e && git push origin main` · ถ้าต้องการ branch คืน: `git branch codex/20261210T033700Z-38e97080 895aee9a`
