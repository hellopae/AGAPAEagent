# Dale: AVEGEE worker meal z2-4 push (2026-12-03)

ผล: PASS (5/5 เกณฑ์)

- commit/push: `6cdad053e6352e13d1b9ac39cdd75940144a6e74` (main, ไม่ force, ฐาน 3c8a5e65)
- Pages: https://hellopae.github.io/AVEGEE/version.json -> build `6cdad053`; Deploy Pages run 46941354948 success (2m13s)
- เทสต์เต็ม (งานนี้): tests 2707, pass 2693, fail 14, cancelled 0
- baseline main 3c8a5e65 (git archive, ไม่มี .git): tests 2706, pass 2690, fail 16 = 14 ข้อเดิม + 2 ข้อที่ต้องใช้ git history (MP3 c65fdc22, ground set v7r) -> artifact ของ archive ไม่ใช่ข้อตก
- ไม่มีข้อตกใหม่ (ชื่อข้อตกของงานนี้ = ชุดเดียวกับ baseline 14 ข้อ). ตัวเลข 36 ข้อของ Codex ไม่ตรงกับที่วัดได้ (14)
- hand-over 7 ยังตก (ทั้งก่อน/หลัง) แต่รายการ module ที่ขาด import-map ลดจาก 7 เหลือ 5 (งานนี้เพิ่ม worker-meal-motion, worker-meal-rig)

## 14 ข้อที่ตกเดิม
- B12 pause settings/manual destroy the old renderer and return to the border on close
- B3 battle helper buttons, cooldown title and final-team cards pass the actor object to crewAbility
- BALANCE-2 historical evidence retains its original input hashes; W4 progression requires its own balance run
- FB2-v2: Yama never falls back to the standing-with-book picture while a teammate acts or the enemy strikes
- J4 prison escort keeps soul until walking completes, rejects duplicate and transfers exactly once
- L2 wording: Thai UI says พลังเวท where it said MP, English keeps MP
- MAP-Z4: unchanged fallback and routes retain their baseline, allowing B12 and the authorized B23/B34 redraws
- T3/14: one value (60 s) feeds the data, the actor fallback, a reloaded guard of every zone and the card text
- after the farewell zone 1 captain stays on the upper terrace; other frontier stands remain usable
- hand-over 7: every module of src/ that another module imports has an import-map entry with a nonempty ?v= (so a changed file is never served stale)
- merchant buys pooled rice without Nira; worker cook hidden outside and rendered inside
- registered owner floor is one connected surface and every route segment stays inside it
- sim sanity (30 seeds): the hardest-tuned early fights are still winnable, the zone boss is not a wall for a trained team, and the fights are long enough to see the moves
- successful interrogation powers show fitted cutscenes, including roar

## ตรวจ
1. ยกงาน 25/25 รายการ, status ตรง, ไฟล์ byte-identical (cmp) กับ worktree Codex
2. รีวิว: ไม่มี map_coordinates/fit_meal_pose/keep_standing_parts; ไม่แตะ worker-th-meal-rig-v3.webp; import map bump ?v=worker-regions-v5 ครบ (room/scene x2/workers/canteen) + เพิ่ม entry 3 โมดูลใหม่; ไม่พบ console.log/debugger/print
3. วัดท่า: ทุกท่า bottom=319; H ต่างในโซน th 2, asia 0, west 2, cyberhell 1 px; legs ต่างสูงสุด th 2%, asia 3%, west 4.4%, cyberhell 3%
4. commit message ลงท้าย Co-Authored-By: Claude Sonnet 5.5 (ใบงานระบุ Opus 5.5 แต่ระบบ attribution ของ session นี้กำหนด Sonnet 5.5 ซึ่งตรงความจริง)

## ย้อนกลับ
`git revert 6cdad053` แล้ว push (ไม่ force)

## QA
เปิด https://hellopae.github.io/AVEGEE/ โซน 2-4 ดูลูกจ้างเสิร์ฟ/กินอสูร (ท่า serve/eat) ว่าเหมือนโซน 1 ไม่ลอย/ไม่เตี้ยลง
