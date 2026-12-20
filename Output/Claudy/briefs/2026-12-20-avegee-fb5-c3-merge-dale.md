# ใบงาน Dale: รีวิว + merge FB5 C3 (ฉากต่อสู้) เข้า AVEGEE main

## บริบท
- main ตอนนี้ = `ecd48835` (C1+C2 merge แล้วโดย Dale) · C3 ต่อจาก C2 ในสาย
- **merge commit `c09279c4dcd767b8fea077f2eba365aeaf8d212c`** · worktree `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/.codex-worktrees/20261220T122411Z-820542e6` (branch `codex/20261220T122411Z-820542e6`)
- **ห้ามลบ/แก้ worktree ใดๆ** — Codex กำลังทำ C4 บน worktree ซ้อนข้างใน · ห้าม rebase branch codex/*
- ใบงานต้นทาง `Output/Claudy/briefs/2026-12-20-avegee-fb5-c3-battle-bar-bell-yomathat-codex.md` · กติกากลาง `...-fb5-common.md`
- หลักฐาน Codex: `<wt>/output/coordination/2026-12-20-fb5/FB5-C3/NOTES.md` + 17 ภาพ · full test 3460/0 (`tests-full.log`)
- Claudy ดูภาพแล้วผ่าน: ข้อความศึกไม่มีแถบดำ · แสงทองคุ้มกาย (โดม + ไอคอนโล่เหนือหัว + หาย) · EV15 ยามาพุ่งชนไฟ ยมทัต 373→29 แล้วหน้า 4–5 · รางวัล 160/60/ปลดพุ่งชนเพลิง

## งาน
1. รีวิว diff `ecd48835..c09279c4` (เฉพาะส่วน C3: `src/lamp.css`, `game.js`, `combat-skills.js`, `ui.js`, `index.html`, `tests/fb5-c3.test.mjs`) — ความถูกต้อง, ไม่มีของนอกขอบเขต, cache id ถูก, ไม่มี output/ หลุดเข้า git · ระวังจุดเสี่ยง: กัน HP บอสขั้นต่ำ 2 ระหว่างลำดับ EV15 ต้องไม่รั่วไปศึกอื่น · โล่ `protection` ไม่กระทบท่ายมทัต `guardTeam`
2. ตรวจในเบราว์เซอร์จริงพอร์ตชั่วคราว (ไม่ใช่ 8942) — ถ่าย 3 ภาพ: ข้อความบนศึก 1 ภาพ · ไอคอนโล่ระหว่างแสงทองคุ้มกายมีผล 1 ภาพ · EV15 ยามาพุ่งชน 1 ภาพ (ใช้ทางลัดรีวิวที่ Codex ใช้ใน NOTES.md ได้)
   ปัญหาเล็กแก้เอง commit แยก · ปัญหาใหญ่ → FIX LIST ไม่ merge
3. เทสต์: full.log ของ Codex บน commit เดียวกัน + เทสต์ fb5-c3 และไฟล์ที่เกี่ยว (combat/battle/kumanthong/yomathat/cb1-cache-bump) บนผล merge fail 0
4. merge เข้า main (merge commit) → push → 8942 เสิร์ฟ main ใหม่ (skill `avegee-preview`)
5. ภาพ `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Review/fb5/c3/` · รายงาน `Output/Dale/2026-12-20-fb5-c3-merge.md` (มีวิธีย้อนกลับ)

## เกณฑ์รับงาน
PASS = merge+push แล้ว เทสต์ fail 0 ภาพครบ 3 · หรือ FIX LIST เรียงเลข
