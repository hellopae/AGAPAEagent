# AVEGEE · UL1 สถานีปลดล็อกตาม event — merge แล้ว PASS

Live: https://hellopae.github.io/AVEGEE/ · main ใหม่ `185ecaf2` (จาก `75c4fd29` — base ตรงพอดี ไม่ต้อง rebase)
repo: `/Users/agapae/agapae-work/AVEGEE` · branch Codex `20261211T050457Z-8d57a4f3` (`bdf3d789`) ลบ worktree + branch (local+remote) แล้ว

## ที่ทำ
- รีวิวโค้ด: `src/unlocks.js` ตาราง `BUILD_PLAN` ตรงใบงาน (dab=prisonBreak · sawan=devaTest · ngiw/lan=frontierBreach · lokan=cases 11) แก้ได้แถวเดียว · `data.js` แก้แค่ข้อความ TUTOR 2 จุด (ไม่แตะ LEVELS / ZONE_EVENTS / สมดุล) · ทางสำรองขั้นเดิม / `bossCleared.th` / `thBorderBoss=cleared` / สร้างแล้ว = ไม่ล็อก · krajok/canteen พฤติกรรมเดิม · notice ผ่าน `queueNotice` (storySeen กันซ้ำ) เรียกที่ checkLevel / ชนะศึก / `countZoneVerdict` เท่านั้น เซฟเก่าไม่เด้งย้อนหลัง
- merge `--no-ff` "UL1:" · แท็ก `?v` ui.js ตรงกับ import map (+`ul1` ท้ายสุด) · push `185ecaf2` · Pages `version.json` = `185ecaf2` (run แรก Deploy Pages ล้มเพราะ artifact หาย ชั่วคราว -> rerun แล้วขึ้น) · index.html บน Pages มีแท็ก `ul1`
- เทสต์เต็ม `node --test --test-concurrency=4 tests/*.test.mjs` -> **2923 pass, fail 0**

## ตรวจในเกมจริง (localhost จาก repo หลัง merge, Chromium swiftshader, ไม่มี pageerror/4xx) — `Output/Review/2026-12-11-ul1/check-game.py`
1. เกมใหม่ ป้ายล็อกบนแผนที่และเมนูบอก "เปิดหลังเหตุการณ์ "วิญญาณแหกคุก"" (dab) / "เทวดามาทดสอบ" (sawan) / "ปีศาจฝ่าชายแดน" (ngiw, lan) · 3 คดี -> prisonBreak pending -> ชนะ -> หน้าต่าง "สร้างป่าดาบอสิปัตตะได้แล้ว" 1 ครั้ง (กดรับทราบแล้วไม่เด้งซ้ำ) -> `G.build('dab')` สำเร็จ · ยามายังขั้น 1 ตลอด (ปลดด้วย event จริง ไม่ใช่ขั้นสำรอง) · log "ปลดล็อก…" 1 บรรทัด
2. โลกันตนรก: 0/11 -> นับขึ้นทีละคดี 3..10/11 -> คดีที่ 11 ปลดล็อก + queue notice `build-open-lokan` 1 อัน
3. เมนูก่อสร้างเรียง กระทะ -> ศาลา -> ป่าดาบ -> ประตูสวรรค์ -> ดงต้นงิ้ว -> ลานตรากตรำ -> โลกันตน -> หอส่องกรรม -> โรงอาหาร · ไม่มี "ขั้น 2-5" (th) / "Rank 2-5" (en) · en แสดง `Opens after "Prison break"` ฯลฯ
4. เซฟเก่าโซน 2 (restore snapshot, bossCleared.th, level 5): ทั้ง 5 สถานีไม่ล็อก, `notices` ไม่มี `build-open-*`, ไม่มีหน้าต่างปลดล็อก

## ข้อสังเกต (ไม่ใช่ blocker)
- ชื่อหน้าต่างใช้ชื่อเต็ม "สร้างป่าดาบอสิปัตตะได้แล้ว" (ใบงานเขียนย่อว่า "ป่าดาบ")
- ชื่อสถานีในเมนูภาษาอังกฤษยังเป็นไทย (ของเดิม ไม่เกี่ยวกับ UL1)
- ขั้นสำรอง (rank 2/3/4/5) ยังปลดสถานีได้ถ้าเลื่อนขั้นก่อนถึง event ตามใบงานข้อ 2
- ไม่ได้ทดสอบมือถือ (Steam ก่อน) · ไม่ได้รันซ้ำบน Pages ทั้งชุด (ตรวจ SHA เท่านั้น)

## วิธีทวนผล (QA/คุณเป้)
เปิด https://hellopae.github.io/AVEGEE/ (Cmd+Shift+R) เกมใหม่ -> เดินไปที่ว่างป่าดาบ เห็นป้ายล็อกบอกชื่อ event -> ตัดสิน 3 คดี ปราบแหกคุก -> มีหน้าต่าง "สร้างป่าดาบอสิปัตตะได้แล้ว" -> สร้างได้ · โลกันตนรกนับ x/11
ภาพ: `Output/Review/2026-12-11-ul1/` (`map-lock-*`, `notice-dab-unlocked`, `notice-lokan-unlocked`, `build-menu-th/en`, `old-save-zone2`)

## ย้อนกลับ
`cd /Users/agapae/agapae-work/AVEGEE && git revert -m 1 185ecaf2 && git push origin main` · คืน branch: `git branch codex/20261211T050457Z-8d57a4f3 bdf3d789`
