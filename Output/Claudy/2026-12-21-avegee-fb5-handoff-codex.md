# HANDOFF Claude → Codex: AVEGEE FB5 (สถานะ 21 ธ.ค. 2569 01:45)

> คุณเป้สั่ง: ถ้า Claude weekly ใกล้หมด ให้ Codex ทำต่อจากเอกสารนี้ · Claude อัปเดตไฟล์นี้ทุกครั้งที่งานขยับ
> แผนเต็ม + log: `Output/Claudy/2026-12-20-avegee-fb5/PLAN.md` · คำคุณเป้ตรงตัว: `Output/Claudy/2026-12-20-avegee-fb5/owner-comments.md` · ใบงาน: `Output/Claudy/briefs/2026-12-2*-avegee-fb5-*.md`

## สถานะ main
- AVEGEE main = `c2cef46a` (+ FB6 M1: VC1 D4 D1 D2 D3, 3634/0) · ก่อนหน้า `397483f6` (+ A4 + VO2 merge3 Dale 3561/0) · ก่อนหน้า `45dfc7e1` (C1–C8, W1, W2, S1, K1, B1 merge ครบแล้ว · Dale เทสต์เต็ม 3552/0 · รายงาน Output/Dale/2026-12-21-fb5-merge2.md) · 8942 เสิร์ฟ main

## ~~ค้าง 1~~ เสร็จ: merge แล้ว (b83f2afd + 45dfc7e1) — ตารางด้านล่างเก็บไว้อ้างอิง (เป็นสายตรง — commit สุดท้ายมีทุกงานข้างใต้)
| ลำดับ | งาน | commit | ใบงาน |
|---|---|---|---|
| C4 | แสงกระจกวิเศษ | 4c7ddaaa | c4-krajok-mirror-light |
| C5 | ขอบขาวศัตรู | 071acbe5 | c5-enemy-white-fringe |
| C6 | วาดคัตซีนใหม่ EV2/EV16 | 6c4e3b7d | c6-cutscene-redraw |
| C7 | walk mask ดงต้นงิ้ว | 2acec61b | c7-ngiw-walk |
| C8 | audit ท่าเดิน (→ walk-audit.md) | f4707eff | c8-walk-anim-audit |
| W1 | ดาบฟ้าฟื้น | 16437248 | w1-fafuen-weapon |
| W2 | ดาบเงาลวง + แสงพิทักษ์ | 7d82ffd3 | w2-loki-lumen-swords |
| S1 | ของที่ระลึก 7 ชิ้น + ขาย + **แท็บในกระเป๋า** (ไม่ใช่ชั้นวางศาลาน้ำชา) | 4e3a3e11 | s1-souvenirs |
| K1 | คดีโอโรจิ + ดาบคุซานางิ | 7cf771f1 | k1-orochi-kusanagi |
- worktree สุดท้าย (มีครบ): `/Users/agapae/agapae-work/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/.codex-worktrees/20261220T154534Z-500856c0`
- หลักฐานแต่ละงาน: `<worktree ของงานนั้น>/output/coordination/2026-12-20-fb5/FB5-<รหัส>/NOTES.md` (worktree แต่ละงานดูใน `Output/Codex/runs/queue-1220-fb5*.log`)
- ⚠️ S1 (18 นาที) / K1 (36 นาที) เร็วผิดปกติ — K1 ต้องมีภาพใหม่ ~30 ไฟล์ · ตรวจว่าภาพเป็นงานวาดจริงไม่ใช่ placeholder (สี placeholder ดู skill owner-feedback-intake) ก่อน merge
- **วิธี merge**: ตรวจหลักฐานทีละงาน → merge เป็นช่วง (เช่น C4–C8, W1–W2, S1, K1) ด้วย merge commit ของ commit ท้ายช่วง · เทสต์เต็ม `node --test --test-concurrency=6 tests/*.test.mjs` fail 0 · ตรวจเบราว์เซอร์พอร์ตชั่วคราว (ไม่ใช่ 8942) · ห้ามลบ worktree จนคุณเป้ดูในเกม

## ค้าง 2: Toby B1 — เสร็จแล้ว (toby/fb5-b1 d8a14918+47cbe756 · 3470/0) · Dale กำลัง merge รวมกับสาย Codex ตามใบงาน briefs/2026-12-21-avegee-fb5-merge2-dale.md (ถ้า Claude หมดกลางทาง Codex ทำใบงานนั้นต่อ · รายงาน Output/Dale/2026-12-21-fb5-merge2.md)
- ใบงาน `briefs/2026-12-20-avegee-fb5-b1-battle-voice-anim-toby.md` · branch `toby/fb5-b1` (ยังไม่ merge)
- BV1a เสียงฟัน/โดนตีได้ยินน้อย · BV1b "ประสานพิพากษา" (ไฟล์คุณเป้ `Output/Claudy/2026-12-17-avegee-battle-fb/input/vo1/ประสานพิพากษา.m4a`) · BV2 anim ลูกไฟท่าไม้ตาย · BV3 พุ่งชนเพลิงต้องชนถึงตัว · BV4 ท่าโดนตีต้องขึ้นตอน impact
- ถ้า Claude หมดก่อน B1 เสร็จ: ดู commit บน `toby/fb5-b1` + `Output/Toby/2026-12-20-fb5-b1*.md` แล้วทำส่วนที่เหลือต่อ

## ค้าง 3: VO2 — Codex กำลังทำ (เริ่ม 21 ธ.ค. ~02:00 บน worktree ต่อจาก toby/fb5-b1 · log Output/Codex/runs/vo2-launch.log) → เสร็จแล้วต้อง merge ตามหลัง merge2
- ใบงาน `briefs/2026-12-21-avegee-vo2-en-yama-helper-skill-voice-toby.md` (ทำแทน Toby ได้ตามใบงานเดิม)
- เสียงยามาอังกฤษ 17 + ชื่อท่ายมทูต/ผู้ช่วยชาย ไทย 17 + อังกฤษ 17 + **เปลี่ยนชื่อท่า 7 ท่า** ตามตารางคุณเป้ในใบงาน · ตัวละครหญิงคุณเป้จะทำเสียง AI ส่งมาทีหลัง (ช่องเงียบไม่ error)

## ~~ค้าง 3b~~ เสร็จ merge แล้ว: N1 ชื่อท่าบนจอ (ลูแปง Killer Mask + ยมทูต 6 ท่าชื่ออังกฤษ) — briefs/2026-12-21-avegee-fb5-n1-skill-names-codex.md รันเองหลัง merge3 (Dale merge VO2+A4 ตาม briefs/2026-12-21-avegee-fb5-merge3-dale.md)

## ค้าง 3c: VC1 คัตซีนตัดสิน 8 ภาพ — briefs/2026-12-21-avegee-fb5-vc1-verdict-cutscene-codex.md รันเองหลัง N1
## ~~ค้าง 3d~~ เสร็จ merge แล้ว: SF1 (Toby) เสียงยามาฟัน/โดนตีที่คุณเป้ยังไม่ได้ยิน + เสียงปีศาจ CC0 — briefs/2026-12-21-avegee-fb5-sf1-yama-voice-monster-sfx-toby.md (เริ่มหลัง Dale merge3 · ถ้า Claude หมด Codex ทำแทนได้ แต่ดาวน์โหลดเสียงต้องมีเน็ต)

## ค้าง 4: A4 วาดท่าเดิน/รูปกล่องคุยที่ขาด — ใบงาน briefs/2026-12-21-avegee-fb5-a4-walk-talk-art-codex.md · ตั้งคิวรันเองหลัง VO2 จบ (Output/Codex/runs/wait-vo2-then-a4.sh, log a4-launch.log) · เดิม:
- ภาพท่าเดินที่ขาด (จาก walk-audit.md ของ C8) → ใบงานวาด
- รูปกล่องคุยลุงแจว + พ่อค้าควันทอง (ยังใช้ fallback) · ฉากกานต์ในกล่องคุย ยามา/กานต์หันออกจากกัน
- ยามาในหน้าโปรไฟล์กว้าง ~77% กรอบ (คุณเป้ยังไม่ได้สั่งเพิ่ม)

## FB6 — VC1+D1–D4 เสร็จ ready · M1 Codex กำลังรวม (briefs/2026-12-21-avegee-fb6-m1-integrate-codex.md) → ตรวจ NOTES M1 แล้ว fast-forward main + push · (เดิม:) — Codex D4→D1→D2→D3 คิว queue-1221-fb6.sh รันเองหลัง VC1 · แผน Output/Claudy/2026-12-21-avegee-fb6/PLAN.md · ทุกใบจบที่ ready_for_review ต้องมีคนรีวิว+merge (Dale หรือ Codex app ถ้า Claude หมด)

## 22 ธ.ค.: PROMO-01 เสร็จ (worktree 20261221T173129Z-a733bf71, ของอยู่ Output/Review/2026-12-22-promo01/) · TV8 เสร็จแต่ 720p+EN มีไทย → TV8-R กำลังทำ (log Output/Codex/runs/tv8r-launch.log) · ค้าง: Reese fact-check store-text.md
## (เดิม) ต่อจาก FB6: PROMO-01 (briefs/2026-12-22-avegee-promo01-steam-store-assets-codex.md) → Trailer V8 (briefs/2026-12-22-avegee-trailer-v8-codex.md) · คิว queue-1222-promo-trailer.sh รอ M1 ขึ้น main · ร่างข้อความหน้าร้านต้องผ่าน Reese ก่อนใช้

## งานค้างเก่า
O1 คุณเป้ตรวจในเกม/อัดเสียง · O2 ตัดสิน FXO1/RM1/สกินอาวุธ/LT1 · O3 IMG-CB cache ตอน deploy · O4 แพ็ก demo ทำหลังสุด
