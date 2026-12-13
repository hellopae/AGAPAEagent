# Toby — FA2b จูนจังหวะท่าไม้ตายศัตรู 2 จุด · 13 ธ.ค. 2569

ใบงาน: `Output/Claudy/briefs/2026-12-13-avegee-fa2b-foe-ult-timing-toby.md` · repo `/Users/agapae/agapae-work/AVEGEE`
branch `toby/fa2b-ult-timing` (แตกจาก main 1c97e27c) · commit `edec21f6` · worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2b` · ไม่ merge/push

## สิ่งที่ build
1. **ไม้ตายที่มีการ์ด (ยมทัต blazeBlade)** — ท่าเริ่มเล่นให้ "เฟรม 2 (ง้าง)" โผล่ตอนการ์ดเริ่มจาง (ที่ 88% ของ 1300 ms = 1144 ms) แทนที่จะเล่นอยู่ใต้การ์ด
   - sheet เริ่ม 1024 ms หลังเริ่มเทิร์น · contact (เฟรม 4) = 1494 ms · กล้อง/FX/ดาเมจ/ท่าสะดุ้งของทีมลงที่ contact เดียวกัน (ข้อมูล `contact` ตัวเดิมของ record)
   - ตัวเทิร์นยาวขึ้น 1420 → ~2010 ms (+~590 ms, ตัวคุมสูงสุด +600) · หลังการ์ดหายเห็นท่าต่อเนื่อง ~700 ms
   - เฟรมที่ถูกการ์ดบัง = เฟรม 1 เท่านั้น
2. **หอน/อาฆาต (wailSwarm, curseChorus — group ไม่มีการ์ด)** — mob/soul ยืนที่เดิม ไม่ลุกวิ่งเข้าหาทีมอีก · คลื่น `foe_wail` ออกจากตัวไปถึงทีม · ท่าสะดุ้งของทีมเริ่มตอนคลื่นถึง
   - ตัดสินด้วยข้อมูล ไม่มีชื่อตัวใน ui.js: `foeStaysPut(ultimate, mode)` = โหมด `group` + skill มี `noCard` (ข้อมูลเดิมใน `boss-skills-data.js`) และไม่อยู่ใน `FOE_RUSH_SKILLS` (`armyCharge` `skyDash` `simoCharge` — พุ่งต่อให้วันหนึ่งไม่มีการ์ด)
   - heavy / attack / group ที่มีการ์ด (บอส) พุ่งเหมือนเดิม (เทสต์ไล่ทุก skill ใน `BOSS_SKILLS` + `CROWD_SKILLS`)
3. เบ็ดเตล็ดที่ต้องแตะ: กล้อง `cue('foe-attack')` รับ `impactMax` (เพดานเดิม 1100 ms ไม่พอสำหรับ contact 1494 ms) · แท็กแคช `-fa2b` ของ ui.js / foe-combat.js / battle-camera.js

## ไฟล์ที่แตะ
`src/foe-combat.js` (ฟังก์ชันล้วน 4 ตัว) · `src/ui.js` · `src/battle-camera.js` (1 บรรทัด `impactMax`) · `index.html` (แท็กแคช) · `docs/battle-camera-api.md` · เทสต์ใหม่ `tests/fa2b-foe-ult-timing.test.mjs` (6 ข้อ) · เทสต์เดิมที่แก้ regex ตามโค้ดใหม่: `tests/fa2-foe-combat-register.test.mjs` (`ACTION_CUT_MS - 200` → สูตรใหม่, จำนวน `foeActionPose(` 3→5), `tests/fn1-border.test.mjs` + `tests/tw2-enemy-walk-vertical.test.mjs` (`-fa2` → `-fa2b?`) — ไม่ผ่อนเงื่อนไข
ไม่แตะ: ภาพ, manifest, ดาเมจ/สมดุล/เงื่อนไขสกิล, ฝ่ายเรา (ยกเว้นเวลาเริ่มท่าสะดุ้ง — ดูข้างล่าง)

## ผลเทสต์
- ชุดเต็ม `node --test --test-concurrency=6 tests/*.test.mjs`: **2977 ผ่าน 0 ตก** (Dale ก่อนหน้า 2971 + 6 ใหม่)
- ในเกมจริง (Playwright, 1440x900, manifest จริงของ main หลัง merge, preset ให้ skill ถึงรอบใช้ทันที) — เวลาจาก timeline ในหน้า (ms จากเริ่มเทิร์น):
  - ยมทัต blazeBlade: เฟรม 1 ที่ 1105 (ตอนการ์ดเริ่มจาง) · การ์ดหาย ~1250 · contact (เฟรม 4) 1398 · เฟรม 5,6,7 → จบ/คืน idle 1975 · **ท่าเห็นหลังการ์ดหาย ~725 ms** (ก่อนแก้ ~150) · ทีมสะดุ้งเริ่ม 1420 (= contact)
  - เปรต wailSwarm: x ของตัวเปรต 1073 ตลอดเทิร์น ไม่ lunge · contact เฟรม 4 ที่ ~460–520 · ทีมสะดุ้ง ~780–870 (คลื่น +320 ms)
  - นักการเมืองใหญ่ curseChorus: x 1073 ตลอด ไม่ lunge (ก่อนแก้บน main: x 1073 → 455 ชิดทีม)
  - 390x844: boss + mob ทำงานเหมือนกัน ไม่มี error
  - console error = 0 ทุกรอบ

## ภาพหลักฐาน — `Output/Toby/fa2b/` (เฟรมจากวิดีโอ 1440x900, ป้ายเวลา = ms นับจากเฟรมแรกของแผ่น)
- `1-boss-blazeBlade-card-phase.png` — 1.4 วินาทีแรก: การ์ด "ดาบเพลิงพี่ใหญ่" (แผ่นนี้ 0 = เริ่มเทิร์น)
- `2-boss-blazeBlade-after-card.png` — เริ่มที่ 900 ms หลังเริ่มเทิร์น: การ์ดจาง → ยกดาบ → ฟัน (FX ลงทีม) → คืนท่า ต่อเนื่อง ~1.5 วินาที
- `3-mob-pret-wailSwarm-after.png` — เปรตยืนที่เดิมหอน วงคลื่นวิ่งไปหาทีม ตัวเลขดาเมจตอนคลื่นถึง
- `4-soul-pol-curseChorus-after.png` — นักการเมืองใหญ่ยืนที่เดิม
- `5-soul-pol-curseChorus-BEFORE-main-8942.png` — ก่อนแก้ (main พอร์ต 8942): นักการเมืองใหญ่วิ่งไปชิดทีมที่ 0 ms

## วิธีรัน/ทดสอบเอง (Kittanate / Dale)
```
cd /Users/agapae/agapae-work/.toby-worktrees/fa2b
python3 -m http.server 8952      # พอร์ตอื่น ห้ามใช้ 8942 (ของ main)
```
เปิด http://127.0.0.1:8952/index.html (Cmd+Shift+R)
- ยมทัต: สู้บอสโซน 1 รอเขาโชว์คำเตือน "ดาบเพลิงพี่ใหญ่" แล้วรอรอบถัดไป → ดูว่าหลังการ์ดจางเห็นยกดาบ→ฟัน→คืนท่า
- เปรต: สู้เปรต (ผีบุกเข้าโซน) รอเสียงหอนระงม → ตัวเปรตต้องไม่เดินออกจากที่
- นักการเมืองใหญ่: ออกหมายดวงที่ resist รอเสียงอาฆาตก้องศาล → ไม่พุ่งเข้าหาทีม
- ทางลัดให้ skill ถึงรอบใช้ทันทีใน console หลังเข้าสู้: `G.battle.foes[0].sk={turns:4,pending:'wailSwarm',pendingLabel:null,pendingAt:1,used:{},lastUse:{},spawned:0}` (curseChorus / blazeBlade ตามตัว)

## จุดที่ยังไม่แน่ใจ / ให้ Dale-Kittanate ดู
1. **ทีมสะดุ้งช้าลงเป็น "ตอนถึงตัว"** ทั้ง heavy/group ที่มีท่าวาด (ก่อนหน้านี้สะดุ้งตอนเริ่มเทิร์น/ตอนการ์ดจาง) — ใบงานไม่ได้เขียนตรงๆ แต่ถ้าไม่ขยับ ทีมจะสะดุ้งก่อนดาบถึง ~350 ms · รวมนิรา · ท่า attack ปกติไม่เปลี่ยน · ถ้าไม่เอา ลบ `foeFlinchAt` ได้ที่เดียว
2. **ยมทัต (บอสที่มีการ์ด) ยังพุ่ง (CSS lunge) ตอนการ์ดบังอยู่** แล้วกลับที่เดิมก่อนการ์ดจาง → ตอนฟันตัวบอสยืนอยู่ที่เดิม ไม่ได้อยู่ชิดทีม (เหมือนก่อนแก้) · ถ้าอยากให้พุ่งไปฟันตอน contact ต้องรื้อจังหวะ lunge (CSS animation ทำซ้ำทุก paint) — ไม่ได้ทำเพราะนอกขอบเขต
3. เทิร์นของท่ามีการ์ดยาวขึ้น ~590 ms (ใบงาน "~600") · ตัวคุมสูงสุด +600 ms ใน `foeCardTurnMs`
4. `foe_wail` มี `dim:true` ในเฟสนี้ฉากมืดลงทั้งจอ ตัวเปรตที่โปร่งอยู่แล้วเห็นจางมากตอนหอน (ตัวเดิมของ FA2 ไม่ได้แก้) — ถ้าอยากให้เห็นตัวเด่นขึ้นเป็นเรื่องของ recipe FX
5. ท่ามีการ์ดแต่ไม่มี sheet group → ใช้ท่าเดิม (ไม่ถูกแตะ) · ทดสอบกับยมทัตตัวเดียว (บอสโซนอื่นยังไม่มี sheet group)
6. ตอนรันชุดเทสต์ ผมสั่ง `pkill -f "until ! pgrep -f"` เพื่อเคลียร์ลูปรอที่ตัวเองสร้าง แต่อาจโดนลูปรอ `bl33dh452`/`node --test` ของ session อื่น 2 ตัว (แค่ลูป sleep ไม่ใช่เซิร์ฟเวอร์/เทสต์จริง) — ถ้าใครเห็น background task ขึ้น "failed exit 144" นั่นคือสาเหตุ · เซิร์ฟเวอร์ 8942 ไม่ถูกแตะ (ตอบ 200 ตลอด)

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มี

## สิ่งที่ยังไม่ทำ
- ไม่ merge/push (Dale) · ไม่ลบ worktree `.toby-worktrees/fa2b`
- ไม่ปรับ lunge ของบอสให้ตรงกับ contact · ไม่เปลี่ยน FX/dim ของ foe_wail
