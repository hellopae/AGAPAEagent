# Dale — AVEGEE: รีวิว + merge N3 (เมืองโซน 2) → push

**ผลสรุป: PASS** (ข้อสังเกต 1 ข้อเรื่องเทสต์ flaky ท้ายไฟล์)
วันที่ 4 ธ.ค. 2569 · repo `/Users/agapae/agapae-work/AVEGEE` · ใบงาน `Output/Claudy/briefs/2026-12-04-avegee-merge-n3.md`

## main ใหม่
- **`83677893e915f1be71b2ea7e5cc1c6c3f8eec768`** (merge `--no-ff` ของ `toby/n3` HEAD `8b00db19`; main เดิม `8219dcf1`)
- `https://hellopae.github.io/AVEGEE/version.json` → `{"build":"83677893","time":"2026-12-04T08:08:28.675Z"}` ตรง SHA ใหม่ (Actions "Deploy Pages" success 1m13s ไม่ต้อง rerun)
- ไฟล์ใหม่บนเว็บจริง `src/town-asia-n3.js?v=n3` ตอบ 200

## 1. รีวิว diff (ผ่าน)
- `town-asia-n3.js` ถูกใช้ผ่าน `TOWN_ZONE_LAYOUT.asia` เท่านั้น (stations/houses/props) — th/west/cyberhell ไม่โดน
- `slot-open.js` + `game.syncBlocks`: เปิดเฉพาะช่องของสถานีที่ไม่มีใน `G.stations` หรือยังเป็นนั่งร้าน (`st.build`) ทุกโซนเมือง; สถานีที่สร้างแล้ว (รวมเซฟเก่า) ไม่ถูกเปิด และ `setBlocks` รับ `openSig` เพื่อวางเส้นทางใหม่เมื่อช่องเปลี่ยน; สร้างเสร็จ → ปิด → โค้ดเดิม push-out ดันตัวออก (ทดสอบจริงด้านล่าง); โซนที่ไม่ใช่เมืองเรียก `setTownSlotOpen(null)`
- ตัดสี่เหลี่ยมม่วง (`scene.js`) แตะเฉพาะแผงปิด `!merchantAvailable` — ตอนพ่อค้ามาแล้วใช้ standee ด้านบนเหมือนเดิม ไม่กระทบ ป้ายชื่อยังอยู่
- cache id: `town-asia-n3.js?v=n3` และ `slot-open.js?v=n3` มีใน importmap ทั้งคู่; `town-layout.js` ทั้ง 2 key (`?v=k1d` และไม่มี) ต่อท้าย `-n3` เหมือนกัน; `walk.js`, `deva-map.js`, `scene.js`, `game.js` (3 key), `data.js` (2 key) bump แล้ว
- ไม่มี `console.*` / `debugger` / `window.__` ในโค้ด `src/` ที่เพิ่ม
- fps: ต้นไม้ 56 ต้นเป็น prop ธรรมดาชุดเดียวกับต้นไม้เดิม วาดผ่านลูปเดิมของ `town-scenery` (ไม่มีทางวาดพิเศษ) สุทธิเพิ่ม +46 prop (เพิ่ม 56, ตัดของเก่า 10) — วัดจริงใน Chromium headless โซน 2: ~18 fps / โซน 1: ~9.5 fps (headless ช้ากว่าเครื่องจริงมาก ใช้เทียบกันเองเท่านั้น; โซน 2 ไม่ตกกว่าโซน 1 ที่ไม่ถูกแตะ) — **ไม่ได้วัดเทียบ main ตรงๆ** (repo 19GB ไม่ checkout เพิ่ม)

## 2. เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` (1 รอบ บน merge)
- **tests 2820 · pass 2805 · fail 15** · 489 วินาที
- ข้อตก 14 ข้อ **ตรงรายชื่อ** `Output/Review/2026-12-03-n1/full-test-failures-14-final.txt` ครบทุกข้อ (B12, B3, BALANCE-2, FB2-v2, J4, L2, MAP-Z4, T3/14, after the farewell, hand-over 7, merchant buys pooled rice, registered owner floor, sim sanity, successful interrogation powers)
  - hand-over 7 ตกเรื่อง `worker-rig-assets / yama-pose-assets / yama-sword-rig-assets` ไม่มี importmap = ของเดิม ไม่ใช่ไฟล์ N3
- **ข้อที่ 15 (เกินรายชื่อ): `G6 zones 2-4` (tests/t3-one-body.test.mjs:114 "west: Kan is at the mirror tower, 173 away")** — ตกในรอบเต็ม (ใช้ 75 วินาที) แต่ **รันไฟล์ `t3-one-body.test.mjs` เดี่ยว 6/6 ผ่าน** (รวม G6 zones 2-4, 62 วินาที) → เป็นเทสต์ที่อิงเวลา/โหลดเครื่อง (concurrency 6) ไม่ใช่โค้ด N3 (ไม่แตะโซน west/Kan; Toby รัน 2806/14 ผ่านข้อนี้) ผมไม่นับเป็นข้อตกใหม่ แต่รายงานตามจริง — ถ้าคุณ Claudy ต้องการเข้มกว่านี้ให้รันเต็มซ้ำ 1 รอบ (~8 นาที)

## 3. ตรวจในเกมจริง (Chromium headless 1366x768, เซฟใหม่ in-memory, console error/404 = [] ทุกการรัน)
สคริปต์: `/private/tmp/claude-501/s/058479440300/scratchpad/n3check/run.py`, `run2.py` · ภาพ+JSON: `Output/Review/2026-12-04-n3/dale/`
| รายการ | ผล |
|---|---|
| เมืองโซน 2: เดินคีย์บอร์ดเข้าช่อง `lan` (ที่ขนอิฐ) ที่ยังไม่สร้าง จาก (3378,917) → (3220,860) | **ผ่าน** ถึงเป้า (ห่าง 5 หน่วย, 0.8 วิ) · จุดนั้นเดิมไม่ใช่พื้น (`townFloorAt` = false) |
| สร้างอาคารนั้น 1 หลังแล้วชน | **ผ่าน** ตัวละครที่ยืนในช่องถูกดันออกมาที่ (3220,924) พื้นเดินได้ · เดินเข้าใหม่ถูกกั้นที่ห่างเป้า 66 หน่วย |
| เข้าโรงอาหาร (สร้างแล้ว คลิกเมาส์ไปประตู) | **ผ่าน** ถึงประตู (1575,697 ห่าง 4) · ปุ่ม "E เข้าไป · โรงอาหาร" ขึ้น · กดแล้วหน้าต่างโรงอาหาร "พร้อมเสิร์ฟ 0/6" เปิด |
| คุยเทวดาทดสอบ (asia, ฉากหลังเคลียร์ไฟคุก) | **ผ่าน** เทวดาที่ (2070,1060) เห็นตัวเต็ม ไม่ถูกต้นไม้บัง · เดินไปยืนห่าง 32 · ปุ่ม "E ทดสอบฝีมือ" ขึ้น · กดแล้วหน้าต่าง "เทวดาทดสอบแห่งบูรพา คุโรฮะ…" เปิด |
| เมืองโซน 1: เดินคีย์บอร์ดเข้าช่อง `lan` ว่าง (3378,907 → 3228,852) | **ผ่าน** ถึงเป้า (ห่าง 8) · สร้างแล้วดันออกที่ (3228,916) · เดินเข้าใหม่ถูกกั้นห่าง 57 |

ข้อจำกัด: ทดสอบเดินด้วยคีย์บอร์ดตามที่ใบงานบอก (ไม่ได้เล่นจบหลายโซนต่อเนื่อง) · ทดสอบ 1 ช่องต่อโซน (`lan`) ไม่ได้ไล่ทุกช่อง (Toby มีวิดีโอ `mp6-walk-through-empty-plot-*.mp4`)

## 4. push + Pages
- `git fetch` ตรวจแล้ว origin/main = `8219dcf1` ไม่มีใครแทรก → `git push origin HEAD:main` (ไม่ force) สำเร็จ `8219dcf1..83677893`
- version.json ตรง SHA (ดูด้านบน)

## 5. ล้าง
- `git worktree remove .../.toby-worktrees/n3-zone2` ✔ · `git branch -d toby/n3` ✔ (was `8b00db19`) · `git push origin --delete toby/n3` ✔
- ไม่แตะ `n3-base`, `n3b` (`toby/n3b-merit`), worktree อื่น และ `.codex-worktrees/`
- หยุด static server ทดสอบ (พอร์ต 8877) แล้ว

## วิธีย้อนกลับ
`git revert -m 1 83677893` บน main แล้ว push (ไม่ใช้ force) — Pages จะ build ใหม่ราว 1-2 นาที · เซฟผู้เล่นไม่ถูกแก้ (การเปิดช่องเป็นแค่ grid เดินในหน่วยความจำ)

## ค้างให้คุณเป้ตัดสิน (จากรายงาน Toby ไม่ใช่งานนี้)
- บ้านห้าเหลี่ยม #9 / #5 ขยายใหญ่ตามกรอบฟ้า (k ≈ 1.8–2.1) — ถ้าไม่ตั้งใจ ปรับ `w` ใน `src/town-asia-n3.js`
- โรงอาหารขยับซ้าย 24 หน่วยจากกรอบ · วงแดง 2 จุดข้างขวา m3 ยังไม่แก้ · mask.png อยู่ที่ด่านบูรพา โซน 1→2 ยังไม่แก้
