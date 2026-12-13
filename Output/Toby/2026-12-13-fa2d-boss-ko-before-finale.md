# Toby — FA2d บอสนอนค้างนานขึ้นก่อนตัดเข้าเนื้อเรื่อง · 13 ธ.ค. 2569

ใบงาน: `Output/Claudy/briefs/2026-12-13-avegee-fa2d-boss-ko-before-finale-toby.md` · repo `/Users/agapae/agapae-work/AVEGEE`
branch `toby/fa2d-boss-ko-finale` (แตกจาก main c3867ccb) · commit `630e7d55` · worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2d` · ไม่ merge/push

## สิ่งที่ build
1. **ศึก storyFinale** (บอสโซนสุวรรณภูมิ/ยมทัต, บอสโซนบูรพา): จอต่อสู้ไม่ปิดเองที่ ~490 ms อีกแล้ว — รอให้บอสล้มถึงเฟรมค้าง แล้วนอนค้างอีก ~1.2 วิ ก่อนตัดเข้าเนื้อเรื่อง · ฟังก์ชันใหม่ `finishAfterKo(b)` ใน `src/ui.js` ใช้กับทั้ง 3 จุดปิดฉาก storyFinale (จบ dash / จบ replay สกิล / สั่งตรง) · วาดจอ 1 รอบก่อนเพื่อให้ arena เริ่มท่าล้ม แล้วใช้ตัวคำนวณเดียวกับปุ่มผล (`foeKoResultWait`) · ไม่มี KO atlas = ปิดทันทีเหมือนเดิม
2. **ปุ่มผล** (FA2c): บอส (`boss:true`) ค้าง 1200 ms หลังท่าล้ม · มอบ/วิญญาณคง 400 ms · helper ใน `src/battle-ko.js`: `FOE_BOSS_KO_HOLD_MS`, `koPauseMsOf`, `koResultWaitMs` รับ `pauseMs` ต่อตัว (ไม่ใส่ = 400 เหมือนเดิม)
3. **แก้บั๊กที่เจอระหว่างทาง** (ของ FA2c ใน main): ศึกบอสชายแดนไทย (thBorderBoss, ท่าปิดฉากพุ่งชนเพลิง) ปุ่มผล "ไม่ขึ้นเลย" ใน main (รันซ้ำ 3/3 ครั้ง ไม่ขึ้นใน 4.5 วิ) — log ยืนยัน: paint สุดท้ายของ timer รอ KO มาตอนเอฟเฟกต์ท่ายังเล่น (`finaleBusy`) แล้วไม่มีใครวาดซ้ำ · แก้: timer รอ KO เรียก `holdFinaleExit(b)` ต่อ (ตัวเดิมที่ poll จนเอฟเฟกต์ว่างแล้ววาดซ้ำ) · ทดสอบแล้วว่าแก้ได้แม้ใช้ timing เก่า 400 ms (ปุ่มขึ้น +1187 ms หลัง fx จบ)
4. ไม่กระทบ: ศึกแพ้ตามบท (`kind:'dad'` ปิดเหมือนเดิม), ศึกหลายระลอก (ไม่มี over='win' ระหว่างระลอก), เทพลงมา (deva), ศึกที่ผู้เล่นแพ้ (`over !== 'win'` = 0)

## ไฟล์ที่แตะ
`src/battle-ko.js` · `src/ui.js` · `index.html` (แท็กแคช `-fa2d` ui.js ×2 + battle-ko) · `tests/fa2d-boss-ko-finale.test.mjs` (ใหม่ 7 ข้อ) · `tests/fa2c-foe-anim-polish.test.mjs` (regex timer ตามการเพิ่ม holdFinaleExit) · `tests/fn1-border.test.mjs`, `tests/tw2-enemy-walk-vertical.test.mjs` (regex แท็กแคชรับ `-fa2d`)
ไม่แตะ: ภาพ, manifest, ดาเมจ/สมดุล

## ผลเทสต์
ชุดเต็ม `node --test --test-concurrency=6 tests/*.test.mjs`: **2992 ผ่าน 0 ตก** (2985 เดิม + 7 ใหม่)

## ผลวัดในเกม 1440x900 (Playwright + วิดีโอ มีนาฬิกา "KO +ms" ฝังในภาพ, console error 0, HTTP>=400 0)
| ศึก | ก่อน (main 8942) | หลัง (worktree 8973) |
|---|---|---|
| ยมทัต บอสโซนสุวรรณภูมิ (storyFinale) | ปิดจอ +624..663 ms (นอนค้าง ~0.2 วิ) | ปิดจอ +1544..1694 ms (นอนค้าง ~1.2 วิ ตามนาฬิกาในภาพ เห็นนอนถึง +1453 แล้วตัดเข้าเรื่อง ~+1700) |
| บอสโซนบูรพา (storyFinale + ผี 2 ตัว) | +511..533 ms | +1510..1614 ms |
| บอสโซนปัจฉิม ยอร์มุนกันดร์ (ปุ่มผล) | ปุ่ม +731 ms | ปุ่ม +1530..1537 ms |
| บอสชายแดนไทย thBorderBoss (ปุ่มผล) | **ปุ่มไม่ขึ้น** (บั๊ก ดูข้อ 3) | ปุ่ม +1526..1534 ms |
| บอสไซเบอร์โซน 4 | ปุ่ม +0 (ไม่มี KO atlas) | +0 เหมือนเดิม (ตามขอบเขต: ไม่มีภาพ = ไม่รอ) |
| 390x844 ยมทัต | — | ปิดจอ +1519 ms |

## ภาพหลักฐาน `Output/Toby/fa2d/`
`<ศึก>-before.jpg` / `<ศึก>-after.jpg` (12 เฟรม ป้ายเวลา "KO +ms" อยู่ในกล่องเหลืองมุมซ้ายล่างของทุกเฟรม) · ศึก: `yomathat-th`, `zboss-asia`, `zboss-west`, `yomathat-border`, `zboss-cyber` · `yomathat-th-after-390.jpg` · `*.timeline.json` ลำดับท่า/เวลา · สคริปต์ `fa2d-evidence.py`

## วิธีรันทดสอบเอง
```
cd /Users/agapae/agapae-work/.toby-worktrees/fa2d
python3 scripts/serve-nocache.py 8973      # ห้ามใช้ 8942
```
เปิด http://127.0.0.1:8973/index.html · สู้บอสโซน 1 ให้ชนะ → ดูบอสล้มแล้วนอนค้างราว 1 วิ ก่อนขึ้นฉากเรื่อง "ดาบเพลิงของพี่ใหญ่"
หรือ `BASE=http://127.0.0.1:8973/index.html TAG=after python3 Output/Toby/fa2d/fa2d-evidence.py yomathat-th` (ชื่อฉาก: yomathat-th, zboss-asia, zboss-west, yomathat-border, zboss-cyber)

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มี

## สิ่งที่ยังไม่ทำ / ไม่แน่ใจ
- ค่า 1.2 วิ ตามใบงาน (ปรับที่ `FOE_BOSS_KO_HOLD_MS` ค่าเดียว) · ไม่ได้ครอบศึกไซเบอร์/ศัตรูที่ไม่มี KO atlas
- บอสโซนปัจฉิมในโค้ด `startZoneBoss` ของ west เป็นศึก `zoneEvent` (ยอร์มุนกันดร์) ไม่ใช่ storyFinale (storyFinale มีแค่ th/asia) จึงใช้ทางปุ่มผลที่ปรับเป็น 1.2 วิ
- ป้ายเวลาในแผ่นภาพวัดจากนาฬิกาที่ฉีดเป็น popover ในหน้า (ใช้เฉพาะตอนถ่าย ไม่ใช่โค้ดเกม)
- ไม่ merge/push, ไม่ลบ worktree · เซิร์ฟเวอร์ 8973 ที่เปิดเองปิดแล้ว (8942 ไม่แตะ)
