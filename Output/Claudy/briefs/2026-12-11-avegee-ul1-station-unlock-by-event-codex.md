# ใบงาน Codex — UL1: สถานีลงทัณฑ์ปลดล็อกตาม event/จำนวนคดีของโซน 1 (แทนขั้นยมบาท)

## บริบท
- คุณเป้ 11 ธ.ค. 2569: "อาคารลงทัณฑ์ปลดล็อกช้าไป บางแห่งเล่นจบโซนแล้วยังปลดไม่ได้" → เลือกให้ **ผูกกับ event**
- ตอนนี้ `src/unlocks.js` → `BUILD_PLAN` ผูกกับขั้นยมบาท (`g.level`): dab 2 · sawan 3 · ngiw/lan 4 · lokan 5 (EXP 120/320/620/1000)
  คดีหนึ่งได้ 8–35 EXP → โซน 1 ได้รวมราว 650–700 · ดงต้นงิ้ว/ลานตรากตรำปลดตอนท้ายโซน · **โลกันตนรกปลดในโซน 1 ไม่ได้เลย**
- event โซน 1 (`src/data.js` `ZONE_EVENTS.th`, สถานะใน `g.zoneEvents.th[k]`, ชนะแล้วเป็น `'cleared'`):
  prisonBreak (คดี 3) → devaTest (6) → frontierBreach (9) → sitaHanuman (12) → khunPhaen (13) → thBorderBoss (15)
- ขั้นยมบาทนับรวมทั้งเกม ส่วนอาคารต้องสร้างใหม่ทุกโซน

## ตารางใหม่ (ปลดครั้งเดียว แล้วใช้ได้ทุกโซน)
| สถานี | ปลดเมื่อ (zone 1) |
|---|---|
| krata, tea | เปิดตั้งแต่เริ่ม (เหมือนเดิม) |
| dab ป่าดาบ | `prisonBreak` cleared |
| sawan ประตูสวรรค์ | `devaTest` cleared |
| ngiw ดงต้นงิ้ว, lan ลานตรากตรำ | `frontierBreach` cleared |
| lokan โลกันตนรก | **ตัดสินครบ 11 คดีในโซน 1** (`g.zoneCases.th >= 11`) — คุณเป้เลือก 11 ธ.ค. (ไม่ใช่ event) |
| krajok หอส่องกรรม | ตะเกียงวิเศษ (เหมือนเดิม ห้ามแก้) |
| canteen โรงอาหาร | frontierBreach / บอสโซน 1 (เหมือนเดิม ห้ามแก้) |

- **ทางสำรอง (กันเซฟเก่าโดนล็อกย้อน)**: ปลดด้วยเช่นกันถ้า (ก) ถึงขั้นเดิมในตาราง lv แล้ว หรือ (ข) `g.bossCleared?.th` / `thBorderBoss === 'cleared'` (อยู่โซน 2 ขึ้นไป = ปลดหมด) · อาคารที่สร้างแล้วไม่ล็อกเหมือนเดิม
- เก็บตารางเป็นข้อมูลที่เดียวใน `unlocks.js` (เช่น `ev:'prisonBreak'` ต่อแถว) ให้คุณเป้ปรับคู่ event ภายหลังได้ด้วยการแก้บรรทัดเดียว

## งาน
1. `src/unlocks.js`: เพิ่มเงื่อนไขต่อแถวของ `BUILD_PLAN` (`ev:'prisonBreak'` หรือ `cases:11` สำหรับ lokan) · `buildLocked` = ไม่ล็อกถ้า สร้างแล้ว / event cleared / ทางสำรอง · เพิ่ม helper คืน event ที่รอ (ใช้ทำป้าย)
   `recommendedBuild`: สถานีที่ล็อกด้วย event ให้ข้ามไปตัวถัดไปแบบเดียวกับ krajok ตอนนี้
2. ป้ายล็อก (`scene.js` ~1171, `town-map.js` ~135, `ui.js` `buildLockHint` ~7907 และจุดอื่นที่ใช้ `unlock.lockedAt`): เปลี่ยนเป็นชื่อ event
   - i18n ใหม่ `unlock.afterEvent`: th `เปิดหลังเหตุการณ์ "{ev}"` · en `Opens after "{ev}"` (ใช้ `title.th/en` ของ event ใน `ZONE_EVENTS.th`)
   - i18n ใหม่ `unlock.afterCases` (lokan): th `เปิดเมื่อตัดสินครบ {n} คดีในโซนแรก ({done}/{n})` · en `Opens after {n} verdicts in the first zone ({done}/{n})`
   - ลำดับรายการในเมนูก่อสร้าง (`ui.js` ~807) เรียงตามลำดับ `BUILD_PLAN` (ไม่ใช่ตาม lv)
3. หน้าต่างแจ้ง "สร้าง X ได้แล้ว" (`z1-events.js` `buildOpenNotices`): ข้อความใหม่ ไม่อ้างเรื่องเลื่อนขั้น
   - th: `ตอนนี้สร้าง{name}ได้แล้ว เดินไปที่ป้ายก่อสร้างบนแผนที่แล้วกดสร้างได้เลย` · en: `You can build {name} now. Walk to its building spot on the map and press build.`
   - แจ้ง **ครั้งเดียวต่อสถานี ตอนที่ปลดจริง** (หลัง event cleared หรือหลังเลื่อนขั้น ถ้าทางสำรองปลดก่อน) ใช้ `queueNotice` เดิม (dedup ด้วย storySeen)
   - ถ้าโหลดเซฟเก่าที่ปลดอยู่แล้ว ห้ามเด้งซ้ำ · บรรทัด log ใน `checkLevel` (`unlockedAtLevel`) ต้องไม่บอกว่า "ปลดล็อกที่ขั้นนี้" ทั้งที่ event ยังไม่ผ่าน
4. เทสต์: แก้ `tests/p1-early-game.test.mjs`, `tests/fb3-t5-stage-moves.test.mjs`, `tests/p7-copy-apply.test.mjs` และอื่นที่พังเพราะตารางเปลี่ยน + เทสต์ใหม่ `tests/ul1-event-unlocks.test.mjs`:
   - เกมใหม่ level 1: dab ล็อก → set prisonBreak cleared → ปลด · ลำดับเดียวกันกับ sawan/ngiw/lan/lokan
   - lokan: zoneCases.th 10 → ล็อก · 11 → ปลด + notice
   - level 5 แต่ event ยังไม่ผ่าน → ปลด (ทางสำรอง) · bossCleared.th → ปลดหมด · สร้างแล้ว → ไม่ล็อก
   - krajok / canteen พฤติกรรมเดิม · notice ครั้งเดียวต่อสถานี · โหลดเซฟเก่าไม่เด้งซ้ำ
5. bump `?v` ไฟล์ที่แก้ + แท็ก `ui.js` ให้ตรง import map (ตาม OPS1)

## ข้อห้าม
- ห้ามแก้ EXP/ตาราง LEVELS/สมดุลการต่อสู้ · ห้ามเปลี่ยน atCases ของ event · ห้ามแตะ krajok/canteen
- ห้ามแก้ภาพ/ห้อง/แผนที่ · ไม่ commit หลักฐานภาพ

## เกณฑ์รับงาน
1. ตารางตรงด้านบน · ปรับคู่ event ได้ในบรรทัดเดียวใน `unlocks.js`
2. ป้ายล็อกบนแผนที่/ป้ายก่อสร้าง/เมนูก่อสร้างแสดงชื่อ event (lokan แสดงจำนวนคดี x/11) ไม่มีคำว่า "ขั้น N" สำหรับ 5 สถานีนี้
3. แจ้งปลดครั้งเดียวต่อสถานีตอนปลดจริง ข้อความใหม่ทั้ง th/en
4. เซฟเก่าไม่ล็อกย้อน (ทางสำรอง) · โซน 2+ ปลดหมด
5. เทสต์ใหม่ + เทสต์เต็ม fail 0
