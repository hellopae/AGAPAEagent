# Toby — FA2e ทีมเราที่ถูกควบคุม ใช้ท่าต่อสู้ที่มีอยู่ตอนเป็นศัตรู · 13 ธ.ค. 2569

ใบงาน: `Output/Claudy/briefs/2026-12-13-avegee-fa2e-controlled-crew-wiring-toby.md` · repo `/Users/agapae/agapae-work/AVEGEE`
branch `toby/fa2e-controlled-crew` (แตกจาก main f4ca4fbe) · worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2e` · commit `724f4db5` (ยังไม่ merge/push main)

## สิ่งที่ build
1. **ตัวบอก "ทีมเราที่ถูกควบคุม" ตัวเดียว** `foeIsControlled(f)` ใน `src/foe-combat.js` = `hypno` หรือ `controlled` หรือ `crewK` · เดิม ui.js เช็ก `f.hypno` / class `.signal-controlled` กระจาย 7 จุด → ใช้ตัวเดียว + attribute `data-controlled="1"` บนตัวศัตรู · **ลุคเขียว (`.signal-controlled`) ยังผูกกับ `hypno` อย่างเดียวเหมือนเดิม** จึงไม่มีลุค/บท/สกิลเปลี่ยน
2. **ระลอก 4 ปัจฉิม** (โพเอน่า นัวร์ นิรา เซอร์เบอรัส): ใส่ `controlled:true` (ไม่ใส่ `hypno` เพราะ hypno ทำเส้นสแกนเขียวทับ — เดิมศึกนี้ไม่มี) · `crewK` ก็นับ ทำให้ศึกที่เซฟค้างก่อนมีธงยังได้ท่า
3. **นิรา**: `src/nira-foe-pose.js` (ใหม่ ~20 บรรทัด) เพิ่ม record `crew:<zone>:nira` (attack แถว 1 + hurt แถว 2 ของ `img/nira-combat/nira-<zone>-sheet-v2.webp`, 4x4 เซลล์ 320, ตีนที่ (160,296) สูง 274 — วัดจากไฟล์จริงทั้ง 4 โซน) **ในหน่วยความจำตอนโหลด catalog** ไม่แก้ manifest/ภาพ · ไม่มี idle = ภาพยืนคงเดิม · KO ใช้ `crew:west:nira:ko` ที่มีอยู่ · `bossSpriteKey` รับ `crew-nira[-zone]` เมื่อ controlled
4. **ทิศ**: ตรวจภาพทุกตัว (`facing-all-crew.jpg`: ภาพยืนฝั่งศัตรู / idle / ท่าตี / ล้ม หลังพลิกจริง) → crew attack/hurt/ko วาดหันขวา พลิกหันซ้ายถูกทั้ง 19 ภาพ · พบ **ผู้พิทักษ์ 2 ตัวที่ idle atlas ไม่ตรงกับภาพยืนฝั่งศัตรู (ถือของสลับมือ = กระตุกตอนสลับ)**: `crew:asia:guard` (กวนอู) และ `crew:west:guard` (แวน เฮลซิง) → ตาราง `FOE_SIDE_CREW_IDLE_FACE` ใน `src/battle-facing.js` (เฉพาะฝั่งศัตรู · ฝั่งเราไม่แตะ)
5. **KO**: ยืนยันหยิบ `crew:<zone>:<id>:ko` ได้ครบ 19 ตัวใน test (ไม่มี `foe:crew-...:ko`) และเห็นล้มจริงในเกม

## ตารางข้อ 1 — เส้นทางที่ทีมเรากลายเป็นศัตรู
key "ก่อน" = ที่ `foeCombatKeys` คืนก่อนแก้ · "หลัง" = หลังแก้ · mode ที่เล่นได้จริง = อะไรมีภาพวาด (heavy/group ไม่มีภาพของทีมถูกควบคุมเลย แต่ตัวเหล่านี้ไม่มีสกิลหนัก/หมู่ในเกม จึงไม่เคยถูกเรียก — ถอยไป attack ตามแผน Astra)

| เส้นทาง | ตัว → ภาพยืน | key ก่อน | key หลัง | attack | hurt | ko | idle |
|---|---|---|---|---|---|---|---|
| Signal ไทย ระลอก 1 (`signalTh`) | taan plerng kan boon dam → `crew-<k>` | `crew:th:<k>` (hypno อยู่แล้ว) | เท่าเดิม | ✔ | ✔ | ✔ | ✔ atlas |
| Signal บูรพา ระลอก 1 (`signalAsia`) | 5 ตัว → `Asia/crew-<k>-asia` | `crew:asia:<k>` | เท่าเดิม | ✔ | ✔ | ✔ | ✔ atlas |
| Signal ปัจฉิม ระลอก 1 (`signalWest`) | 5 ตัว (boon = `crew-boon-west-f`) | `crew:west:<k>` | เท่าเดิม | ✔ | ✔ | ✔ | ✔ atlas |
| Signal ระลอก 2 บอส (th/asia/west) | บอส Signal + คู่ (ยมทัต/เหลียนกัง/ยอร์มุนกันดร์) | คู่หูมี atlas ของตัวเองอยู่แล้ว · **`foe:boss-frontier-*-signal-idle` ไม่มี atlas = Codex FA15 กำลังวาด ไม่แตะ** | เท่าเดิม | คู่หู ✔ · Signal boss รอ FA15 | เช่นเดียวกัน | เช่นเดียวกัน | – |
| ด่านกลับ ผู้พิทักษ์ ไทย (`returnGuard` th) | `crew-guard-v2` | `crew:th:guard` | เท่าเดิม | ✔ | ✔ | ✔ | ✔ |
| ด่านกลับ ผู้พิทักษ์ บูรพา (กวนอู) | `crew-guard-asia-v2` | `crew:asia:guard` | เท่าเดิม + **แก้ทิศ idle** | ✔ | ✔ | ✔ | ✔ (flip -1) |
| ด่านกลับ ปัจฉิม (แวน เฮลซิง + เซอร์เบอรัสประตู) | `guard-vanhelsing-west` + `boss-cerberus-gate-west` | `crew:west:guard` · `foe:boss-cerberus-gate-west` | เท่าเดิม + **แก้ทิศ idle** | ✔ | ✔ | ✔ | ✔ (as drawn) · เซอร์เบอรัสประตูมี heavy/group ด้วย |
| **ระลอก 4 ปัจฉิม** (`westVampireBreach` w4) โพเอน่า | `crew-taan-west` | `foe:crew-taan-west` → **ไม่มีอะไรเลย** | `crew:west:taan` | ✔ | ✔ | ✔ | ✔ |
| ″ นัวร์ | `crew-dam-west` | ไม่มี | `crew:west:dam` | ✔ | ✔ | ✔ | ✔ |
| ″ **นิรา** | `crew-nira-west` | ไม่มี | `crew:west:nira` (record ในหน่วยความจำ) | ✔ (นิราแถว attack) | ✔ (แถว hurt) | ✔ (`:ko` เดิม) | ภาพยืนคงเดิม |
| ″ เซอร์เบอรัส | `boss-cerberus-west` | `foe:boss-cerberus-west` | เท่าเดิม (atlas ของตัวเอง) | ✔ | ✔ | ✔ | – (ไม่มี heavy/group) |
| ด่านถ้ำน้ำ (`returnWaterCave`) | ริวจิน, มูซาชิ (hypno แต่ไม่ใช่ทีม crew) | `foe:` atlas ของตัวเอง | เท่าเดิม | ✔ | ✔ | ✔ | มูซาชิไม่มี heavy/group |
| **ทดสอบผู้พิทักษ์บูรพา** (`asiaGuardTest`) | `crew-guard-v2` (บอส + `gateSmash`) | `foe:crew-guard` → ไม่มีอะไร | **ไม่เปลี่ยน (ข้ามโดยตั้งใจ)** | ✘ | ✘ | ✘ | ✘ |

ค้นแล้วไม่พบเส้นทางอื่น: `sp:'crew-…'` ในศัตรูมีแค่ที่ตาราง · `finalEventActors` (พลพรรคเสริม cyber) เป็นตัวละครในฉากไม่ใช่ศัตรู · Signal ไซเบอร์ระลอก 1 ใช้ `mob-bot` (ไม่ใช่ทีมเรา)

### ทำไมข้าม asiaGuardTest
บทบอกชัด: "เขาไม่ใช่ศัตรู แต่จะไม่ออมแรง" (`Z2_TEXT.guard.alert`) — เป็นศึกพิสูจน์นาย ไม่ใช่ถูกสะกด/ควบคุม ใบงานให้ข้ามได้ถ้าไม่ใช่ · **ถ้าคุณเป้ต้องการท่าตี/ล้มของ crew ตรงนี้ ใช้ได้ทันที: ใส่ `controlled:true` ที่ `foe:{…}` ของ `asiaGuardTest` ใน `src/data.js` ~2046 + ส่งต่อใน `zoneEventFoes` (`controlled:!!entry.controlled`)** — ไม่มีผลต่อลุค/ข้อความ · แต่ควรให้ Claudy ตัดสิน และต้องวาด `heavy` ของ `gateSmash` ด้วย (ดูรายการท้าย)

## ไฟล์ที่แตะ
`src/foe-combat.js` (+`foeIsControlled`) · `src/ui.js` (7 จุดใช้ตัวบอกเดียว, `data-controlled`) · `src/game.js` (`controlled:true` ระลอก 4) · `src/combat-sprites.js` (import + record นิรา + regex `nira`) · `src/nira-foe-pose.js` (ใหม่) · `src/battle-facing.js` (`FOE_SIDE_CREW_IDLE_FACE`) · `index.html` (แท็กแคช `-fa2e` ของ ui/foe-combat/combat-sprites/battle-facing + importmap ของ nira-foe-pose) · เทสต์: `tests/fa2e-controlled-crew.test.mjs` (ใหม่ 11 ข้อ) · `tests/soul-poses.test.mjs` (2 regex ตามชื่อใหม่) · `tests/fn1-border.test.mjs`, `tests/tw2-enemy-walk-vertical.test.mjs` (regex แท็กแคชรับ `-fa2e`)
ไม่แตะ: ภาพ ทุกชนิด, `manifest.json`, ดาเมจ/สมดุล, key `foe:boss-frontier-*-signal-idle` (FA15), `game.js` แท็กแคช (เทสต์ alias บังคับให้เท่ากัน — ไม่จำเป็น เพราะ `crewK` ทำให้ game.js เก่าที่ถูกแคชยังทำงานถูก)

## ผลเทสต์
เทสต์ใหม่ 11/11 · ชุดเต็ม `node --test --test-concurrency=6 tests/*.test.mjs`: **3006 ผ่าน 0 ตก** (ชุดเต็มรอบสุดท้ายหลังแก้ทุกอย่าง)

## หลักฐานในเกม `Output/Toby/fa2e/` (Playwright, 1440×900 + 390×844, console error 0, HTTP≥400 0)
ทุกใบ = ภาพครอปรอบตัวศัตรูทุกครั้งที่ขึ้นเฟรม attack/hurt/ko ใหม่ ป้ายใต้ภาพบอก key/mode/เฟรม/`ctl`/`greenLook`
- `west4-1440.jpg` · `west4-390.jpg` — **ระลอก 4 ปัจฉิม**: นัวร์ตี (`crew:west:dam attack f0-f5`), **นิราตี** (`crew:west:nira attack f4/f5/f7`), เซอร์เบอรัสตี, โพเอน่า/นัวร์/นิราล้ม (`…ko`) · `greenLook=False` ทุกใบ = ลุคเดิม
- `signal-asia-1440.jpg` — Signal บูรพา 5 ตัว: ตี + hurt + ล้มครบทุกตัว (`greenLook=True` เหมือนเดิม)
- `guard-west-1440.jpg` — ด่านกลับปัจฉิม: แวน เฮลซิงยกหน้าไม้ตีใส่ยามา + ล้ม (`crew:west:guard`) · เซอร์เบอรัสประตู
- `guard-asia-1440.jpg` — ด่านกลับบูรพา: กวนอูแทงด้ามง้าว + ล้ม
- `facing-all-crew.jpg` — ตารางตรวจทิศทุกตัว (ภาพยืน | idle | ตีกลาง | ล้ม | ตีท้าย) หลังพลิกตามเกม
- `*.json` บันทึกท่าทุกเฟรม · `fa2e-evidence.py` สคริปต์ถ่าย

## วิธีรัน/ทดสอบเอง
```
cd /Users/agapae/agapae-work/.toby-worktrees/fa2e
python3 scripts/serve-nocache.py 8981      # ห้ามใช้ 8942
```
เปิด http://127.0.0.1:8981/index.html แล้วในคอนโซล เช่น ระลอก 4 ปัจฉิม:
`G.zone='west'; G.zoneEvents.west.westVampireBreach='pending'; G.startZoneEvent('westVampireBreach'); b=G.battle; b.foes.forEach(f=>f.hp=0); b.pendingWave=4; b.wave=3; G.advanceZoneEventWave(true)` แล้วตีสู้ตามปกติ
หรือสคริปต์ถ่ายครบ: `BASE=http://127.0.0.1:8981/index.html python3 Output/Toby/fa2e/fa2e-evidence.py west4 [w h]` (ชื่อฉาก: west4, signal-asia, signal-th, guard-west, guard-asia)
สิ่งที่ Kittanate ควรดู: นิราฝั่งศัตรูตีด้วยท่าถือหนังสือ/พลังเหลือง, กวนอูและแวน เฮลซิง "ยืน" แล้วเริ่มตี ไม่ถือของสลับมือ

## สเปกอาร์ตที่ต้องการเพิ่ม — mode ที่ยังขาดจริง (ไม่วาดรอบนี้)
ตอนนี้ **ไม่มีตัวไหนในเส้นทางทีมถูกควบคุมที่ต้องการ heavy/group** (ไม่มีสกิล) จึงไม่มีงานวาดที่บล็อกอยู่ · ที่ขาดเชิงข้อมูล:
| ตัว | mode ที่ยังขาด | จำเป็นเมื่อ |
|---|---|---|
| ผู้พิทักษ์ บูรพา/ไทย/ปัจฉิม (`crew:*:guard`) | heavy (`gateSmash` ฟาดหนัก) | ถ้าเปิด `asiaGuardTest` ให้ใช้ crew atlas (บอสมี `gateGuardTest` skills) |
| นิรา (`crew:*:nira`) | idle ตัวเอง (ตอนนี้ใช้ภาพยืน) · ไม่ต้องมี heavy | ไม่จำเป็น |
| ทีม 5 ตัว × 3 โซน | heavy / group | ถ้าวันหน้าให้ลูกทีมที่ถูกควบคุมมีสกิลหนัก/หมู่ (ตอนนี้ atk 4–7 ไม่มีสกิล) |
| Signal boss 3 ตัว (`foe:boss-frontier-{th,asia,west}-signal-idle`) | ทุก mode | Codex FA15 กำลังวาด |
| มูซาชิ (`foe:char-musashi-asia`) | heavy/group | ถ้ามีสกิล (ไม่ใช่ crew) |
สเปกภาพเมื่อจะวาด: ใช้แผ่น `img/crew-combat-v1/<zone>/<k>.webp` เดิมเป็นแบบ (วาดหันขวา, 384×512 ต่อเฟรม, ตีนที่ y=484) — ผมจะเขียนสเปกเต็มเมื่อ Claudy ตัดสินว่าต้องการตัวไหน

## สิ่งที่ยังไม่ทำ / ไม่แน่ใจ
- `asiaGuardTest` ข้าม (เหตุผลด้านบน — สวิตช์ 2 บรรทัดพร้อม)
- ทิศ idle ของกวนอู/แวน เฮลซิง ตัดสินจากภาพวาดและเทียบกับภาพยืนที่พลิกจริง — ตรวจด้วยตา 1 ครั้งน่าจะดี (ภาพ `guard-*-1440.jpg`) ถ้าผิดทางแก้ตัวเลขใน `FOE_SIDE_CREW_IDLE_FACE` ที่เดียว
- นิราฝั่งศัตรูใช้ท่า attack/hurt ของแผ่นฝั่งเรา (ตีหนังสือ) ยังไม่มีท่าเฉพาะ "ถูกควบคุม"
- Signal boss ยังรอ FA15 (ศึก Signal ยังหยิบ key `foe:boss-frontier-*-signal-idle` เท่านั้น ไม่มี key อื่นสำรอง)
- ไม่ merge/push · เซิร์ฟเวอร์ 8981 ที่เปิดเองปิดตอนจบ (8942 ไม่แตะ)
