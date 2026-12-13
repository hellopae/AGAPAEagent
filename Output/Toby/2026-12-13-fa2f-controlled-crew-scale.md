# Toby — FA2f ทีมเราที่ถูกควบคุม ท่าตี/ล้มตัวเล็กกว่าภาพยืน · 13 ธ.ค. 2569

ใบงาน: `Output/Claudy/briefs/2026-12-13-avegee-fa2f-controlled-crew-scale-toby.md` · repo `/Users/agapae/agapae-work/AVEGEE`
branch `toby/fa2f-controlled-crew-scale` (แตกจาก main abd3157a) · worktree `/Users/agapae/agapae-work/.toby-worktrees/fa2f` · commit: `c25dba38` · ไม่ merge/push main · ไม่แก้ภาพ/manifest

## สาเหตุ (วัดจากเกมจริงและจากพิกเซลของแผ่น ไม่ใช่เดา)
`mountCombatSprites` วาดท่า = ย่อ/ขยายด้วย `ความสูงภาพยืนบนจอ (foot.h) / bodyHeight ของ record` · ถ้า `bodyHeight` = ความสูงของตัวละครยืนในพิกเซลของแผ่นนั้น ท่าจะสูงเท่าภาพยืนพอดี
**แวน เฮลซิง (`crew:west:guard`) เป็นตัวเดียวที่ตัวเลขใน manifest ผิดจากแผ่นจริง**
- แผ่น attack/hurt: เฟรมแรกสูง **326 px** แต่ record เขียน `bodyHeight` **428** → ท่าตี/hurt สูง 326/428 = **0.76** ของภาพยืน (ตรงกับที่คุณเป้เห็น ~3/4) · ตัวอื่นอีก 17 ตัวเฟรมแรก/bodyHeight = 1.00 ทุกตัว
- ภาพล้ม: ยาว 456 px แต่ record `bodyHeight` **451** (ค่า `TEAM_BODY_HEIGHT[west,guard]` ที่ BT2 ปรับให้ฝั่งทีมเรา) → นอนยาวแค่ **1.01×** ความสูงยืน ขณะที่ทุกตัวนอนยาว 1.10–1.25×
- ฝั่งศัตรูใช้ `foot.h` ของภาพยืนศัตรู (98 px) ไม่ได้ผิดสเกลแบบอื่น · **ฝั่งทีมเราแวน เฮลซิงก็หดเท่ากัน** (วัดในศึกระลอก 4: ตี 0.67–0.88, hurt 0.69–0.77) แต่ใบงานให้ฝั่งเราคงเดิม จึงไม่แตะ — ถ้าคุณเป้อยากให้ฝั่งเราแก้ด้วย แก้ `bodyHeight` ของ `crew:west:guard` ใน manifest (428→326, ko 451→397) ที่เดียวแล้วเอาตารางในโค้ดออกได้ (ผมไม่แตะเพราะ manifest เป็นของ Codex และขอบเขตห้าม)
- แถม: `crew:th:plerng` idle: แผ่น idle (รวมเปลวไฟ) สูง 293 แต่ record 275 → ใหญ่กว่าภาพยืน 1.06× (เกิน ±5%)

## แก้
ตาราง `FOE_SIDE_CREW_BODY_HEIGHT` ใน `src/foe-combat.js` (ฝั่งศัตรูเท่านั้น, ต่อ mode):
- `crew:west:guard` → attack 326, hurt 326, ko 397 (นอนยาว 1.15× เท่ามัธยฐานของทุกตัว)
- `crew:th:plerng` → idle 293
`ui.js` ส่งตารางนี้ไปกับ entry ของ **ศัตรู** เท่านั้น (2 จุด) · `mountCombatSprites` ใช้ `a.bodyHeights?.[a.mode] || rec.bodyHeight` (ต่อ mode เพราะ attack→idle หลังจบท่า) · entry ฝั่งทีมเราไม่มี → ขนาดเดิม · เท้าอยู่จุดเดิม (anchor คูณสเกลเดียวกัน)

## ตารางความสูงก่อน → หลัง (เกมจริง 1440×900, วัดพิกเซลที่เห็นบน canvas ต่อเฟรม เทียบ `foot.h` ภาพยืนบนจอ)
ค่า = ส่วนสูงที่เห็น ÷ ภาพยืน (ช่วง min–max ของทุกเฟรมที่เล่น: ท่าตีมีก้ม/พุ่งจึงเป็นช่วง) · ko = ความยาวนอน ÷ ความสูงยืน · "ก่อน → หลัง" แสดงเฉพาะช่องที่เปลี่ยน · `–` = ช่วงวัดไม่ได้เล่นท่านั้น
| ฉาก | ฝั่ง | key | foot.h px | idle | attack | hurt | ko |
|---|---|---|---:|---|---|---|---|
| guard-asia | foe | `crew:asia:guard` | 122 | 1.00–1.01 | 0.84–1.01 | 0.90–0.97 | 1.17 |
| guard-th | foe | `crew:th:guard` | 122 | 1.00–1.00 | 0.99–1.13 | 0.96–1.05 | 1.15 |
| guard-west | foe | `crew:west:guard` | 98 | 1.00–1.00 | 0.67–0.88 → 0.88–1.16 | – | 1.01 → 1.15 |
| signal-asia | foe | `crew:asia:boon` | 91 | 1.00–1.00 | 0.96–1.04 | – | 1.13 |
| signal-asia | foe | `crew:asia:dam` | 98 | 1.00–1.01 | 0.89–1.17 | – | 1.14 |
| signal-asia | foe | `crew:asia:kan` | 98 | 0.99–0.99 | 0.96–0.98 → 0.96–1.00 | – | 1.12 |
| signal-asia | foe | `crew:asia:plerng` | 98 | 1.00–1.00 | 0.99–1.23 | – | 1.14 |
| signal-asia | foe | `crew:asia:taan` | 98 | 1.00–1.00 | – | 0.92–0.92 → 0.92–1.13 | 1.17 |
| signal-th | foe | `crew:th:boon` | 91 | 1.00–1.01 | 1.00–1.01 → 0.99–1.01 | – | 1.15 |
| signal-th | foe | `crew:th:dam` | 98 | 1.00–1.00 | 0.91–1.00 | – | 1.15 |
| signal-th | foe | `crew:th:kan` | 98 | 1.00–1.01 | 0.97–1.00 | – | 1.15 |
| signal-th | foe | `crew:th:plerng` | 98 | 1.06–1.07 → 1.00–1.00 | 0.95–0.99 → 0.92–0.99 | – | 1.15 |
| signal-th | foe | `crew:th:taan` | 98 | 1.00–1.00 | – | 1.02–1.02 → 0.98–1.02 | 1.16 |
| signal-west | foe | `crew:west:boon` | 91 | 1.03–1.04 | 0.94–1.00 | – | 1.23 |
| signal-west | foe | `crew:west:dam` | 98 | 1.00–1.02 | 0.86–1.00 | – | 1.13 |
| signal-west | foe | `crew:west:kan` | 98 | 1.00–1.00 | 0.95–0.97 → 0.95–1.00 | – | 1.10 |
| signal-west | foe | `crew:west:plerng` | 98 | 1.00–1.00 | 0.88–1.11 | – | 1.12 |
| signal-west | foe | `crew:west:taan` | 98 | 1.00–1.00 | – | 0.88–0.99 | 1.20 |
| west4 | foe | `crew:west:dam` | 75 | 1.00–1.02 | 0.86–1.00 | – | 1.13 |
| west4 | foe | `crew:west:nira` | 71 | 1.00–1.00 | 1.00–1.00 | – | 1.25 |
| west4 | foe | `crew:west:taan` | 75 | 1.00–1.00 | – | – | 1.20 |
| west4 | team | `crew:west:guard` | 94 | 1.00–1.00 | 0.67–0.88 | 0.69–0.77 | – |
| west4 | team | `crew:west:taan` | 75 | 1.00–1.00 | – | – | – |

ช่องที่เปลี่ยนจริงมี 3 ช่อง: แวน เฮลซิง attack **0.67–0.88 → 0.88–1.16** · ko **1.01 → 1.15** · th plerng idle **1.06–1.07 → 1.00**
ตรวจจากพิกเซลแผ่นเฟรมแรก (เทสต์ใหม่ครอบทุกตัว 3 โซน × 6): attack/idle = 1.00 ±5% ทุกตัว หลังใช้ตาราง · ko ยาว 1.08–1.26× ทุกตัว
**นิรา** (`crew:west:nira`): attack 1.00 · ko 1.25 (ยาวสุดของกลุ่มแต่ยังอยู่ในช่วง) · ไม่ต้องแก้

## ทิศ idle แวน เฮลซิง
ดูภาพขยาย DPR 3 (`guard-west-facing-after.png`): idle หันซ้าย (หน้าไปทางยามา) หน้าไม้ฝั่งซ้ายของภาพ ตะเกียงฝั่งขวา · ท่าตีเหยียดหน้าไม้ไปทางซ้าย หันทางเดียวกัน ไม่สลับมือ · **ทิศถูกแล้ว ไม่แก้ `FOE_SIDE_CREW_IDLE_FACE['crew:west:guard']` (คงเป็น 1)**

## ไฟล์ที่แก้
`src/foe-combat.js` (+`FOE_SIDE_CREW_BODY_HEIGHT`) · `src/combat-sprites.js` (บรรทัดสเกล 1 จุด) · `src/ui.js` (import + 2 entry ฝั่งศัตรู) · `index.html` (แท็กแคช `-fa2f` ของ ui ×2, foe-combat, combat-sprites) · เทสต์: `tests/fa2f-controlled-crew-scale.test.mjs` (ใหม่ 5 ข้อ) · `tests/fn1-border.test.mjs`, `tests/tw2-enemy-walk-vertical.test.mjs` (regex แท็กรับ `-fa2f`)
ไม่แตะ: ภาพ, manifest, ขนาดฝั่งทีมเรา, ศัตรู foe:/boss: อื่น (ตารางมี 2 key)

## ผลเทสต์
ชุดเต็ม `node --test --test-concurrency=6 tests/*.test.mjs`: **3011 ผ่าน 0 ตก** (รอบสุดท้ายหลังแก้ทุกอย่าง · รอบก่อนหน้าตก 1 ข้อเพราะเทสต์ FA2c เช็กบรรทัดสเกลเดิม ปรับ regex แล้ว)

## หลักฐาน `Output/Toby/fa2f/`
- วัดตัวเลข: `*-before-measure.json` / `*-after-measure.json` (ทุกฉาก: guard-west guard-asia guard-th west4 signal-asia signal-th signal-west) · สคริปต์ `fa2f-measure.py`
- ภาพหลัง 1440×900 (ครอปรอบตัวทุกเฟรม): `guard-west-1440.jpg` (แวน เฮลซิงตี+ล้มขนาดเท่าภาพยืน) · `guard-asia-1440.jpg` · `west4-1440.jpg` (ระลอก 4 ปัจฉิม) · `signal-asia-1440.jpg` · ภาพก่อน = `Output/Dale/fa-merge7/guard-west-1440.jpg` · `guard-west-facing-after.png` (ทิศ DPR 3) · สคริปต์ `fa2f-evidence.py`, `fa2f-facing.py`

## วิธีรัน/ทดสอบเอง
```
cd /Users/agapae/agapae-work/.toby-worktrees/fa2f
python3 scripts/serve-nocache.py 8982      # ห้ามใช้ 8942
```
`BASE=http://127.0.0.1:8982/index.html python3 Output/Toby/fa2f/fa2f-evidence.py guard-west` (ฉาก: guard-west guard-asia guard-th west4 signal-asia signal-th signal-west) · ดูว่าแวน เฮลซิงตอนตี/ล้มสูงเท่าตอนยืน

## สเปกอาร์ตที่ต้องการเพิ่ม
ไม่มี

## สิ่งที่ยังไม่ทำ
- ฝั่งทีมเราของแวน เฮลซิงยังหดอยู่ (0.67–0.88) ตามขอบเขต — ทางแก้อยู่ในหัวข้อสาเหตุ รอ Claudy/คุณเป้ตัดสิน
- ท่าตีที่ก้ม/พุ่งต่ำกว่า/สูงกว่าภาพยืนตามธรรมชาติของท่า (0.84–1.23) ไม่ถือเป็นความผิดเพี้ยน (เฟรมแรกของทุกตัว = 1.00)
- ไม่ merge/push · เซิร์ฟเวอร์ 8982 ที่เปิดเองปิดตอนจบ (8942 ไม่แตะ)
