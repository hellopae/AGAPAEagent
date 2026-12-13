# ใบงานวาด Codex FA10a — ท่าต่อสู้โครงกระดูกปัจฉิม + เงาผ้าก๊อซ 2 + วิญญาณผู้บัญชาการบูรพา · 13 ธ.ค. 2569

Repo: AVEGEE (worktree ของ run นี้ แตกจาก main) · **งานวาดล้วน** ห้ามแก้ `src/` `tests/` `img/combat-animation-v1/manifest.json` · ImageGen ในตัวเท่านั้น (ห้าม Shado) · แนบภาพยืนต้นแบบทุกครั้ง · ห้าม commit/push/merge เอง

## ที่มา
คุณเป้ 13 ธ.ค. ขอท่าโจมตี ท่าไม้ตาย และท่าล้ม ให้ศัตรูครบทุกตัว · **pilot FA1 คุณเป้ตรวจแล้ว "โอเค ทำต่อได้เลย"** → ชุดนี้ทำ **สเปก โครง ไฟล์ สไตล์ จังหวะ เหมือน FA1 ทุกอย่าง**
- ผลงาน FA1 ที่ผ่าน (ใช้เป็นแบบ — path เต็ม เพราะ worktree ใหม่ไม่มีไฟล์นี้):
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/docs/art-reviews/2026-12-13-fa1-foe-anim-pilot/` (README.md, records.json, contact-sheet.jpg, GIF)
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/img/foe-combat-v1/mob-pret/{attack,heavy,group,ko}.webp` ← **แบบหลักของชุดนี้** (ปีศาจเหมือนกัน)
- ใบงาน FA1 (สเปกเต็ม): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-13-avegee-fa1-foe-anim-pilot-art-codex.md`
- แผนรวม Astra (หัวข้อ 1.2, 3.2, 4, 7): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-13-avegee-foe-anim-plan.md`

## 4 ตัว
| stem | ชื่อ | ภาพยืน | ทิศภาพยืนดิบ | mode ที่ส่ง | ท่านอนเดิม (= เฟรมสุดท้าย ko) |
|---|---|---|---|---|---|
| `mob-skeleton-west` | โครงกระดูก (ปีศาจทั่วไป มี wailSwarm/frenzyBlow) | `img/West/mob-skeleton-west.webp` | L | attack heavy group ko | `img/ko-pose-v1/foes/mob-skeleton-west.webp` |
| `mob-q-gauze` | เงาผ้าก๊อซ (ปีศาจเควสต์) | `img/mob-q-gauze.webp` | L | **attack ko เท่านั้น** | ไม่มี — ทรุดเป็นกองผ้าก๊อซนิ่ง |
| `mob-q-gauze-big` | เงาผ้าก๊อซผืนใหญ่ (เควสต์) | `img/mob-q-gauze-big.webp` | L | **attack ko เท่านั้น** | ไม่มี |
| `soul-commander-asia` | วิญญาณผู้บัญชาการบูรพา (คดีขากลับ ขัดขืนได้) | `img/z2-events/soul-commander-asia.webp` | ตรวจ | attack heavy group ko **แบบวิญญาณ** | ko = **ยอมจำนน ไม่ตาย** |
- `soul-commander-asia` ทำแบบวิญญาณมีชื่อ FA5a (`/Users/agapae/agapae-work/.codex-worktrees/20261213T061620Z-f865e1cf/img/foe-combat-v1/soul-gen/` = นายพล ใกล้สุด · review `/Users/agapae/agapae-work/.codex-worktrees/20261213T061620Z-f865e1cf/docs/art-reviews/2026-12-13-fa5a-named-souls/`) · heavy "ฟาดเฮือกสุดท้าย" group "เสียงอาฆาตก้องศาล" · ความสูง ~392 · ยอมจำนน: ก้มหน้า คุกเข่า ร่างไม่จาง
- เงาผ้าก๊อซ: แบบใกล้สุดเงาแค้น FA5b `/Users/agapae/agapae-work/.codex-worktrees/20261213T063635Z-b9a217cd/img/foe-combat-v1/mob-q-tale/` · ความสูงตามภาพยืน 512² เดิม
- โครงกระดูก: ko = กระดูกทรุดกองลงไปถึงท่านอนเดิม (ไม่กระจายหายหมด) · group = อ้าปากหอนสั่นทั้งร่าง
ทิศ: ตรวจด้วย `foeNeedsMirror()` ใน `src/battle-facing.js` ว่าในสนามผู้เล่นเห็นหันทางไหน → atlas ใหม่ **วาดหันซ้ายเข้าหาทีมเรา** ในไฟล์เลย (face=1) ถ้าภาพยืนตัวไหนในสนามหันตรง/หันขวา ให้บันทึกใน README และวาดหันซ้าย

## ท่าต่อตัว (เหมือน FA1)
attack 6 + hurt 2 (4×2) · heavy "ฟาดคลั่ง" 6 (3×2) · group "เสียงหอนระงม" 8 (4×2) · ko 5 (5×1) ถึงท่านอนเดิมใน 300 ms
- แบบที่ผ่านแล้ว (path เต็ม): FA3 ปีศาจโซน 1 `/Users/agapae/agapae-work/.codex-worktrees/20261213T053635Z-e9e7cc73/img/foe-combat-v1/` และ `/Users/agapae/agapae-work/.codex-worktrees/20261213T053635Z-e9e7cc73/docs/art-reviews/2026-12-13-fa3-z1-mobs/`
- ใส่ `contact` (index เฟรมกระทบ) และ `face` ใน records.json ตามโน้ต `docs/handoffs/2026-12-13-fa2-foe-anim-wiring.md` (มีใน main แล้ว)
- เรืองแสงติดตัวเล็กน้อยได้ · ห้ามคลื่นเสียง/FX ใหญ่ล้นช่อง · ห้ามตัวอักษร เลือด บาดแผล

## ข้อกำหนดภาพ (เหมือน FA1)
เซลล์ 512×512 (ตัวกว้าง เช่นสุนัขนรก/กระหัง ใช้ 576 หรือ 640×512 ถ้าจำเป็น anchor `[w/2,484]`) · ฐานที่ y=484 ทุกเฟรม · bodyHeight ล็อกจากภาพยืนทุก mode (ไม่ขยายตอนก้ม/นอน) · ขอบโปร่งใส ≥16 px · ไม่มีเศษเฟรมข้างเคียง · WebP RGBA โปร่งใส · หน้า/ชุด/สี/สไตล์ตรงภาพยืนเป๊ะ

## ไฟล์ส่ง
```
img/foe-combat-v1/<stem>/{attack,heavy,group,ko}.webp     # เฉพาะ mode ในตาราง รวม 12 ไฟล์
docs/art-reviews/2026-12-13-fa10a-z3-mobs-commander/
  records.json  contact-sheet.jpg  <stem>-<mode>.gif (รวม hurt)  README.md
```
ห้ามแก้ manifest

## เกณฑ์รับงาน (Claudy ตรวจ)
1. ครบ 12 ไฟล์ ตาม mode ในตาราง ชื่อ/ที่/grid/ขนาดเซลล์ตรง · RGBA โปร่งใส
2. หน้า/รูปร่าง/สีตรงภาพยืน · ทุกเฟรมหันซ้าย
3. ฐานที่ y=484 ±6 px · ความสูงตัวคงที่ ±4% (ยกเว้นก้ม/นอนที่ตั้งใจ) · ไม่มีส่วนชนขอบเซลล์ (<4 px)
4. attack / heavy / group อ่านต่างกันชัด · ko จบตรงท่านอนเดิม
5. มี contact sheet + GIF ทุก mode + records.json + README
