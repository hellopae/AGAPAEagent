# ใบงานวาด Codex FA7b — ท่าต่อสู้ปีศาจเควสต์โซน 2 บูรพา 4 ตัว (attack + ko) · 13 ธ.ค. 2569

Repo: AVEGEE (worktree ของ run นี้ แตกจาก main) · **งานวาดล้วน** ห้ามแก้ `src/` `tests/` `img/combat-animation-v1/manifest.json` · ImageGen ในตัวเท่านั้น (ห้าม Shado) · แนบภาพยืนต้นแบบทุกครั้ง · ห้าม commit/push/merge เอง

## ที่มา
คุณเป้ 13 ธ.ค. ขอท่าโจมตี ท่าไม้ตาย และท่าล้ม ให้ศัตรูครบทุกตัว · **pilot FA1 คุณเป้ตรวจแล้ว "โอเค ทำต่อได้เลย"** → ชุดนี้ทำ **สเปก โครง ไฟล์ สไตล์ จังหวะ เหมือน FA1 ทุกอย่าง**
- ผลงาน FA1 ที่ผ่าน (ใช้เป็นแบบ — path เต็ม เพราะ worktree ใหม่ไม่มีไฟล์นี้):
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/docs/art-reviews/2026-12-13-fa1-foe-anim-pilot/` (README.md, records.json, contact-sheet.jpg, GIF)
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/img/foe-combat-v1/mob-pret/{attack,heavy,group,ko}.webp` ← **แบบหลักของชุดนี้** (ปีศาจเหมือนกัน)
- ใบงาน FA1 (สเปกเต็ม): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-13-avegee-fa1-foe-anim-pilot-art-codex.md`
- แผนรวม Astra (หัวข้อ 1.2, 3.2, 4, 7): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-13-avegee-foe-anim-plan.md`

## 4 ตัว (ปีศาจเควสต์ — ระบบเควสต์ไม่มีสกิลหมู่/หนัก แผน Astra 1.3 → **ส่งแค่ `attack.webp` (6+hurt 2, 4×2) และ `ko.webp` (5×1)** ไม่ต้อง heavy/group)
| stem | ชื่อ | ภาพยืน | ทิศ | ท่านอนเดิม |
|---|---|---|---|---|
| `mob-q-debtor` | เงาเจ้าหนี้ | `img/mob-q-debtor.webp` | L | ไม่มี — ออกแบบเฟรมสุดท้ายเอง |
| `mob-q-collector` | เงาลูกทวงหนี้ | `img/mob-q-collector.webp` | L | ไม่มี |
| `mob-q-ashsmoke` | ควันเซ่นตกค้าง | `img/mob-q-ashsmoke.webp` | L | ไม่มี |
| `mob-q-ashsmoke-big` | เงาเซ่นไร้ผู้รับ (ตัวใหญ่) | `img/mob-q-ashsmoke-big.webp` | L | ไม่มี |
แบบที่ใกล้สุด: เงาแค้น FA5b (`/Users/agapae/agapae-work/.codex-worktrees/20261213T063635Z-b9a217cd/img/foe-combat-v1/mob-q-tale/`, `.../mob-q-tale-big/`, review `/Users/agapae/agapae-work/.codex-worktrees/20261213T063635Z-b9a217cd/docs/art-reviews/2026-12-13-fa5b-souls-quest-tale/`) · ko = ทรุด/ยุบลงนิ่ง (ควัน = ยุบเป็นกองควันจาง ๆ ติดพื้น ไม่หายทั้งหมด) · ความสูงตามภาพยืน 512² เดิม
ทิศ: ตรวจด้วย `foeNeedsMirror()` ใน `src/battle-facing.js` ว่าในสนามผู้เล่นเห็นหันทางไหน → atlas ใหม่ **วาดหันซ้ายเข้าหาทีมเรา** ในไฟล์เลย (face=1) ถ้าภาพยืนตัวไหนในสนามหันตรง/หันขวา ให้บันทึกใน README และวาดหันซ้าย

## ท่าต่อตัว
attack 6 + hurt 2 (4×2) · ko 5 (5×1, ถึงเฟรมสุดท้ายใน 300 ms) · ห้ามตัวอักษร เลือด บาดแผล · เรืองแสงติดตัวได้เล็กน้อย
- ใส่ `contact` และ `face` ใน records.json ตามโน้ต `docs/handoffs/2026-12-13-fa2-foe-anim-wiring.md`

## ข้อกำหนดภาพ (เหมือน FA1)
เซลล์ 512×512 (ตัวกว้าง เช่นสุนัขนรก/กระหัง ใช้ 576 หรือ 640×512 ถ้าจำเป็น anchor `[w/2,484]`) · ฐานที่ y=484 ทุกเฟรม · bodyHeight ล็อกจากภาพยืนทุก mode (ไม่ขยายตอนก้ม/นอน) · ขอบโปร่งใส ≥16 px · ไม่มีเศษเฟรมข้างเคียง · WebP RGBA โปร่งใส · หน้า/ชุด/สี/สไตล์ตรงภาพยืนเป๊ะ

## ไฟล์ส่ง
```
img/foe-combat-v1/<stem>/{attack,ko}.webp     # 4 ตัว = 8 ไฟล์
docs/art-reviews/2026-12-13-fa7b-z2-quest-mobs/
  records.json  contact-sheet.jpg  <stem>-<mode>.gif (รวม hurt)  README.md
```
ห้ามแก้ manifest

## เกณฑ์รับงาน (Claudy ตรวจ)
1. ครบ 8 ไฟล์ ชื่อ/ที่/grid/ขนาดเซลล์ตรง · RGBA โปร่งใส
2. หน้า/รูปร่าง/สีตรงภาพยืน · ทุกเฟรมหันซ้าย
3. ฐานที่ y=484 ±6 px · ความสูงตัวคงที่ ±4% (ยกเว้นก้ม/นอนที่ตั้งใจ) · ไม่มีส่วนชนขอบเซลล์ (<4 px)
4. attack อ่านชัด · ko ทรุดนิ่ง ไม่หายทั้งตัว
5. มี contact sheet + GIF ทุก mode + records.json + README
