# ใบงาน Dale — รีวิว + merge UL1 สถานีปลดล็อกตาม event

- branch `codex/20261211T050457Z-8d57a4f3` (`bdf3d789`) · worktree `/Users/agapae/agapae-work/.codex-worktrees/20261211T050457Z-8d57a4f3`
- รายงาน `Output/Codex/runs/20261211T050457Z-8d57a4f3/report.md` · ใบงาน `Output/Claudy/briefs/2026-12-11-avegee-ul1-station-unlock-by-event-codex.md`
- base `75c4fd29` = SL3 merge (ตอนนั้นยังไม่ push) → ถ้า SL3 push แล้ว hash ต่าง ให้รวม ?v ใหม่ แท็ก ui.js ตรง import map
- Codex เทสต์ผ่าน 2,923/2,923 แต่ยังไม่ได้ดูในเกมจริง

## รีวิวโค้ด
1. ตารางใน `src/unlocks.js` ตรงใบงาน (dab=prisonBreak · sawan=devaTest · ngiw/lan=frontierBreach · lokan=11 คดีโซน 1) และแก้ได้ในแถวเดียว
2. ทางสำรอง: ขั้นเดิม / bossCleared.th / สร้างแล้ว → ไม่ล็อก · krajok/canteen พฤติกรรมเดิม
3. `src/data.js` แก้อะไร — ต้องไม่แตะ LEVELS / ZONE_EVENTS / สมดุล
4. notice ครั้งเดียวต่อสถานี · เซฟเก่าไม่เด้งย้อนหลัง · ไม่มี log "ปลดล็อกที่ขั้นนี้" ผิดๆ

## ตรวจในเกมจริง (localhost:8942 · ห้าม pkill เบราว์เซอร์ของคุณเป้)
1. เกมใหม่: ป้ายล็อกป่าดาบบอกชื่อ "วิญญาณแหกคุก" · ชนะแหกคุก → หน้าต่าง "สร้างป่าดาบได้แล้ว" 1 ครั้ง → สร้างได้
2. โลกันตนรกแสดง x/11 และนับขึ้นจริง
3. เมนูก่อสร้างเรียงตามลำดับแผน ไม่มีคำว่า "ขั้น N" ใน 5 สถานีนี้ (th และ en)
4. โหลดเซฟเก่าที่อยู่โซน 2: ทุกสถานีปลด ไม่มีหน้าต่างเด้ง

## ทั่วไป
merge `--no-ff` "UL1:" · เทสต์เต็ม fail 0 · push ตาม `docs/git-push-protocol.md` · Pages SHA · ลบ worktree+branch · ภาพหลักฐาน `Output/Review/2026-12-11-ul1/` (ป้ายล็อก, หน้าต่างแจ้ง, เมนูก่อสร้าง) · build note `Output/Dale/2026-12-11-avegee-merge-ul1.md` · git status สะอาด · ตอบ PASS/FIX LIST (ข้อเล็กแก้เองได้)
