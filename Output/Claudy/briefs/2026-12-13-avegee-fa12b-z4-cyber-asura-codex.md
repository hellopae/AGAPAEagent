# ใบงานวาด Codex FA12b — ท่าต่อสู้อสูรไซเบอร์ 3 ตัว (โล่ หอก ค้อน) · 13 ธ.ค. 2569

Repo: AVEGEE (worktree ของ run นี้ แตกจาก main) · **งานวาดล้วน** ห้ามแก้ `src/` `tests/` `img/combat-animation-v1/manifest.json` · ImageGen ในตัวเท่านั้น (ห้าม Shado) · แนบภาพยืนต้นแบบทุกครั้ง · ห้าม commit/push/merge เอง

## ที่มา
คุณเป้ 13 ธ.ค. ขอท่าโจมตี ท่าไม้ตาย และท่าล้ม ให้ศัตรูครบทุกตัว · **pilot FA1 คุณเป้ตรวจแล้ว "โอเค ทำต่อได้เลย"** → ชุดนี้ทำ **สเปก โครง ไฟล์ สไตล์ จังหวะ เหมือน FA1 ทุกอย่าง**
- ผลงาน FA1 ที่ผ่าน (ใช้เป็นแบบ — path เต็ม เพราะ worktree ใหม่ไม่มีไฟล์นี้):
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/docs/art-reviews/2026-12-13-fa1-foe-anim-pilot/` (README.md, records.json, contact-sheet.jpg, GIF)
  - `/Users/agapae/agapae-work/.codex-worktrees/20261213T051826Z-b5494966/img/foe-combat-v1/mob-pret/{attack,heavy,group,ko}.webp` ← **แบบหลักของชุดนี้** (ปีศาจเหมือนกัน)
- ใบงาน FA1 (สเปกเต็ม): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Claudy/briefs/2026-12-13-avegee-fa1-foe-anim-pilot-art-codex.md`
- แผนรวม Astra (หัวข้อ 1.2, 3.2, 4, 7): `/Users/agapae/Documents/Work PAE/Claude/AGAPAE Agent/Output/Astra/2026-12-13-avegee-foe-anim-plan.md`

## 3 ตัว
| stem | ชื่อ | ภาพยืน | ทิศภาพยืนดิบ | ท่านอนเดิม (= เฟรมสุดท้าย ko) |
|---|---|---|---|---|
| `mob-cyber-guard-cyberhell` | อสูรโล่ม่วง | `img/CyberHell/mob-cyber-guard-cyberhell.webp` | L | `img/ko-pose-v1/foes/mob-cyber-guard-cyberhell.webp` |
| `mob-cyber-lancer-cyberhell` | อสูรหอกม่วง | `img/CyberHell/mob-cyber-lancer-cyberhell.webp` | L | `img/ko-pose-v1/foes/mob-cyber-lancer-cyberhell.webp` |
| `mob-cyber-brute-cyberhell` | อสูรค้อนม่วง | `img/CyberHell/mob-cyber-brute-cyberhell.webp` | L | `img/ko-pose-v1/foes/mob-cyber-brute-cyberhell.webp` |
ทิศ: ตรวจด้วย `foeNeedsMirror()` ใน `src/battle-facing.js` ว่าในสนามผู้เล่นเห็นหันทางไหน → atlas ใหม่ **วาดหันซ้ายเข้าหาทีมเรา** ในไฟล์เลย (face=1) ถ้าภาพยืนตัวไหนในสนามหันตรง/หันขวา ให้บันทึกใน README และวาดหันซ้าย

## ท่าต่อตัว (เหมือน FA1)
attack 6 + hurt 2 (4×2) · heavy "ฟาดคลั่ง" 6 (3×2) · group "เสียงหอนระงม" 8 (4×2) · ko 5 (5×1) ถึงท่านอนเดิมใน 300 ms
- ตามอาวุธ: โล่ = กระแทกโล่ heavy = ทุ่มโล่ลงพื้น · หอก = แทง heavy = พุ่งแทงไกล (เซลล์ 640 ได้) · ค้อน = ทุบ heavy = ทุบลงพื้นแรง · group "หอนระงม" = คำราม ยกอาวุธ อยู่กับที่ · ko = ล้มคว่ำไปข้างหน้า อาวุธหลุดข้างตัว
- แบบที่ผ่านแล้ว (path เต็ม): FA3 ปีศาจโซน 1 `/Users/agapae/agapae-work/.codex-worktrees/20261213T053635Z-e9e7cc73/img/foe-combat-v1/` · FA7a ปีศาจโซน 2 `/Users/agapae/agapae-work/.codex-worktrees/20261213T071117Z-fe01fba9/img/foe-combat-v1/` · FA10a โครงกระดูก `/Users/agapae/agapae-work/.codex-worktrees/20261213T083132Z-575feab4/img/foe-combat-v1/mob-skeleton-west/` (review ใน `docs/art-reviews/` ของแต่ละ worktree)
- ใส่ `contact` (index เฟรมกระทบ) และ `face` ใน records.json ตามโน้ต `docs/handoffs/2026-12-13-fa2-foe-anim-wiring.md` (มีใน main แล้ว)
- เรืองแสงติดตัวเล็กน้อยได้ · ห้ามคลื่นเสียง/FX ใหญ่ล้นช่อง · ห้ามตัวอักษร เลือด บาดแผล

## ข้อกำหนดภาพ (เหมือน FA1)
เซลล์ 512×512 (ตัวกว้าง เช่นสุนัขนรก/กระหัง ใช้ 576 หรือ 640×512 ถ้าจำเป็น anchor `[w/2,484]`) · ฐานที่ y=484 ทุกเฟรม · bodyHeight ล็อกจากภาพยืนทุก mode (ไม่ขยายตอนก้ม/นอน) · ขอบโปร่งใส ≥16 px · ไม่มีเศษเฟรมข้างเคียง · WebP RGBA โปร่งใส · หน้า/ชุด/สี/สไตล์ตรงภาพยืนเป๊ะ

## ไฟล์ส่ง
```
img/foe-combat-v1/<stem>/{attack,heavy,group,ko}.webp     # 3 ตัว = 12 ไฟล์
docs/art-reviews/2026-12-13-fa12b-z4-cyber-asura/
  records.json  contact-sheet.jpg  <stem>-<mode>.gif (รวม hurt)  README.md
```
ห้ามแก้ manifest

## เกณฑ์รับงาน (Claudy ตรวจ)
1. ครบ 12 ไฟล์ ชื่อ/ที่/grid/ขนาดเซลล์ตรง · RGBA โปร่งใส
2. หน้า/รูปร่าง/สีตรงภาพยืน · ทุกเฟรมหันซ้าย
3. ฐานที่ y=484 ±6 px · ความสูงตัวคงที่ ±4% (ยกเว้นก้ม/นอนที่ตั้งใจ) · ไม่มีส่วนชนขอบเซลล์ (<4 px)
4. attack / heavy / group อ่านต่างกันชัด · ko จบตรงท่านอนเดิม
5. มี contact sheet + GIF ทุก mode + records.json + README
